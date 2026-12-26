package com.gravewake.game;

import android.app.Activity;
import android.app.AlertDialog;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInfo;
import android.content.pm.PackageInstaller;
import android.net.ConnectivityManager;
import android.net.Uri;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.provider.Settings;
import android.webkit.WebView;
import android.widget.ProgressBar;
import android.widget.Toast;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.lang.ref.WeakReference;
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;

/**
 * Looks at the GitHub Releases page when the game opens. A newer build is downloaded in the background,
 * checked, and offered only in town or on the title screen. Looking for one fails silently: the game just plays on.
 * Once the player has asked for an update he always sees what it is doing, and why it stopped if it did.
 */
class Updater {
    static final String LATEST = "https://api.github.com/repos/charlesandkris45-create/gravewake/releases/latest";
    static final String PAGE = "https://github.com/charlesandkris45-create/gravewake/releases/latest";
    static final String FILES = "https://github.com/charlesandkris45-create/gravewake/releases/download/";

    /** What the Releases page offers. */
    static class Offer {
        long build, size;
        String url, sha256;
    }

    private final Activity act;
    private final WebView web;
    private final Handler ui = new Handler(Looper.getMainLooper());
    private File waiting;          // sent to the settings page for permission; install when back
    private volatile boolean closed, offered;
    private volatile boolean busy;
    private int tries;
    private long checked;           // when it last looked
    private AlertDialog box;        // the progress of an update he asked for
    private ProgressBar bar;
    private int attempt;            // which install the slow-install warning belongs to
    private static WeakReference<Updater> current = new WeakReference<>(null);

    Updater(Activity act, WebView web) {
        this.act = act;
        this.web = web;
        current = new WeakReference<>(this);
    }

    void start() {
        checked = SystemClock.elapsedRealtime();
        new Thread(() -> {
            // one at a time: Android may rebuild the screen while the last one is still downloading
            synchronized (Updater.class) { if (closed) return; try {
                Offer o = parse(readText(LATEST), installed());
                clean(o);
                if (o == null) return;
                File f = new File(dir(), "build-" + o.build + ".apk");
                if (good(f, o)) whenCalm(() -> offer(f, o));
                else if (metered()) whenCalm(() -> askDownload(f, o));
                else fetch(f, o);
            } catch (Exception e) {
                // no network yet, or GitHub is busy: two more tries, then not until the game is opened again
                if (++tries < 3) ui.postDelayed(() -> { if (!closed && !offered) start(); }, 20000);
            } }
        }, "updater").start();
    }

    void close() {
        closed = true;
        ui.removeCallbacksAndMessages(null);
        hide();
    }

    /** He pressed "Check for updates": look now, and say what was found whatever it is. */
    void ask() {
        if (busy) return;
        busy = true;
        progress("Looking for a new version", "One moment.");
        new Thread(() -> {
            try {
                long mine = installed();
                Offer o = parse(readText(LATEST), mine);
                ui.post(() -> {
                    busy = false;
                    hide();
                    if (closed) return;
                    if (o == null) tell("You are up to date", "Build " + mine + " is the newest one.");
                    else download(new File(dir(), "build-" + o.build + ".apk"), o);
                });
            } catch (Exception e) {
                busy = false;
                failed("The game could not reach GitHub to look for a new version. " + why(e));
            }
        }, "updater-ask").start();
    }

    /** Back from the settings page: carry on if installing is allowed now. Back after an hour or more: look again. */
    void resume() {
        if (waiting == null) {
            // the game can stay open for days, so it looks again whenever he comes back to it
            if (!offered && !busy && SystemClock.elapsedRealtime() - checked > 600_000) { tries = 0; start(); }
            return;
        }
        File f = waiting;
        waiting = null;
        if (act.getPackageManager().canRequestPackageInstalls()) install(f);
    }

    /** The newest build if it is newer than this one, else null. */
    static Offer parse(String json, long installed) throws Exception {
        JSONObject r = new JSONObject(json);
        String tag = r.getString("tag_name");
        if (!tag.matches("build-\\d{1,9}")) return null;
        Offer o = new Offer();
        o.build = Long.parseLong(tag.substring(6));
        if (o.build <= installed) return null;
        JSONArray a = r.getJSONArray("assets");
        for (int i = 0; i < a.length(); i++) {
            JSONObject x = a.getJSONObject(i);
            if (!"gravewake.apk".equals(x.getString("name"))) continue;
            o.url = x.getString("browser_download_url");
            o.size = x.getLong("size");
            String d = x.optString("digest", "");
            if (!d.startsWith("sha256:") || !o.url.startsWith(FILES)) return null;
            o.sha256 = d.substring(7);
            return o;
        }
        return null;
    }

