from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
source = root / "app/src/main/java/com/uswahkasir/MainActivity.kt"
code = source.read_text(encoding="utf-8")

start = code.index("@Composable\nfun DashboardUswah(")
end = code.index("\n@OptIn(ExperimentalMaterial3Api::class)\n@Composable\nfun KasirScreen(", start)

replacement = r'''@Composable
fun DashboardUswah(
    riwayat: List<TransaksiKasir>,
    onPilihLayanan: (JenisLayanan) -> Unit,
    onRiwayat: () -> Unit,
    onLaporan: () -> Unit,
    onVoucher: () -> Unit,
    onPerdana: () -> Unit
) {
    val hariIni = SimpleDateFormat("dd/MM/yyyy", Locale("in", "ID")).format(Date())
    val transaksiHariIni = riwayat.filter { it.waktu.startsWith(hariIni) }
    val profitHariIni = transaksiHariIni.sumOf { it.biayaAdminAtauLaba }
    val menu = listOf(
        Triple("Pulsa & Paket", "📱", JenisLayanan.PULSA),
        Triple("Top Up E-Wallet", "💳", JenisLayanan.TOP_UP_EWALLET),
        Triple("Tarik Tunai", "💵", JenisLayanan.TARIK_TUNAI),
        Triple("Token PLN", "⚡", JenisLayanan.TOKEN),
        Triple("Aksesori", "🎧", JenisLayanan.AKSESORI),
        Triple("Transfer Bank", "🏦", JenisLayanan.TRANSFER_BANK)
    )
    val warnaMenu = listOf(
        Color(0xFFE7F0FF), Color(0xFFE0F7F1), Color(0xFFFFF2D9),
        Color(0xFFFFE9E9), Color(0xFFEDE8FF), Color(0xFFE2F4FA)
    )
    Column(
        modifier = Modifier.fillMaxSize()
            .background(Color(0xFFF5F7FB))
            .verticalScroll(rememberScrollState())
            .padding(bottom = 18.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Surface(
            modifier = Modifier.fillMaxWidth(),
            shape = RoundedCornerShape(bottomStart = 28.dp, bottomEnd = 28.dp),
            color = Color(0xFF0D2B6B),
            shadowElevation = 7.dp
        ) {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .background(
                        brush = androidx.compose.ui.graphics.Brush.verticalGradient(
                            listOf(Color(0xFF081B48), Color(0xFF0D2B6B), Color(0xFF15449E))
                        )
                    )
                    .padding(start = 18.dp, end = 18.dp, top = 18.dp, bottom = 24.dp),
                verticalArrangement = Arrangement.spacedBy(13.dp)
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Surface(
                        modifier = Modifier.size(42.dp),
                        shape = RoundedCornerShape(15.dp),
                        color = Color.White
                    ) {
                        Box(contentAlignment = Alignment.Center) {
                            Text("▣", color = Color(0xFF0D2B6B),
                                style = MaterialTheme.typography.headlineSmall, fontWeight = FontWeight.ExtraBold)
                        }
                    }
                    Column(Modifier.weight(1f).padding(start = 10.dp)) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Text("Uswah", color = Color.White, fontWeight = FontWeight.ExtraBold,
                                style = MaterialTheme.typography.titleLarge)
                            Text("Kasir", color = Color(0xFFF5B82E), fontWeight = FontWeight.ExtraBold,
                                style = MaterialTheme.typography.titleLarge)
                        }
                        Text("Pembukuan & layanan konter", color = Color(0xFFDCE8FF),
                            style = MaterialTheme.typography.labelSmall)
                    }
                    IconButton(onClick = onLaporan) {
                        Icon(Icons.Outlined.Settings, contentDescription = "Pengaturan",
                            tint = Color.White)
                    }
                }
                Column(
                    modifier = Modifier.fillMaxWidth().padding(top = 2.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.spacedBy(5.dp)
                ) {
                    Text("☾     ✦     🕌     ✦     ☾", color = Color(0xFFFFDFA0),
                        style = MaterialTheme.typography.titleMedium)
                    Text("✦  QS. AL-INSYIRAH : 6  ✦", color = Color(0xFFFFDFA0),
                        style = MaterialTheme.typography.labelMedium, fontWeight = FontWeight.Bold)
                    Text("إِنَّ مَعَ الْعُسْرِ يُسْرًا", color = Color(0xFFFFD66B),
                        style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Bold,
                        fontFamily = androidx.compose.ui.text.font.FontFamily.Serif,
                        textAlign = androidx.compose.ui.text.style.TextAlign.Center)
                    Surface(modifier = Modifier.size(width = 76.dp, height = 1.dp),
                        color = Color(0xFFF5B82E)) {}
                    Text("Sesungguhnya bersama kesulitan ada kemudahan.",
                        color = Color(0xFFE5EEFF), style = MaterialTheme.typography.bodySmall,
                        textAlign = androidx.compose.ui.text.style.TextAlign.Center)
                }
            }
        }

        Column(
            modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text("Selamat bekerja 👋", style = MaterialTheme.typography.titleLarge,
                        fontWeight = FontWeight.ExtraBold, color = Color(0xFF17345F))
                    Text("Semoga hari ini lancar dan berkah", style = MaterialTheme.typography.bodySmall,
                        color = Color(0xFF64748B))
                }
                Surface(shape = RoundedCornerShape(50), color = Color(0xFFE5EEFF)) {
                    Text(hariIni, modifier = Modifier.padding(horizontal = 12.dp, vertical = 8.dp),
                        color = Color(0xFF2457A6), style = MaterialTheme.typography.labelMedium,
                        fontWeight = FontWeight.Bold)
                }
            }

            Row(horizontalArrangement = Arrangement.spacedBy(11.dp), modifier = Modifier.fillMaxWidth()) {
                ElevatedCard(
                    modifier = Modifier.weight(1f),
                    shape = RoundedCornerShape(20.dp),
                    colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFE5F0FF))
                ) {
                    Column(Modifier.fillMaxWidth().padding(14.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Text("▤", color = Color(0xFF2457A6), style = MaterialTheme.typography.titleMedium)
                            Text("  Transaksi Hari Ini", color = Color(0xFF315B91),
                                style = MaterialTheme.typography.labelMedium, fontWeight = FontWeight.SemiBold)
                        }
                        Text(transaksiHariIni.size.toString(), color = Color(0xFF1557B8),
                            style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.ExtraBold)
                        Text("transaksi tersimpan", color = Color(0xFF64748B),
                            style = MaterialTheme.typography.labelSmall)
                    }
                }
                ElevatedCard(
                    modifier = Modifier.weight(1f),
                    shape = RoundedCornerShape(20.dp),
                    colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFE0F7EF))
                ) {
                    Column(Modifier.fillMaxWidth().padding(14.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Text("◆", color = Color(0xFF07836D), style = MaterialTheme.typography.titleMedium)
                            Text("  Profit Hari Ini", color = Color(0xFF26745F),
                                style = MaterialTheme.typography.labelMedium, fontWeight = FontWeight.SemiBold)
                        }
                        Text(formatRupiah(profitHariIni), color = Color(0xFF07836D),
                            style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.ExtraBold)
                        Text("akumulasi admin & laba", color = Color(0xFF548477),
                            style = MaterialTheme.typography.labelSmall)
                    }
                }
            }

            Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth()) {
                Text("Menu Layanan", style = MaterialTheme.typography.titleMedium,
                    fontWeight = FontWeight.ExtraBold, color = Color(0xFF17345F), modifier = Modifier.weight(1f))
                Text("Pilih untuk mulai", style = MaterialTheme.typography.labelSmall, color = Color(0xFF718096))
            }

            menu.chunked(2).forEachIndexed { rowIndex, baris ->
                Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(11.dp)) {
                    baris.forEach { item ->
                        val warna = warnaMenu[menu.indexOf(item)]
                        ElevatedCard(
                            onClick = { onPilihLayanan(item.third) },
                            modifier = Modifier.weight(1f).height(94.dp),
                            shape = RoundedCornerShape(19.dp),
                            colors = CardDefaults.elevatedCardColors(containerColor = Color.White),
                            elevation = CardDefaults.elevatedCardElevation(defaultElevation = 2.dp)
                        ) {
                            Row(
                                Modifier.fillMaxSize().padding(horizontal = 11.dp, vertical = 10.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                Surface(shape = RoundedCornerShape(14.dp), color = warna, modifier = Modifier.size(46.dp)) {
                                    Box(contentAlignment = Alignment.Center) {
                                        Text(item.second, style = MaterialTheme.typography.headlineSmall)
                                    }
                                }
                                Text(item.first, modifier = Modifier.weight(1f).padding(start = 10.dp),
                                    color = Color(0xFF243B5A), style = MaterialTheme.typography.labelLarge,
                                    fontWeight = FontWeight.Bold)
                            }
                        }
                    }
                    if (baris.size == 1) Spacer(Modifier.weight(1f))
                }
            }

            Row(horizontalArrangement = Arrangement.spacedBy(11.dp), modifier = Modifier.fillMaxWidth()) {
                ElevatedCard(onClick = onVoucher, modifier = Modifier.weight(1f).height(88.dp),
                    shape = RoundedCornerShape(18.dp),
                    colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFFFF0D9))) {
                    Row(Modifier.fillMaxSize().padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
                        Text("🎟️", style = MaterialTheme.typography.headlineSmall)
                        Text("Voucher", modifier = Modifier.padding(start = 10.dp),
                            fontWeight = FontWeight.Bold, color = Color(0xFF6C4A12))
                    }
                }
                ElevatedCard(onClick = onPerdana, modifier = Modifier.weight(1f).height(88.dp),
                    shape = RoundedCornerShape(18.dp),
                    colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFE2F4FF))) {
                    Row(Modifier.fillMaxSize().padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
                        Text("📦", style = MaterialTheme.typography.headlineSmall)
                        Text("Kartu Perdana", modifier = Modifier.padding(start = 10.dp),
                            fontWeight = FontWeight.Bold, color = Color(0xFF174D70))
                    }
                }
            }

            Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth()) {
                Text("Aktivitas Transaksi Terbaru", style = MaterialTheme.typography.titleMedium,
                    fontWeight = FontWeight.ExtraBold, color = Color(0xFF17345F), modifier = Modifier.weight(1f))
                TextButton(onClick = onRiwayat) { Text("Lihat Semua") }
            }
            ElevatedCard(shape = RoundedCornerShape(19.dp),
                colors = CardDefaults.elevatedCardColors(containerColor = Color.White)) {
                Column(Modifier.fillMaxWidth().padding(13.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    if (riwayat.isEmpty()) {
                        Text("Belum ada transaksi. Mulai dari menu layanan di atas ya!",
                            color = Color(0xFF718096), style = MaterialTheme.typography.bodySmall)
                    } else {
                        riwayat.take(3).forEachIndexed { index, trx ->
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Surface(shape = CircleShape, color = Color(0xFFE7F0FF), modifier = Modifier.size(38.dp)) {
                                    Box(contentAlignment = Alignment.Center) {
                                        Text("✓", color = Color(0xFF1769E0), fontWeight = FontWeight.Bold)
                                    }
                                }
                                Column(Modifier.weight(1f).padding(start = 10.dp)) {
                                    Text(trx.layanan, color = Color(0xFF243B5A), fontWeight = FontWeight.Bold,
                                        style = MaterialTheme.typography.bodyMedium)
                                    Text(trx.detail + " • " + trx.waktu, color = Color(0xFF718096),
                                        style = MaterialTheme.typography.labelSmall, maxLines = 1)
                                }
                                Text(formatRupiah(trx.totalBayar), color = Color(0xFF07836D),
                                    style = MaterialTheme.typography.labelMedium, fontWeight = FontWeight.Bold)
                            }
                            if (index != riwayat.take(3).lastIndex) HorizontalDivider(color = Color(0xFFE8EEF7))
                        }
                    }
                }
            }
            OutlinedButton(onClick = onLaporan, modifier = Modifier.fillMaxWidth(),
                shape = RoundedCornerShape(14.dp)) {
                Text("📊  Buka Laporan & Pengaturan Tarif")
            }
        }
    }
}
'''
code = code[:start] + replacement + code[end:]
source.write_text(code, encoding="utf-8")
print("USWAH_GEMINI_DASHBOARD_REDESIGN_SUCCESS")


