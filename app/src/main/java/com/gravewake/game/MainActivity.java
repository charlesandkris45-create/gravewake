package com.gravewake.game;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.widget.Toast;

public class MainActivity extends Activity {
    private WebView web;
    private long lastBack;
    private Updater updater;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        web = new WebView(this);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);                    // keeps your saves
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setTextZoom(100);
        web.setBackgroundColor(0xFF000000);
        web.loadUrl("file:///android_asset/index.html");
        setContentView(web);
        hideBars();
        updater = new Updater(this, web);
        updater.start();
    }

    @Override protected void onDestroy() { updater.close(); super.onDestroy(); }

    private void hideBars() {
        getWindow().getDecorView().setSystemUiVisibility(
                View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
              | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
              | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override
    public void onWindowFocusChanged(boolean focus) {
        super.onWindowFocusChanged(focus);
        if (focus) hideBars();
    }

    // Back closes an open game menu; with none open, press twice to leave.
    @Override
    public void onBackPressed() {
        web.evaluateJavascript(
            "(function(){var o=document.getElementById('opts');if(o&&o.style.display=='flex'){o.querySelector('.x').click();return 1}var m=document.getElementById('menu'),x=m&&m.style.display=='block'&&m.querySelector('.x');"
          + "if(x){x.click();return 1}return 0})()",
            result -> {
                if ("1".equals(result)) return;
                long now = System.currentTimeMillis();
                if (now - lastBack < 2000) finish();
                else {
                    lastBack = now;
                    Toast.makeText(this, "Press back again to quit", Toast.LENGTH_SHORT).show();
                }
            });
    }

    @Override protected void onPause() { super.onPause(); web.onPause(); web.pauseTimers(); }
    @Override protected void onResume() { super.onResume(); web.resumeTimers(); web.onResume(); updater.resume(); }
}