    private long installed() throws Exception {
        return code(act.getPackageManager().getPackageInfo(act.getPackageName(), 0));
    }

    @SuppressWarnings("deprecation")
    private static long code(PackageInfo p) {
        return Build.VERSION.SDK_INT >= 28 ? p.getLongVersionCode() : p.versionCode;
    }

    private File dir() {
        File d = new File(act.getCacheDir(), "update");
        d.mkdirs();
        return d;
    }

    /** Throws away downloads that are no longer wanted. */
    private void clean(Offer keep) {
        File[] all = dir().listFiles();
        if (all != null) for (File f : all)
            if (keep == null || !f.getName().equals("build-" + keep.build + ".apk")) f.delete();
    }

    private boolean metered() {
        ConnectivityManager c = (ConnectivityManager) act.getSystemService(Context.CONNECTIVITY_SERVICE);
        return c == null || c.isActiveNetworkMetered();
    }

    private static HttpURLConnection open(String url) throws IOException {
        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
        c.setConnectTimeout(15000);
        c.setReadTimeout(30000);
        c.setRequestProperty("User-Agent", "Gravewake");
        if (c.getResponseCode() != 200) {
            c.disconnect();
            throw new IOException("HTTP " + c.getResponseCode());
        }
        return c;
    }

    private static String readText(String url) throws IOException {
        HttpURLConnection c = open(url);
        try (InputStream in = c.getInputStream()) {
            ByteArrayOutputStream out = new ByteArrayOutputStream();
            copy(in, out, 2_000_000, null);
            return out.toString("UTF-8");
        } finally { c.disconnect(); }
    }

    private interface Step { void at(long bytes); }

    private static void copy(InputStream in, OutputStream out, long max, Step step) throws IOException {
        byte[] b = new byte[65536];
        long n = 0, said = 0;
        for (int k; (k = in.read(b)) > 0; ) {
            if ((n += k) > max) throw new IOException("too big");
            out.write(b, 0, k);
            if (step != null && n - said > 700_000) { said = n; step.at(n); }
        }
    }

    private void fetch(File f, Offer o) throws Exception {
        get(f, o, null);
        whenCalm(() -> offer(f, o));
    }

    private void get(File f, Offer o, Step step) throws Exception {
        File part = new File(f.getPath() + ".part");
        HttpURLConnection c = open(o.url);
        try (InputStream in = c.getInputStream(); OutputStream out = new FileOutputStream(part)) {
            copy(in, out, o.size, step);
        } catch (Exception e) {
            part.delete();
            throw e;
        } finally { c.disconnect(); }
        if (good(part, o) && part.renameTo(f)) return;
        part.delete();
        throw new IOException("the file did not arrive whole");
    }

    /** The whole file, exactly as GitHub lists it, and really this game at that build. */
    private boolean good(File f, Offer o) throws Exception {
        if (f.length() != o.size || !sha256(f).equalsIgnoreCase(o.sha256)) return false;
        PackageInfo p = act.getPackageManager().getPackageArchiveInfo(f.getPath(), 0);
        return p != null && act.getPackageName().equals(p.packageName) && code(p) == o.build;
    }

    static String sha256(File f) throws Exception {
        MessageDigest m = MessageDigest.getInstance("SHA-256");
        try (InputStream in = new FileInputStream(f)) {
            byte[] b = new byte[65536];
            for (int k; (k = in.read(b)) > 0; ) m.update(b, 0, k);
        }
        StringBuilder s = new StringBuilder();
        for (byte x : m.digest()) s.append(String.format("%02x", x));
        return s.toString();
    }

