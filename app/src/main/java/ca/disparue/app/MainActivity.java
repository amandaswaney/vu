package ca.disparue.app;

import android.Manifest;
import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.AlarmManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.graphics.Insets;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.view.WindowInsets;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import androidx.webkit.WebViewAssetLoader;
import java.util.Locale;

/** Shows the game, which lives in the app's own files, and gives it a microphone, a voice and a daily message. */
public class MainActivity extends Activity {
    private static final String HOME = "https://appassets.androidplatform.net/index.html";
    private WebView web;
    private TextToSpeech tts;
    private PermissionRequest mic;
    private int top, bottom;

    @SuppressLint({"SetJavaScriptEnabled", "AddJavascriptInterface"})
    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setDecorFitsSystemWindows(false);
        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(Color.parseColor("#0B0F17"));
        web = new WebView(this);
        web.setBackgroundColor(Color.parseColor("#0B0F17"));
        web.setOverScrollMode(WebView.OVER_SCROLL_NEVER);
        root.addView(web);
        setContentView(root);
        root.setOnApplyWindowInsetsListener((v, in) -> {
            Insets bars = in.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
            Insets ime = in.getInsets(WindowInsets.Type.ime());
            float d = getResources().getDisplayMetrics().density;
            top = Math.round(bars.top / d);
            bottom = ime.bottom > 0 ? 0 : Math.round(bars.bottom / d);
            v.setPadding(0, 0, 0, ime.bottom);
            insets();
            return WindowInsets.CONSUMED;
        });
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setTextZoom(100);
        WebViewAssetLoader files = new WebViewAssetLoader.Builder().addPathHandler("/", new WebViewAssetLoader.AssetsPathHandler(this)).build();
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) { return files.shouldInterceptRequest(r.getUrl()); }
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                if (HOME.startsWith("https://" + r.getUrl().getHost())) return false;
                startActivity(new Intent(Intent.ACTION_VIEW, r.getUrl()));
                return true;
            }
            /** Android may kill the page to free memory. Progress is saved after every step, so open it again. */
            @Override public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) { root.removeView(v); v.destroy(); recreate(); return true; }
            @Override public void onPageFinished(WebView v, String url) { insets(); }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override public void onPermissionRequest(PermissionRequest r) {
                boolean ours = Uri.parse(HOME).getHost().equals(r.getOrigin().getHost());
                boolean audio = r.getResources().length == 1 && PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(r.getResources()[0]);
                if (!ours || !audio) { r.deny(); return; }
                if (checkSelfPermission(Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) r.grant(r.getResources());
                else { mic = r; requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, 1); }
            }
        });
        web.addJavascriptInterface(new Bridge(), "Native");
        if (Build.VERSION.SDK_INT >= 33) getOnBackInvokedDispatcher().registerOnBackInvokedCallback(0, this::back);
        tts = new TextToSpeech(this, ok -> { if (ok == TextToSpeech.SUCCESS && tts != null) tts.setLanguage(Locale.CANADA_FRENCH); });
        web.loadUrl(HOME);
    }

    private void insets() {
        web.evaluateJavascript("document.documentElement.style.setProperty('--top','" + top + "px');document.documentElement.style.setProperty('--bot','" + bottom + "px')", null);
    }

    private void back() { web.evaluateJavascript("window.onBack?window.onBack():false", r -> { if (!"true".equals(r)) moveTaskToBack(true); }); }

    @SuppressWarnings("deprecation") @Override public void onBackPressed() { back(); }

    @Override public void onRequestPermissionsResult(int code, String[] p, int[] g) {
        if (code != 1 || mic == null) return;
        if (g.length > 0 && g[0] == PackageManager.PERMISSION_GRANTED) mic.grant(mic.getResources()); else mic.deny();
        mic = null;
    }

    @Override protected void onResume() { super.onResume(); web.onResume(); cancel(); }
    @Override protected void onPause() { if (tts != null) tts.stop(); super.onPause(); }
    @Override protected void onDestroy() { if (tts != null) { tts.shutdown(); tts = null; } try { web.destroy(); } catch (RuntimeException gone) { /* already closed */ } super.onDestroy(); }

    private PendingIntent ping(String title, String text) {
        Intent i = new Intent(this, Ping.class).putExtra("title", title).putExtra("text", text);
        return PendingIntent.getBroadcast(this, 7, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    }
    private void cancel() { ((AlarmManager) getSystemService(Context.ALARM_SERVICE)).cancel(ping("", "")); }

    private class Bridge {
        /** Live answers can't be recorded in advance, so the phone's own French voice says them. */
        @JavascriptInterface public void speak(String text, String kind) {
            runOnUiThread(() -> {
                if (tts == null) return;
                tts.setPitch("m".equals(kind) ? 0.85f : 1.08f);
                tts.setSpeechRate(0.95f);
                tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, "live");
            });
        }
        @JavascriptInterface public void hush() { runOnUiThread(() -> { if (tts != null) tts.stop(); }); }
        @JavascriptInterface public void askNotify() {
            if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED)
                runOnUiThread(() -> requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, 2));
        }
        @JavascriptInterface public void notify(String title, String text, double ms) {
            ((AlarmManager) getSystemService(Context.ALARM_SERVICE)).setWindow(AlarmManager.RTC, System.currentTimeMillis() + (long) ms, 3600000L, ping(title, text));
        }
        @JavascriptInterface public void cancelNotify() { cancel(); }
    }
}
