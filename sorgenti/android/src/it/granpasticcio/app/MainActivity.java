package it.granpasticcio.app;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.view.WindowManager;
import android.webkit.*;

public class MainActivity extends Activity {
  private WebView web;
  private ValueCallback<Uri[]> attesa;

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    web = new WebView(this);
    web.setBackgroundColor(0xFF1B3A9C);
    web.setOverScrollMode(WebView.OVER_SCROLL_NEVER);
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setTextZoom(100);
    web.addJavascriptInterface(new Telefono(), "Telefono");
    web.setWebViewClient(new WebViewClient());
    web.setWebChromeClient(new WebChromeClient() {
      @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
        if (attesa != null) attesa.onReceiveValue(null);
        attesa = cb;
        try { startActivityForResult(p.createIntent(), 1); }
        catch (ActivityNotFoundException e) { attesa = null; return false; }
        return true;
      }
    });
    setContentView(web);
    web.loadUrl("file:///android_asset/index.html");
  }

  @Override protected void onActivityResult(int req, int res, Intent dati) {
    if (req != 1 || attesa == null) return;
    attesa.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(res, dati));
    attesa = null;
  }

  @Override public void onBackPressed() {
    web.evaluateJavascript("window.indietro?indietro():false", new ValueCallback<String>() {
      @Override public void onReceiveValue(String r) { if (!"true".equals(r)) moveTaskToBack(true); }
    });
  }

  private class Telefono {
    @JavascriptInterface public void condividi(final String testo) {
      runOnUiThread(new Runnable() { @Override public void run() {
        Intent i = new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, testo);
        startActivity(Intent.createChooser(i, "Condividi la classifica"));
      }});
    }
  }
}