    /**
     * Waits for the title screen or town, so nothing pops up in the middle of a fight.
     * It asks again on a clock: a question put while the page is still loading never gets an answer.
     * A build whose game does not even start still gets its update, so a broken one can be put right.
     */
    private void whenCalm(Runnable then) {
        offered = true;
        boolean[] done = {false};
        ui.post(new Runnable() {
            @Override public void run() {
                if (closed || done[0]) return;
                web.evaluateJavascript("(function(){try{return titleOn||inTown?1:0}catch(e){return document.readyState=='complete'?1:0}})()", r -> {
                    if (closed || done[0] || !"1".equals(r) || !act.hasWindowFocus()) return;
                    done[0] = true;
                    then.run();
                });
                ui.postDelayed(this, 2000);
            }
        });
    }

    private void askDownload(File f, Offer o) {
        new AlertDialog.Builder(act).setTitle("New version of Gravewake")
            .setMessage("Build " + o.build + " is out. Download it over mobile data (" + mb(o.size) + " MB)?")
            .setPositiveButton("Download", (d, w) -> download(f, o))
            .setNegativeButton("Later", (d, w) -> later()).setOnCancelListener(d -> later()).show();
    }

    private void offer(File f, Offer o) {
        new AlertDialog.Builder(act).setTitle("Update ready")
            .setMessage("Build " + o.build + " is ready to install. Your heroes are kept. The game closes by itself while it updates. Then open it again.")
            .setPositiveButton("Update", (d, w) -> download(f, o))
            .setNegativeButton("Later", (d, w) -> later()).setOnCancelListener(d -> later()).show();
    }

    /** Not now. It looks again the next time he comes back to the game after a while. */
    private void later() {
        offered = false;
        checked = SystemClock.elapsedRealtime();
    }

    /** He said yes. Fetch it if it is not here already (Android may have cleared it away), showing how far it is, then install. */
    private void download(File f, Offer o) {
        if (busy || closed) return;
        busy = true;
        offered = true;
        progress("Getting build " + o.build, "Starting the download.");
        new Thread(() -> {
            try {
                synchronized (Updater.class) {
                    if (!good(f, o)) get(f, o, n -> ui.post(() -> say(mb(n) + " of " + mb(o.size) + " MB", (int) (n * 100 / o.size))));
                }
                ui.post(() -> { busy = false; hide(); if (!closed) allow(f); });
            } catch (Exception e) {
                busy = false;
                failed("The download stopped. " + why(e));
            }
        }, "updater").start();
    }