# Migrasi dashboard ke HTML/CSS/JavaScript melalui Android WebView.
# Logika transaksi, penyimpanan, dan halaman native tetap dipertahankan selama migrasi bertahap.
for old_import, new_import in [
    ("import android.os.Bundle", "import android.os.Bundle\nimport android.os.Handler\nimport android.os.Looper\nimport android.webkit.JavascriptInterface\nimport android.webkit.WebView\nimport android.webkit.WebViewClient"),
    ("import androidx.compose.ui.platform.LocalContext", "import androidx.compose.ui.platform.LocalContext\nimport androidx.compose.ui.viewinterop.AndroidView")
]:
    if new_import not in code:
        if old_import not in code:
            raise SystemExit(f"Import anchor not found: {old_import}")
        code = code.replace(old_import, new_import, 1)

html_dashboard = r'''@Composable
fun DashboardUswah(
    riwayat: List<TransaksiKasir>,
    onPilihLayanan: (JenisLayanan) -> Unit,
    onRiwayat: () -> Unit,
    onLaporan: () -> Unit,
    onVoucher: () -> Unit,
    onPerdana: () -> Unit
) {
    val hariIni = SimpleDateFormat("dd/MM/yyyy", Locale("in", "ID")).format(Date())
    val transaksiHariIni = riwayat.filter { it.waktu.startsWith(hariIni) }
    val payload = remember(riwayat, hariIni) {
        JSONObject().apply {
            put("date", hariIni)
            put("count", transaksiHariIni.size)
            put("profit", transaksiHariIni.sumOf { it.biayaAdminAtauLaba })
            put("items", JSONArray().apply {
                riwayat.take(3).forEach { trx ->
                    put(JSONObject().apply {
                        put("name", trx.layanan)
                        put("detail", trx.detail)
                        put("time", trx.waktu)
                        put("amount", trx.totalBayar)
                    })
                }
            })
        }.toString()
    }
    var pageReady by remember { mutableStateOf(false) }

    AndroidView(
        modifier = Modifier.fillMaxSize(),
        factory = { viewContext ->
            WebView(viewContext).apply {
                setBackgroundColor(android.graphics.Color.rgb(245, 247, 251))
                settings.javaScriptEnabled = true
                settings.domStorageEnabled = true
                settings.cacheMode = android.webkit.WebSettings.LOAD_DEFAULT
                isVerticalScrollBarEnabled = false
                overScrollMode = android.view.View.OVER_SCROLL_NEVER
                addJavascriptInterface(object {
                    @JavascriptInterface
                    fun pilihLayanan(key: String) {
                        Handler(Looper.getMainLooper()).post {
                            val layanan = when (key) {
                                "PULSA" -> JenisLayanan.PULSA
                                "TOP_UP_EWALLET" -> JenisLayanan.TOP_UP_EWALLET
                                "TARIK_TUNAI" -> JenisLayanan.TARIK_TUNAI
                                "TOKEN" -> JenisLayanan.TOKEN
                                "AKSESORI" -> JenisLayanan.AKSESORI
                                "TRANSFER_BANK" -> JenisLayanan.TRANSFER_BANK
                                else -> null
                            }
                            layanan?.let(onPilihLayanan)
                        }
                    }

                    @JavascriptInterface
                    fun bukaHalaman(key: String) {
                        Handler(Looper.getMainLooper()).post {
                            when (key) {
                                "riwayat" -> onRiwayat()
                                "laporan" -> onLaporan()
                                "voucher" -> onVoucher()
                                "perdana" -> onPerdana()
                            }
                        }
                    }
                }, "UswahAndroid")
                webViewClient = object : WebViewClient() {
                    override fun onPageFinished(view: WebView, url: String) {
                        pageReady = true
                        view.evaluateJavascript("window.updateUswahDashboard($payload);", null)
                    }
                }
                loadUrl("file:///android_asset/index.html")
            }
        },
        update = { webView ->
            if (pageReady) {
                webView.evaluateJavascript("window.updateUswahDashboard($payload);", null)
            }
        }
    )
}
'''

start = code.index("@Composable\nfun DashboardUswah(")
end = code.index("\n@OptIn(ExperimentalMaterial3Api::class)\n@Composable\nfun KasirScreen(", start)
code = code[:start] + html_dashboard + code[end:]
source.write_text(code, encoding="utf-8")
print("USWAH_HTML_WEBVIEW_DASHBOARD_SUCCESS")
