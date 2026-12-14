package fun.thunder.lexicon;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.os.Bundle;
import android.webkit.*;
import java.io.InputStreamReader;
import android.widget.FrameLayout;
import java.nio.charset.StandardCharsets;
import java.io.IOException;

public final class MainActivity extends Activity {
    private static final String PAGE = "https://appassets.androidplatform.net/index.html";
    private WebView page;
    public final class CopyBridge {
        @JavascriptInterface public void copy(String text) {
            if (text == null || text.length() > 256) return;
            runOnUiThread(() -> getSystemService(ClipboardManager.class)
                .setPrimaryClip(ClipData.newPlainText("雷霆词语", text)));
        }
    }
    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(0xff96afff);
        if (android.os.Build.VERSION.SDK_INT >= 35) {
            root.setOnApplyWindowInsetsListener((v,insets) -> {
                android.graphics.Insets s = insets.getInsets(android.view.WindowInsets.Type.systemBars()
                    | android.view.WindowInsets.Type.displayCutout() | android.view.WindowInsets.Type.ime());
                v.setPadding(s.left,s.top,s.right,s.bottom);
                return insets;
            });
        }
        page = new WebView(this);
        page.setBackgroundColor(0xffadceff);
        root.addView(page);
        setContentView(root);
        WebSettings s = page.getSettings();
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setDomStorageEnabled(true);
        s.setJavaScriptEnabled(true);
        s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        page.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest req) {return true;}
        });
        page.addJavascriptInterface(new CopyBridge(), "ThunderApp");
        try (InputStreamReader in = new InputStreamReader(getAssets().open("index.html"), StandardCharsets.UTF_8)) {
            StringBuilder html = new StringBuilder();
            char[] buf = new char[8192];
            int n;
            while ((n = in.read(buf)) > 0) html.append(buf, 0, n);
            page.loadDataWithBaseURL(PAGE, html.toString(), "text/html", "UTF-8", null);
        } catch (IOException error) {
            throw new IllegalStateException("Missing bundled page", error);
        }
    }
    @Override public void onBackPressed() {
        page.evaluateJavascript("(function(){let d=document.querySelector('dialog[open]');if(!d)return false;d.close();return true;})()",
            consumed -> {if (!"true".equals(consumed)) finish();});
    }
    @Override protected void onPause(){page.onPause();super.onPause();}
    @Override protected void onResume(){super.onResume();page.onResume();}
    @Override protected void onDestroy(){page.destroy();super.onDestroy();}
}
