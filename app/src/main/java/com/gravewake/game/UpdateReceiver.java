package com.gravewake.game;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInstaller;
import android.widget.Toast;

/** Hears back from Android's installer: shows its question if it has one, or says that the update failed. */
public class UpdateReceiver extends BroadcastReceiver {
    @Override
    @SuppressWarnings("deprecation")
    public void onReceive(Context c, Intent i) {
        int st = i.getIntExtra(PackageInstaller.EXTRA_STATUS, PackageInstaller.STATUS_FAILURE);
        Intent q = i.getParcelableExtra(Intent.EXTRA_INTENT);
        if (Updater.heard(st, i.getStringExtra(PackageInstaller.EXTRA_STATUS_MESSAGE), q)) return;
        if (st == PackageInstaller.STATUS_PENDING_USER_ACTION) {
            if (q != null) c.startActivity(q.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
        } else if (st != PackageInstaller.STATUS_SUCCESS && st != PackageInstaller.STATUS_FAILURE_ABORTED) {
            Toast.makeText(c, "The update did not install. The game will try again next time.", Toast.LENGTH_LONG).show();
        }
    }
}
