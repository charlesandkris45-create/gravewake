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
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;

/**
 * Looks at the GitHub Releases page when the game opens. A newer build is downloaded in the background,
 * checked, and offered once, only in town or on the title screen. Any failure is silent: the game just plays on.
 */
class Updater {
    static final String LATEST = "https://api.github.com/repos/charlesandkris45-create/gravewake/releases/latest";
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
    private boolean busy;
    private int tries;
    private long checked;           // when it last looked

    Updater(Activity act, WebView web) {
        this.act = act;
        this.web = web;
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

    void close() { closed = true; ui.removeCallbacksAndMessages(null); }

    /** Back from the settings page: carry on if installing is allowed now. Back after an hour or more: look again. */
    void resume() {
        if (waiting == null) {
            if (!offered && SystemClock.elapsedRealtime() - checked > 3600_000) { tries = 0; start(); }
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
            copy(in, out, 2_000_000);
            return out.toString("UTF-8");
        } finally { c.disconnect(); }
    }

    private static void copy(InputStream in, OutputStream out, long max) throws IOException {
        byte[] b = new byte[65536];
        long n = 0;
        for (int k; (k = in.read(b)) > 0; ) {
            if ((n += k) > max) throw new IOException("too big");
            out.write(b, 0, k);
        }
    }

    private void fetch(File f, Offer o) throws Exception {
        File part = new File(f.getPath() + ".part");
        HttpURLConnection c = open(o.url);
        try (InputStream in = c.getInputStream(); OutputStream out = new FileOutputStream(part)) {
            copy(in, out, o.size);
        } finally { c.disconnect(); }
        if (good(part, o) && part.renameTo(f)) whenCalm(() -> offer(f, o));
        else part.delete();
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
            .setMessage("Build " + o.build + " is out. Download it over mobile data (" + Math.max(1, o.size / 1_000_000) + " MB)?")
            .setPositiveButton("Download", (d, w) -> new Thread(() -> {
                try { synchronized (Updater.class) { fetch(f, o); } }
                catch (Exception e) { toast("The update did not download. The game will try again next time."); }
            }, "updater").start())
            .setNegativeButton("Later", null).show();
    }

    private void offer(File f, Offer o) {
        new AlertDialog.Builder(act).setTitle("Update ready")
            .setMessage("Build " + o.build + " is ready to install. Your heroes are kept. The game closes while it updates, then you open it again.")
            .setPositiveButton("Update", (d, w) -> allow(f))
            .setNegativeButton("Later", null).show();
    }

    private void allow(File f) {
        if (act.getPackageManager().canRequestPackageInstalls()) { install(f); return; }
        new AlertDialog.Builder(act).setTitle("One time only")
            .setMessage("Android needs your OK before Gravewake can update itself. On the next screen, turn on \"Allow from this source\", then come back.")
            .setPositiveButton("Continue", (d, w) -> {
                waiting = f;
                try {
                    act.startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + act.getPackageName())));
                } catch (Exception e) { waiting = null; toast("This phone does not let the game update itself."); }
            })
            .setNegativeButton("Later", null).show();
    }

    private void install(File f) {
        if (busy) return;
        busy = true;
        toast("Updating...");
        // write the hero down first
        web.evaluateJavascript("(function(){try{if(p&&cls)save()}catch(e){}return 1})()", r -> new Thread(() -> {
            PackageInstaller pi = act.getPackageManager().getPackageInstaller();
            int id = -1;
            try {
                PackageInstaller.SessionParams sp = new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL);
                sp.setAppPackageName(act.getPackageName());
                sp.setSize(f.length());
                // Android 12 and up may then skip its own question
                if (Build.VERSION.SDK_INT >= 31) sp.setRequireUserAction(PackageInstaller.SessionParams.USER_ACTION_NOT_REQUIRED);
                id = pi.createSession(sp);
                try (PackageInstaller.Session s = pi.openSession(id)) {
                    try (InputStream in = new FileInputStream(f); OutputStream out = s.openWrite("gravewake", 0, f.length())) {
                        copy(in, out, Long.MAX_VALUE);
                        s.fsync(out);
                    }
                    int flags = PendingIntent.FLAG_UPDATE_CURRENT | (Build.VERSION.SDK_INT >= 31 ? PendingIntent.FLAG_MUTABLE : 0);
                    s.commit(PendingIntent.getBroadcast(act, id, new Intent(act, UpdateReceiver.class), flags).getIntentSender());
                }
            } catch (Exception e) {
                if (id >= 0) try { pi.abandonSession(id); } catch (Exception x) { /* already gone */ }
                toast("The update did not install. The game will try again next time.");
            } finally { busy = false; }
        }, "updater").start());
    }

    private void toast(String s) { ui.post(() -> Toast.makeText(act, s, Toast.LENGTH_LONG).show()); }
}
