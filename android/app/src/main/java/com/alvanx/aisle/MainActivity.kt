package com.alvanx.aisle

import android.annotation.SuppressLint
import android.content.Intent
import android.os.Bundle
import android.view.ViewGroup
import android.widget.FrameLayout
import android.webkit.JavascriptInterface
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import android.webkit.WebView
import androidx.activity.ComponentActivity
import androidx.activity.OnBackPressedCallback
import androidx.activity.enableEdgeToEdge
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import androidx.webkit.WebViewAssetLoader
import androidx.webkit.WebViewClientCompat
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.util.concurrent.Executors

/**
 * Shows the grocery list page, which is bundled inside the app.
 *
 * The page is served from https://appassets.androidplatform.net so that it counts as a
 * normal secure web page: its saved list (localStorage) stays put between launches and
 * copy/paste works. The list is kept on this phone, and can sync with the home computer
 * (web/serve.py) over home Wi-Fi: the page asks [Net] to make those requests, since a web
 * page on its own may not call a plain http:// address on the home network.
 */
class MainActivity : ComponentActivity() {

    private lateinit var web: WebView
    private val net = Executors.newSingleThreadExecutor()

    /** Lets the page reach the home computer. Answers come back through window.__aisleNet. */
    inner class Net {
        @JavascriptInterface
        fun request(id: Int, method: String, url: String, body: String) {
            net.execute {
                var status = 0
                var text = ""
                try {
                    require(url.startsWith("http://") || url.startsWith("https://"))
                    val c = URL(url).openConnection() as HttpURLConnection
                    c.requestMethod = method
                    c.connectTimeout = 4000
                    c.readTimeout = 10000
                    if (method != "GET" && body.isNotEmpty()) {
                        val bytes = body.toByteArray()
                        c.doOutput = true
                        c.setFixedLengthStreamingMode(bytes.size)
                        c.setRequestProperty("Content-Type", "application/json")
                        c.outputStream.use { it.write(bytes) }
                    }
                    status = c.responseCode
                    text = (if (status < 400) c.inputStream else c.errorStream)
                        ?.bufferedReader()?.use { it.readText() } ?: ""
                    c.disconnect()
                } catch (e: Exception) {
                    status = 0
                }
                val js = "window.__aisleNet && window.__aisleNet($id, $status, ${JSONObject.quote(text)})"
                web.post { web.evaluateJavascript(js, null) }
            }
        }
    }

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)

        val loader = WebViewAssetLoader.Builder()
            .addPathHandler("/assets/", WebViewAssetLoader.AssetsPathHandler(this))
            .build()

        web = WebView(this).apply {
            layoutParams = ViewGroup.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.MATCH_PARENT
            )
            settings.javaScriptEnabled = true
            settings.domStorageEnabled = true
            settings.allowFileAccess = false
            settings.allowContentAccess = false
            addJavascriptInterface(Net(), "AisleNative")
            webViewClient = object : WebViewClientCompat() {
                override fun shouldInterceptRequest(
                    view: WebView,
                    request: WebResourceRequest
                ): WebResourceResponse? = loader.shouldInterceptRequest(request.url)

                override fun shouldOverrideUrlLoading(
                    view: WebView,
                    request: WebResourceRequest
                ): Boolean {
                    val url = request.url
                    if (url.host == "appassets.androidplatform.net") return false
                    // Any outside link opens in the phone's browser, not inside the app.
                    runCatching { startActivity(Intent(Intent.ACTION_VIEW, url)) }
                    return true
                }
            }
        }

        // Keep the page clear of the status bar, navigation bar and keyboard.
        // (A WebView ignores its own padding, so the padding goes on a frame around it.)
        val frame = FrameLayout(this).apply { addView(web) }
        ViewCompat.setOnApplyWindowInsetsListener(frame) { v, insets ->
            val bars = insets.getInsets(
                WindowInsetsCompat.Type.systemBars() or
                    WindowInsetsCompat.Type.displayCutout() or
                    WindowInsetsCompat.Type.ime()
            )
            v.setPadding(bars.left, bars.top, bars.right, bars.bottom)
            WindowInsetsCompat.CONSUMED
        }

        setContentView(frame)

        // Back closes whatever is open in the page (a full-screen page, the menu, search)
        // before it leaves the app. The page answers through window.aisleBack().
        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                web.evaluateJavascript("window.aisleBack ? window.aisleBack() : false") { handled ->
                    if (handled != "true") {
                        isEnabled = false
                        onBackPressedDispatcher.onBackPressed()
                        isEnabled = true
                    }
                }
            }
        })

        if (savedInstanceState != null) {
            web.restoreState(savedInstanceState)
        } else {
            web.loadUrl("https://appassets.androidplatform.net/assets/www/index.html")
        }
    }

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        web.saveState(outState)
    }

    override fun onPause() {
        super.onPause()
        web.onPause()
    }

    override fun onResume() {
        super.onResume()
        web.onResume()
    }
}