    private void allow(File f) {
        if (act.getPackageManager().canRequestPackageInstalls()) { install(f); return; }
        new AlertDialog.Builder(act).setTitle("One time only")
            .setMessage("Android needs your OK before Gravewake can update itself. On the next screen, turn on \"Allow from this source\", then come back.")
            .setPositiveButton("Continue", (d, w) -> {
                waiting = f;
                try {
                    act.startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + act.getPackageName())));
                } catch (Exception e) { waiting = null; failed("This phone does not let the game update itself."); }
            })
            .setNegativeButton("Later", (d, w) -> later()).setOnCancelListener(d -> later()).show();
    }

    private void install(File f) {
        if (busy || closed) return;
        busy = true;
        int me = ++attempt;
        progress("Installing", "The game closes by itself in a moment. Then open it again.");
        // write the hero down first; if the page does not answer, go on without it
        boolean[] went = {false};
        Runnable go = () -> {
            if (went[0] || closed) return;
            went[0] = true;
            new Thread(() -> commit(f), "updater").start();
        };
        web.evaluateJavascript("(function(){try{if(p&&cls)save()}catch(e){}return 1})()", r -> go.run());
        ui.postDelayed(go, 2500);
        ui.postDelayed(() -> { if (busy && me == attempt) failed("Android has not finished installing it."); }, 90_000);
    }

    private void commit(File f) {
        PackageInstaller pi = act.getPackageManager().getPackageInstaller();
        int id = -1;
        try {
            // what an earlier try left behind only takes up room
            for (PackageInstaller.SessionInfo old : pi.getMySessions())
                try { pi.abandonSession(old.getSessionId()); } catch (Exception x) { /* already gone */ }
            PackageInstaller.SessionParams sp = new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL);
            sp.setAppPackageName(act.getPackageName());
            sp.setSize(f.length());
            // Android 12 and up may then skip its own question
            if (Build.VERSION.SDK_INT >= 31) sp.setRequireUserAction(PackageInstaller.SessionParams.USER_ACTION_NOT_REQUIRED);
            id = pi.createSession(sp);
            try (PackageInstaller.Session s = pi.openSession(id)) {
                long all = f.length();
                try (InputStream in = new FileInputStream(f); OutputStream out = s.openWrite("gravewake", 0, all)) {
                    copy(in, out, Long.MAX_VALUE, n -> ui.post(() -> say(null, (int) (n * 100 / all))));
                    s.fsync(out);
                }
                int flags = PendingIntent.FLAG_UPDATE_CURRENT | (Build.VERSION.SDK_INT >= 31 ? PendingIntent.FLAG_MUTABLE : 0);
                s.commit(PendingIntent.getBroadcast(act, id, new Intent(act, UpdateReceiver.class), flags).getIntentSender());
            }
        } catch (Exception e) {
            if (id >= 0) try { pi.abandonSession(id); } catch (Exception x) { /* already gone */ }
            failed("Android would not take the update. " + why(e));
        }
    }

    /** What Android's installer had to say. False if this screen is gone and somebody else must tell him. */
    static boolean heard(int status, String message, Intent question) {
        Updater u = current.get();
        if (u == null || u.closed) return false;
        if (status == PackageInstaller.STATUS_PENDING_USER_ACTION) {
            u.attempt++;                    // he may take his time over Android's question
            u.busy = false;
            u.hide();
            try { u.act.startActivity(question); }
            catch (Exception e) { u.failed("Android could not show its question. " + why(e)); }
        } else if (status == PackageInstaller.STATUS_FAILURE_ABORTED) {
            u.attempt++;
            u.busy = false;
            u.hide();
            u.later();
        } else if (status != PackageInstaller.STATUS_SUCCESS) {
            String t = status == PackageInstaller.STATUS_FAILURE_STORAGE ? "The phone does not have enough free space."
                : status == PackageInstaller.STATUS_FAILURE_BLOCKED ? "The phone's own protection blocked it."
                : status == PackageInstaller.STATUS_FAILURE_CONFLICT ? "Another copy of the game is in the way."
                : "Android would not install it.";
            u.failed(t + (message == null ? "" : " (" + message + ")"));
        }
        return true;
    }

    /* ---- what he sees ---- */

    private void progress(String title, String text) {
        hide();
        bar = new ProgressBar(act, null, android.R.attr.progressBarStyleHorizontal);
        bar.setMax(100);
        bar.setIndeterminate(true);
        int pad = (int) (22 * act.getResources().getDisplayMetrics().density);
        bar.setPadding(pad, pad / 2, pad, pad / 2);
        box = new AlertDialog.Builder(act).setTitle(title).setMessage(text).setView(bar).setCancelable(false).create();
        box.show();
    }

    private void say(String text, int percent) {
        if (box == null || !box.isShowing()) return;
        if (text != null) box.setMessage(text);
        bar.setIndeterminate(false);
        bar.setProgress(percent);
    }

    private void hide() {
        if (box != null) try { box.dismiss(); } catch (Exception e) { /* the screen went first */ }
        box = null;
    }

    private void tell(String title, String text) {
        new AlertDialog.Builder(act).setTitle(title).setMessage(text).setPositiveButton("OK", null).show();
    }

    /** It did not work: say why, and give him the way that always does. */
    private void failed(String text) {
        ui.post(() -> {
            attempt++;
            busy = false;
            hide();
            if (closed) return;
            new AlertDialog.Builder(act).setTitle("The update did not work")
                .setMessage(text + "\n\nYou can still get it from the web page: tap gravewake.apk there and open it. Your heroes are kept.")
                .setPositiveButton("Open the page", (d, w) -> {
                    later();
                    try { act.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(PAGE))); }
                    catch (Exception e) { toast(PAGE); }
                })
                .setNegativeButton("Later", (d, w) -> later()).setOnCancelListener(d -> later()).show();
        });
    }

    private static String why(Exception e) {
        String m = e.getMessage();
        return "(" + e.getClass().getSimpleName() + (m == null ? "" : ": " + m) + ")";
    }

    private static long mb(long n) { return Math.max(1, n / 1_000_000); }

    private void toast(String s) { ui.post(() -> Toast.makeText(act, s, Toast.LENGTH_LONG).show()); }
}
