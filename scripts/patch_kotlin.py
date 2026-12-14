from pathlib import Path
import sys

source = Path(sys.argv[1]) / "app/src/main/java/com/uswahkasir/MainActivity.kt"
code = source.read_text(encoding="utf-8")

def replace_once(old, new, label):
    global code
    count = code.count(old)
    if count == 0 and label in {
        "header voucher navy dan rapat ke atas",
        "rapatkan konten laporan ke atas",
        "header laporan navy dan teks putih",
        "tampilan kosong riwayat lebih menarik",
        "tampilan kosong laporan lebih menarik"
    }:
        print(f"Lewati patch tampilan {label}: struktur sumber berbeda, lanjut patch lain.")
        return
    if count != 1:
        raise SystemExit(f"Patch {label} gagal: ditemukan {count} bagian, harus tepat 1.")
    code = code.replace(old, new, 1)

replace_once(
    'import androidx.compose.ui.graphics.vector.ImageVector',
    'import androidx.compose.ui.graphics.Color\nimport androidx.compose.ui.graphics.vector.ImageVector',
    "warna UI UswahKasir"
)

replace_once(
    '            MaterialTheme(colorScheme = lightColorScheme()) {',
    '''            MaterialTheme(
                colorScheme = lightColorScheme(
                    primary = Color(0xFF1769E0),
                    onPrimary = Color.White,
                    primaryContainer = Color(0xFFDCEAFF),
                    onPrimaryContainer = Color(0xFF082F67),
                    secondary = Color(0xFF008F83),
                    onSecondary = Color.White,
                    secondaryContainer = Color(0xFFD3F7F0),
                    onSecondaryContainer = Color(0xFF004D46),
                    tertiary = Color(0xFFF2A900),
                    background = Color(0xFFF5F8FF),
                    surface = Color.White
                )
            ) {''',
    "tema biru modern dan aksen warna"
)

replace_once(
    '    PULSA_TOKEN("Pulsa & Token"),',
    '    PULSA("Pulsa"),\n    TOKEN("Token PLN"),',
    "pisahkan menu pulsa dan token"
)

replace_once(
    '                TabUtama.KASIR -> KasirScreen(\n                    daftarTarif = daftarTarif,\n                    tarifPulsaToken = tarifPulsaToken,\n                    daftarAksesori = daftarAksesori,',
    '                TabUtama.KASIR -> KasirScreen(\n                    daftarTarif = daftarTarif,\n                    daftarAksesori = daftarAksesori,',
    "hapus parameter tarif pulsa dari kasir"
)

replace_once(
    '                TabUtama.TARIF -> TarifAdminScreen(\n                    daftarPerKategori = daftarTarif,\n                    tarifPulsaToken = tarifPulsaToken,\n                    onUpdateTarifPulsaToken = { tarifPulsaToken = it }\n                )',
    '                TabUtama.TARIF -> TarifAdminScreen(\n                    daftarPerKategori = daftarTarif\n                )',
    "hapus tarif tetap pulsa-token"
)

replace_once(
    '    var tarifPulsaToken by remember { mutableLongStateOf(2_000L) }\n\n',
    '',
    "hapus state admin tetap"
)

replace_once(
    '    tarifPulsaToken: Long,\n    daftarAksesori: List<ProdukAksesoriUi>,',
    '    daftarAksesori: List<ProdukAksesoriUi>,',
    "hapus parameter tarif dari KasirScreen"
)

replace_once(
    '    var nominalText by remember { mutableStateOf("") }\n    var catatanTujuan by remember { mutableStateOf("") }',
    '    var nominalText by remember { mutableStateOf("") }\n    var hargaModalText by remember { mutableStateOf("") }\n    var hargaJualText by remember { mutableStateOf("") }\n    var catatanTujuan by remember { mutableStateOf("") }',
    "tambah input harga pulsa-token"
)

replace_once(
    '    val nominal = nominalText.toLongOrNull() ?: 0L\n    val produkAksesori = daftarAksesori.firstOrNull { it.id == aksesoriDipilihId }',
    '    val nominal = nominalText.toLongOrNull() ?: 0L\n    val hargaModal = hargaModalText.toLongOrNull() ?: 0L\n    val hargaJual = hargaJualText.toLongOrNull() ?: 0L\n    val labaPulsaToken = hargaJual - hargaModal\n    val produkAksesori = daftarAksesori.firstOrNull { it.id == aksesoriDipilihId }',
    "hitung selisih harga pulsa-token"
)

replace_once(
    '        JenisLayanan.PULSA_TOKEN -> if (nominal > 0L) tarifPulsaToken else 0L',
    '        JenisLayanan.PULSA, JenisLayanan.TOKEN -> 0L',
    "hapus tarif pulsa-token"
)

replace_once(
    '    val totalBayar = if (layananDipilih == JenisLayanan.AKSESORI) {\n        (produkAksesori?.hargaJual ?: 0L) * qtyAksesori\n    } else {\n        nominal + biayaAdmin\n    }',
    '    val totalBayar = when (layananDipilih) {\n        JenisLayanan.AKSESORI -> (produkAksesori?.hargaJual ?: 0L) * qtyAksesori\n        JenisLayanan.PULSA, JenisLayanan.TOKEN -> hargaJual\n        else -> nominal + biayaAdmin\n    }',
    "total bayar pulsa-token memakai harga jual"
)

replace_once(
    '                                layananDipilih = layanan\n                                expandedLayanan = false',
    '                                layananDipilih = layanan\n                                if (layanan == JenisLayanan.PULSA || layanan == JenisLayanan.TOKEN) {\n                                    aplikasiDipilih = "Bukalapak"\n                                }\n                                expandedLayanan = false',
    "set provider awal pulsa-token"
)

replace_once(
    '                    daftarAplikasi.forEach { app ->',
    '                    val pilihanAplikasi = if (layananDipilih == JenisLayanan.PULSA || layananDipilih == JenisLayanan.TOKEN) {\n                        listOf("Bukalapak", "Propana")\n                    } else daftarAplikasi\n                    pilihanAplikasi.forEach { app ->',
    "batasi dropdown pulsa-token"
)

oldForm = '''                OutlinedTextField(
                    value = nominalText,
                    onValueChange = { nominalText = it.filter(Char::isDigit) },
                    label = { Text("Nominal Transaksi (Rp)") },
                    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                    singleLine = true,
                    modifier = Modifier.fillMaxWidth()
                )

                Row(
                    modifier = Modifier.horizontalScroll(rememberScrollState()),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    listOf(20_000L, 50_000L, 100_000L, 200_000L, 500_000L, 1_000_000L).forEach { cepat ->
                        AssistChip(
                            onClick = { nominalText = cepat.toString() },
                            label = { Text(formatRupiah(cepat)) }
                        )
                    }
                }

                OutlinedTextField(
                    value = catatanTujuan,
                    onValueChange = { catatanTujuan = it },
                    label = { Text("No. HP / Rekening / Nama Pelanggan (Opsional)") },
                    singleLine = true,
                    modifier = Modifier.fillMaxWidth()
                )'''
newForm = '''                if (layananDipilih == JenisLayanan.PULSA || layananDipilih == JenisLayanan.TOKEN) {
                    OutlinedTextField(
                        value = hargaModalText,
                        onValueChange = { hargaModalText = it.filter(Char::isDigit) },
                        label = { Text("Harga Modal (Rp)") },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth()
                    )
                    OutlinedTextField(
                        value = hargaJualText,
                        onValueChange = { hargaJualText = it.filter(Char::isDigit) },
                        label = { Text("Harga Jual (Rp)") },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth()
                    )
                    OutlinedTextField(
                        value = catatanTujuan,
                        onValueChange = { catatanTujuan = it },
                        label = { Text("No. HP / ID Pelanggan (Opsional)") },
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth()
                    )
                } else {
                    OutlinedTextField(
                        value = nominalText,
                        onValueChange = { nominalText = it.filter(Char::isDigit) },
                        label = { Text("Nominal Transaksi (Rp)") },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth()
                    )

                    Row(
                        modifier = Modifier.horizontalScroll(rememberScrollState()),
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        listOf(20_000L, 50_000L, 100_000L, 200_000L, 500_000L, 1_000_000L).forEach { cepat ->
                            AssistChip(
                                onClick = { nominalText = cepat.toString() },
                                label = { Text(formatRupiah(cepat)) }
                            )
                        }
                    }

                    OutlinedTextField(
                        value = catatanTujuan,
                        onValueChange = { catatanTujuan = it },
                        label = { Text("No. HP / Rekening / Nama Pelanggan (Opsional)") },
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth()
                    )
                }'''
replace_once(oldForm, newForm, "form harga modal dan jual")

replace_once(
    '                    if (layananDipilih != JenisLayanan.AKSESORI) {\n                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {\n                            Text("Nominal Pokok")\n                            Text(formatRupiah(nominal), fontWeight = FontWeight.Medium)\n                        }\n                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {\n                            Text("Biaya Admin")\n                            Text(formatRupiah(biayaAdmin), fontWeight = FontWeight.Medium)\n                        }\n                    } else {',
    '                    if (layananDipilih == JenisLayanan.PULSA || layananDipilih == JenisLayanan.TOKEN) {\n                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {\n                            Text("Harga Modal")\n                            Text(formatRupiah(hargaModal), fontWeight = FontWeight.Medium)\n                        }\n                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {\n                            Text("Harga Jual")\n                            Text(formatRupiah(hargaJual), fontWeight = FontWeight.Medium)\n                        }\n                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {\n                            Text("Profit")\n                            Text(formatRupiah(labaPulsaToken), fontWeight = FontWeight.Bold, color = MaterialTheme.colorScheme.primary)\n                        }\n                    } else if (layananDipilih != JenisLayanan.AKSESORI) {\n                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {\n                            Text("Nominal Pokok")\n                            Text(formatRupiah(nominal), fontWeight = FontWeight.Medium)\n                        }\n                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {\n                            Text("Biaya Admin")\n                            Text(formatRupiah(biayaAdmin), fontWeight = FontWeight.Medium)\n                        }\n                    } else {',
    "tampilkan modal-jual-profit"
)

oldSave = '''                    } else {
                        if (nominal <= 0L) {
                            pesanSnackbar = "Masukkan nominal transaksi terlebih dahulu."
                        } else {
                            val tipeTransfer = if (layananDipilih == JenisLayanan.TRANSFER_BANK) {
                                if (isAntarBank) " (Antar Bank)" else " (Sesama Bank)"
                            } else ""
                            val infoTujuan = if (catatanTujuan.isNotBlank()) " • $catatanTujuan" else ""

                            onSimpanTransaksi(
                                TransaksiKasir(
                                    id = (System.currentTimeMillis() % 1_000_000).toInt(),
                                    waktu = waktu,
                                    layanan = layananDipilih.label + tipeTransfer,
                                    detail = "$aplikasiDipilih$infoTujuan",
                                    nominalPokok = nominal,
                                    biayaAdminAtauLaba = biayaAdmin,
                                    totalBayar = totalBayar
                                ),
                                null,
                                0
                            )
                            nominalText = ""
                            catatanTujuan = ""
                            pesanSnackbar = "Transaksi berhasil dicatat!"
                        }
                    }'''
newSave = '''                    } else if (layananDipilih == JenisLayanan.PULSA || layananDipilih == JenisLayanan.TOKEN) {
                        if (hargaModal <= 0L || hargaJual <= 0L) {
                            pesanSnackbar = "Isi harga modal dan harga jual terlebih dahulu."
                        } else {
                            val infoTujuan = if (catatanTujuan.isNotBlank()) " • $catatanTujuan" else ""
                            onSimpanTransaksi(
                                TransaksiKasir(
                                    id = (System.currentTimeMillis() % 1_000_000).toInt(),
                                    waktu = waktu,
                                    layanan = layananDipilih.label,
                                    detail = "$aplikasiDipilih$infoTujuan",
                                    nominalPokok = hargaModal,
                                    biayaAdminAtauLaba = labaPulsaToken,
                                    totalBayar = hargaJual
                                ),
                                null,
                                0
                            )
                            hargaModalText = ""
                            hargaJualText = ""
                            catatanTujuan = ""
                            pesanSnackbar = "Transaksi berhasil dicatat!"
                        }
                    } else {
                        if (nominal <= 0L) {
                            pesanSnackbar = "Masukkan nominal transaksi terlebih dahulu."
                        } else {
                            val tipeTransfer = if (layananDipilih == JenisLayanan.TRANSFER_BANK) {
                                if (isAntarBank) " (Antar Bank)" else " (Sesama Bank)"
                            } else ""
                            val infoTujuan = if (catatanTujuan.isNotBlank()) " • $catatanTujuan" else ""

                            onSimpanTransaksi(
                                TransaksiKasir(
                                    id = (System.currentTimeMillis() % 1_000_000).toInt(),
                                    waktu = waktu,
                                    layanan = layananDipilih.label + tipeTransfer,
                                    detail = "$aplikasiDipilih$infoTujuan",
                                    nominalPokok = nominal,
                                    biayaAdminAtauLaba = biayaAdmin,
                                    totalBayar = totalBayar
                                ),
                                null,
                                0
                            )
                            nominalText = ""
                            catatanTujuan = ""
                            pesanSnackbar = "Transaksi berhasil dicatat!"
                        }
                    }'''
replace_once(oldSave, newSave, "simpan transaksi pulsa-token")

replace_once(
    'fun TarifAdminScreen(\n    daftarPerKategori: MutableMap<KategoriTarif, List<RentangAdminUi>>,\n    tarifPulsaToken: Long,\n    onUpdateTarifPulsaToken: (Long) -> Unit\n)',
    'fun TarifAdminScreen(\n    daftarPerKategori: MutableMap<KategoriTarif, List<RentangAdminUi>>\n)',
    "hapus parameter tarif pulsa-token di pengaturan"
)

oldTarifField = '''            OutlinedTextField(
                value = tarifPulsaToken.toString(),
                onValueChange = { onUpdateTarifPulsaToken(it.filter(Char::isDigit).toLongOrNull() ?: 0L) },
                label = { Text("Admin Tetap Pulsa & Token (Rp)") },
                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                singleLine = true,
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp, vertical = 4.dp)
            )

'''
replace_once(oldTarifField, "", "hapus kolom admin tetap pulsa-token")


replace_once(
    '''            TopAppBar(
                title = {
                    Column {
                        Text("UswahKasir", fontWeight = FontWeight.Bold)
                        Text(
                            "Uswah Cell • Transaksi & Biaya Admin",
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }
                }
            )''',
    '''            TopAppBar(
                title = {
                    Row(
                        modifier = Modifier.fillMaxWidth().padding(vertical = 6.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        Surface(
                            shape = RoundedCornerShape(18.dp),
                            color = Color(0xFF1769E0),
                            modifier = Modifier.size(54.dp)
                        ) {
                            Box(contentAlignment = Alignment.Center) {
                                Text("✨", style = MaterialTheme.typography.headlineSmall)
                            }
                        }
                        Column(
                            modifier = Modifier.weight(1f),
                            verticalArrangement = Arrangement.spacedBy(3.dp)
                        ) {
                            Text(
                                "SELAMAT DATANG",
                                style = MaterialTheme.typography.labelSmall,
                                fontWeight = FontWeight.Bold,
                                color = MaterialTheme.colorScheme.primary
                            )
                            Text(
                                "UswahKasir",
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.ExtraBold,
                                color = MaterialTheme.colorScheme.onSurface
                            )
                            Text(
                                "Pelayanan ramah, transaksi lancar, rezeki bertambah ✨",
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFFDCEAFF)
                )
            )''',
    "header sapaan dan motivasi UswahKasir"
)


replace_once(
'''                title = { Text("Riwayat Transaksi", fontWeight = FontWeight.SemiBold) },''',
'''                title = { Text("Riwayat Transaksi", fontWeight = FontWeight.SemiBold, color = Color.White) },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFF102B59),
                    titleContentColor = Color.White,
                    navigationIconContentColor = Color.White,
                    actionIconContentColor = Color.White
                ),''',
    "header riwayat navy dan teks putih"
)
replace_once(
'''            TopAppBar(
                title = {
                    Column {
                        Text("Stok Aksesori", fontWeight = FontWeight.SemiBold)''',
'''            TopAppBar(
                title = {
                    Column {
                        Text("Stok Aksesori", fontWeight = FontWeight.SemiBold, color = Color.White)''',
    "judul aksesori putih"
)
replace_once(
'''                        )
                    }
                }
            )
        },
        floatingActionButton = {''',
'''                        )
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFF102B59),
                    titleContentColor = Color.White,
                    navigationIconContentColor = Color.White,
                    actionIconContentColor = Color.White
                )
            )
        },
        floatingActionButton = {''',
    "header aksesori navy"
)
replace_once(
'''    Scaffold(topBar = {
        TopAppBar(title = { Text("Edit Voucher & Perdana", fontWeight = FontWeight.Bold) },
            navigationIcon = { TextButton(onClick = onBack) { Text("‹ Kembali") } })
    }) { padding ->
        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp), verticalArrangement = Arrangement.spacedBy(13.dp)) {''',
'''    Scaffold(topBar = {
        TopAppBar(
            title = { Text("Voucher & Perdana", fontWeight = FontWeight.Bold, color = Color.White) },
            navigationIcon = { TextButton(onClick = onBack) { Text("‹ Kembali", color = Color.White) } },
            colors = TopAppBarDefaults.topAppBarColors(
                containerColor = Color(0xFF102B59),
                titleContentColor = Color.White,
                navigationIconContentColor = Color.White
            )
        )
    }) { padding ->
        Column(Modifier.fillMaxSize().background(Color(0xFFF3F7FF)).padding(padding)
            .padding(horizontal = 12.dp, vertical = 6.dp),
            verticalArrangement = Arrangement.spacedBy(9.dp)) {''',
    "header voucher navy dan rapat ke atas"
)
# Reverted experimental layout patch: rapatkan konten laporan ke atas
replace_once(
'''            actions = { TextButton(onClick = { bukaPengaturanTarif = true }) {
                Icon(Icons.Outlined.Tune, contentDescription = null); Text(" Tarif")
            } }
        )''',
'''            actions = { TextButton(onClick = { bukaPengaturanTarif = true }) {
                Icon(Icons.Outlined.Tune, contentDescription = null); Text(" Tarif")
            } },
            colors = TopAppBarDefaults.topAppBarColors(
                containerColor = Color(0xFF102B59),
                titleContentColor = Color.White,
                navigationIconContentColor = Color.White,
                actionIconContentColor = Color.White
            )
        )''',
    "header laporan navy dan teks putih"
)
# Reverted experimental layout patch: tampilan kosong riwayat lebih menarik
# Reverted experimental layout patch: tampilan kosong laporan lebih menarik
# Reverted experimental layout patch: kurangi ruang samping dan rapikan riwayat
# Reverted experimental layout patch: rapatkan kolom pencarian aksesori

source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_SUCCESS")


# Durable local storage for accessory inventory and transaction history.
replace_once(
    'import android.os.Bundle',
    'import android.os.Bundle\nimport android.content.Context',
    'import Context untuk penyimpanan lokal'
)
replace_once(
    'import androidx.compose.runtime.*',
    'import androidx.compose.runtime.*\nimport androidx.compose.ui.platform.LocalContext\nimport org.json.JSONArray\nimport org.json.JSONObject',
    'import penyimpanan JSON'
)
helpers = r'''
private const val PREFS_USWAH = "uswah_kasir_data"
private const val KEY_AKSESORI = "aksesori_json"
private const val KEY_RIWAYAT = "riwayat_json"

private fun simpanAksesori(context: Context, items: List<ProdukAksesoriUi>) {
    val array = JSONArray()
    items.forEach { item ->
        array.put(JSONObject().apply {
            put("id", item.id); put("nama", item.nama); put("kategori", item.kategori)
            put("hargaJual", item.hargaJual); put("hargaModal", item.hargaModal)
            put("stok", item.stok); put("stokMinimum", item.stokMinimum)
        })
    }
    context.getSharedPreferences(PREFS_USWAH, Context.MODE_PRIVATE).edit()
        .putString(KEY_AKSESORI, array.toString()).apply()
}

private fun muatAksesori(context: Context): List<ProdukAksesoriUi>? = runCatching {
    val raw = context.getSharedPreferences(PREFS_USWAH, Context.MODE_PRIVATE)
        .getString(KEY_AKSESORI, null) ?: return null
    val array = JSONArray(raw)
    List(array.length()) { i -> array.getJSONObject(i).let { o ->
        ProdukAksesoriUi(o.getInt("id"), o.getString("nama"), o.getString("kategori"),
            o.getLong("hargaJual"), o.getLong("hargaModal"), o.getInt("stok"), o.optInt("stokMinimum", 3))
    } }
}.getOrNull()

private fun simpanRiwayat(context: Context, items: List<TransaksiKasir>) {
    val array = JSONArray()
    items.forEach { item ->
        array.put(JSONObject().apply {
            put("id", item.id); put("waktu", item.waktu); put("layanan", item.layanan)
            put("detail", item.detail); put("nominalPokok", item.nominalPokok)
            put("biaya", item.biayaAdminAtauLaba); put("total", item.totalBayar)
        })
    }
    context.getSharedPreferences(PREFS_USWAH, Context.MODE_PRIVATE).edit()
        .putString(KEY_RIWAYAT, array.toString()).apply()
}

private fun muatRiwayat(context: Context): List<TransaksiKasir> = runCatching {
    val raw = context.getSharedPreferences(PREFS_USWAH, Context.MODE_PRIVATE)
        .getString(KEY_RIWAYAT, null) ?: return emptyList()
    val array = JSONArray(raw)
    List(array.length()) { i -> array.getJSONObject(i).let { o ->
        TransaksiKasir(o.getInt("id"), o.getString("waktu"), o.getString("layanan"),
            o.getString("detail"), o.getLong("nominalPokok"), o.getLong("biaya"), o.getLong("total"))
    } }
}.getOrDefault(emptyList())

'''
replace_once(
    '@Composable\nfun UswahKasirApp() {',
    helpers + '@Composable\nfun UswahKasirApp() {',
    'helper penyimpanan inventaris dan riwayat'
)

old_state = '''    var daftarAksesori by remember {
        mutableStateOf(
            listOf(
                ProdukAksesoriUi(1, "Kabel Data Type-C Fast Charge", "Kabel & Charger", 25_000, 14_000, 8, 3),
                ProdukAksesoriUi(2, "Adaptor Charger 20W", "Kabel & Charger", 55_000, 35_000, 2, 3),
                ProdukAksesoriUi(3, "Handsfree Earphone Jack 3.5mm", "Audio", 20_000, 11_000, 6, 3),
                ProdukAksesoriUi(4, "Tempered Glass Bening", "Pelindung Layar", 15_000, 7_500, 1, 3)
            )
        )
    }

    var riwayatTransaksi by remember { mutableStateOf(listOf<TransaksiKasir>()) }'''
new_state = '''    val context = LocalContext.current
    val stokAwal = listOf(
        ProdukAksesoriUi(1, "Kabel Data Type-C Fast Charge", "Kabel & Charger", 25_000, 14_000, 8, 3),
        ProdukAksesoriUi(2, "Adaptor Charger 20W", "Kabel & Charger", 55_000, 35_000, 2, 3),
        ProdukAksesoriUi(3, "Handsfree Earphone Jack 3.5mm", "Audio", 20_000, 11_000, 6, 3),
        ProdukAksesoriUi(4, "Tempered Glass Bening", "Pelindung Layar", 15_000, 7_500, 1, 3)
    )
    var daftarAksesori by remember { mutableStateOf(muatAksesori(context) ?: stokAwal) }
    var riwayatTransaksi by remember { mutableStateOf(muatRiwayat(context)) }
    LaunchedEffect(daftarAksesori) { simpanAksesori(context, daftarAksesori) }
    LaunchedEffect(riwayatTransaksi) { simpanRiwayat(context, riwayatTransaksi) }'''
replace_once(old_state, new_state, 'muat dan simpan state lokal')

replace_once(
    '    var tampilDialogTambahBarang by remember { mutableStateOf(false) }',
    '    var tampilDialogTambahBarang by remember { mutableStateOf(false) }\n    var barangDiedit by remember { mutableStateOf<ProdukAksesoriUi?>(null) }',
    'state dialog edit barang'
)
replace_once(
'''                        onUbahStok = { delta ->
                            onUpdateDaftar(
                                daftarBarang.map { item ->
                                    if (item.id == barang.id) {
                                        item.copy(stok = (item.stok + delta).coerceAtLeast(0))
                                    } else item
                                }
                            )
                        }
''',
'''                        onUbahStok = { delta ->
                            onUpdateDaftar(daftarBarang.map { item ->
                                if (item.id == barang.id) item.copy(stok = (item.stok + delta).coerceAtLeast(0)) else item
                            })
                        },
                        onEdit = { barangDiedit = barang }
''',
    'aksi edit barang'
)
replace_once(
'''        )
    }
}

@Composable
private fun KartuStokBarang(''',
'''        )
    }

    barangDiedit?.let { barang ->
        DialogTambahBarangAksesori(
            kategoriPilihan = kategoriList.filterNot { it == "Semua" },
            onDismiss = { barangDiedit = null },
            onSimpan = { nama, kategori, jual, modal, stok, minStok ->
                onUpdateDaftar(daftarBarang.map { item ->
                    if (item.id == barang.id) item.copy(nama = nama, kategori = kategori,
                        hargaJual = jual, hargaModal = modal, stok = stok, stokMinimum = minStok) else item
                })
                barangDiedit = null
            },
            barangAwal = barang
        )
    }
}

@Composable
private fun KartuStokBarang(''',
    'dialog edit barang'
)
replace_once(
'''private fun KartuStokBarang(
    barang: ProdukAksesoriUi,
    onUbahStok: (Int) -> Unit
)''',
'''private fun KartuStokBarang(
    barang: ProdukAksesoriUi,
    onUbahStok: (Int) -> Unit,
    onEdit: () -> Unit
)''',
    'parameter edit kartu stok'
)
replace_once(
'''                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    FilledTonalIconButton(''',
'''                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    FilledTonalIconButton(onClick = onEdit, modifier = Modifier.size(34.dp)) {
                        Icon(Icons.Outlined.Edit, contentDescription = "Edit barang", modifier = Modifier.size(18.dp))
                    }
                    FilledTonalIconButton(''',
    'tombol edit pada kartu'
)
replace_once(
'''private fun DialogTambahBarangAksesori(
    kategoriPilihan: List<String>,
    onDismiss: () -> Unit,
    onSimpan: (String, String, Long, Long, Int, Int) -> Unit
) {
    var nama by remember { mutableStateOf("") }
    var kategori by remember { mutableStateOf(kategoriPilihan.firstOrNull() ?: "Lainnya") }
    var hargaJualText by remember { mutableStateOf("") }
    var hargaModalText by remember { mutableStateOf("") }
    var stokAwalText by remember { mutableStateOf("1") }
    var stokMinText by remember { mutableStateOf("3") }''',
'''private fun DialogTambahBarangAksesori(
    kategoriPilihan: List<String>,
    onDismiss: () -> Unit,
    onSimpan: (String, String, Long, Long, Int, Int) -> Unit,
    barangAwal: ProdukAksesoriUi? = null
) {
    var nama by remember(barangAwal?.id) { mutableStateOf(barangAwal?.nama ?: "") }
    var kategori by remember(barangAwal?.id) { mutableStateOf(barangAwal?.kategori ?: (kategoriPilihan.firstOrNull() ?: "Lainnya")) }
    var hargaJualText by remember(barangAwal?.id) { mutableStateOf(barangAwal?.hargaJual?.toString() ?: "") }
    var hargaModalText by remember(barangAwal?.id) { mutableStateOf(barangAwal?.hargaModal?.toString() ?: "") }
    var stokAwalText by remember(barangAwal?.id) { mutableStateOf(barangAwal?.stok?.toString() ?: "1") }
    var stokMinText by remember(barangAwal?.id) { mutableStateOf(barangAwal?.stokMinimum?.toString() ?: "3") }''',
    'dialog tambah dan edit reusable'
)
replace_once(
    'title = { Text("Tambah Aksesori") },',
    'title = { Text(if (barangAwal == null) "Tambah Aksesori" else "Edit Aksesori") },',
    'judul dialog sesuai mode'
)

source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_PERSISTENCE_AND_EDIT_SUCCESS")


# Perbaikan lanjutan berdasarkan masukan penggunaan aplikasi.
replace_once(
    '                TabUtama.RIWAYAT -> RiwayatScreen(\n                    riwayat = riwayatTransaksi,\n                    onHapusSemua = { riwayatTransaksi = emptyList() }\n                )',
    '                TabUtama.RIWAYAT -> RiwayatScreen(riwayat = riwayatTransaksi)',
    'hilangkan aksi reset riwayat'
)
replace_once(
    'fun RiwayatScreen(\n    riwayat: List<TransaksiKasir>,\n    onHapusSemua: () -> Unit\n)',
    'fun RiwayatScreen(riwayat: List<TransaksiKasir>)',
    'hapus callback reset riwayat'
)
replace_once(
    '''                actions = {
                    if (riwayat.isNotEmpty()) {
                        TextButton(onClick = onHapusSemua) {
                            Text("Reset")
                        }
                    }
                }
''',
    '',
    'hapus tombol reset dari riwayat'
)
replace_once(
    '''                    KartuStokBarang(
                        barang = barang,
                        onUbahStok = { delta ->
                            onUpdateDaftar(daftarBarang.map { item ->
                                if (item.id == barang.id) item.copy(stok = (item.stok + delta).coerceAtLeast(0)) else item
                            })
                        },
                        onEdit = { barangDiedit = barang }
                    )''',
    '''                    KartuStokBarang(
                        barang = barang,
                        onEdit = { barangDiedit = barang }
                    )''',
    'pindahkan tombol tambah kurangi stok ke dialog edit'
)
replace_once(
    '''private fun KartuStokBarang(
    barang: ProdukAksesoriUi,
    onUbahStok: (Int) -> Unit,
    onEdit: () -> Unit
)''',
    '''private fun KartuStokBarang(
    barang: ProdukAksesoriUi,
    onEdit: () -> Unit
)''',
    'sederhanakan kartu stok'
)
replace_once(
    '''                    FilledTonalIconButton(
                        onClick = { onUbahStok(-1) },
                        enabled = barang.stok > 0,
                        modifier = Modifier.size(34.dp)
                    ) {
                        Icon(Icons.Outlined.Remove, contentDescription = "Kurangi stok 1", modifier = Modifier.size(18.dp))
                    }
                    Text(
                        text = "Stok: ${barang.stok}",
                        style = MaterialTheme.typography.bodyMedium,
                        fontWeight = FontWeight.SemiBold,
                        modifier = Modifier.padding(horizontal = 4.dp)
                    )
                    FilledTonalIconButton(
                        onClick = { onUbahStok(1) },
                        modifier = Modifier.size(34.dp)
                    ) {
                        Icon(Icons.Outlined.Add, contentDescription = "Tambah stok 1", modifier = Modifier.size(18.dp))
                    }''',
    '''                    Text(
                        text = "Stok: ${barang.stok}",
                        style = MaterialTheme.typography.bodyMedium,
                        fontWeight = FontWeight.SemiBold,
                        modifier = Modifier.padding(horizontal = 4.dp)
                    )''',
    'hilangkan kontrol stok dari luar edit'
)
replace_once(
    '''                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(
                        value = stokAwalText,
                        onValueChange = { stokAwalText = it.filter(Char::isDigit) },
                        label = { Text("Stok Awal") },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        singleLine = true,
                        modifier = Modifier.weight(1f)
                    )
                    OutlinedTextField(
                        value = stokMinText,
                        onValueChange = { stokMinText = it.filter(Char::isDigit) },
                        label = { Text("Batas Min") },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        singleLine = true,
                        modifier = Modifier.weight(1f)
                    )
                }''',
    '''                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(
                        value = stokAwalText,
                        onValueChange = { stokAwalText = it.filter(Char::isDigit) },
                        label = { Text(if (barangAwal == null) "Stok Awal" else "Jumlah Stok") },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        singleLine = true,
                        modifier = Modifier.weight(1f)
                    )
                    OutlinedTextField(
                        value = stokMinText,
                        onValueChange = { stokMinText = it.filter(Char::isDigit) },
                        label = { Text("Batas Min") },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        singleLine = true,
                        modifier = Modifier.weight(1f)
                    )
                }
                if (barangAwal != null) {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(8.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        OutlinedButton(
                            onClick = {
                                val stok = stokAwalText.toIntOrNull() ?: barangAwal.stok
                                stokAwalText = (stok - 1).coerceAtLeast(0).toString()
                            },
                            enabled = (stokAwalText.toIntOrNull() ?: barangAwal.stok) > 0,
                            modifier = Modifier.weight(1f)
                        ) { Text("− Kurangi") }
                        OutlinedButton(
                            onClick = {
                                val stok = stokAwalText.toIntOrNull() ?: barangAwal.stok
                                stokAwalText = (stok + 1).toString()
                            },
                            modifier = Modifier.weight(1f)
                        ) { Text("+ Tambah") }
                    }
                }''',
    'tombol tambah dan kurangi stok di dalam edit barang'
)
replace_once(
    '''            ExposedDropdownMenuBox(
                expanded = expandedLayanan,
                onExpandedChange = { expandedLayanan = !expandedLayanan }
            ) {''',
    '''            if (layananDipilih == JenisLayanan.TOP_UP_EWALLET) {
                ElevatedCard(
                    shape = RoundedCornerShape(18.dp),
                    colors = CardDefaults.elevatedCardColors(
                        containerColor = MaterialTheme.colorScheme.secondaryContainer
                    ),
                    modifier = Modifier.fillMaxWidth()
                ) {
                    Row(
                        modifier = Modifier.fillMaxWidth().padding(16.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        Surface(
                            shape = CircleShape,
                            color = MaterialTheme.colorScheme.secondary,
                            modifier = Modifier.size(48.dp)
                        ) {
                            Box(contentAlignment = Alignment.Center) {
                                Icon(
                                    Icons.Outlined.AccountBalanceWallet,
                                    contentDescription = null,
                                    tint = Color.White,
                                    modifier = Modifier.size(26.dp)
                                )
                            }
                        }
                        Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
                            Text("Top Up E-Wallet", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold)
                            Text(
                                "Pilih provider, masukkan nominal, lalu cek biaya admin sebelum transaksi.",
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSecondaryContainer
                            )
                        }
                    }
                }
                Text(
                    "Layanan populer: DANA • GoPay • OVO • ShopeePay",
                    style = MaterialTheme.typography.labelMedium,
                    color = MaterialTheme.colorScheme.primary
                )
            }

            ExposedDropdownMenuBox(
                expanded = expandedLayanan,
                onExpandedChange = { expandedLayanan = !expandedLayanan }
            ) {''',
    'isi area atas top up ewallet'
)
replace_once(
    '''    context.getSharedPreferences(PREFS_USWAH, Context.MODE_PRIVATE).edit()
        .putString(KEY_RIWAYAT, array.toString()).apply()''',
    '''    // Riwayat tidak dipangkas berdasarkan tanggal; data tetap tersimpan sampai pengguna menghapus data aplikasi.
    context.getSharedPreferences(PREFS_USWAH, Context.MODE_PRIVATE).edit()
        .putString(KEY_RIWAYAT, array.toString()).apply()''',
    'simpan riwayat tanpa masa kedaluwarsa'
)

source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_FEEDBACK_SUCCESS")

replace_once(
    'import androidx.compose.foundation.shape.RoundedCornerShape',
    'import androidx.compose.foundation.shape.RoundedCornerShape\nimport androidx.compose.foundation.shape.CircleShape',
    'import bentuk lingkaran untuk banner top up'
)
source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_IMPORTS_SUCCESS")

# Tampilkan tanggal lengkap agar arsip transaksi jangka panjang mudah ditelusuri.
replace_once(
    'val waktu = SimpleDateFormat("HH:mm", Locale("in", "ID")).format(Date())',
    'val waktu = SimpleDateFormat("dd/MM/yyyy HH:mm", Locale("in", "ID")).format(Date())',
    'tanggal dan jam transaksi'
)
source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_TRANSACTION_TIMESTAMP_SUCCESS")

# Pilihan aksesori dibuat berupa kartu yang langsung bisa disentuh di layar kasir.
replace_once(
'''                ExposedDropdownMenuBox(
                    expanded = expandedAksesori,
                    onExpandedChange = { expandedAksesori = !expandedAksesori }
                ) {
                    OutlinedTextField(
                        value = produkAksesori?.let { "${it.nama} (Stok: ${it.stok})" } ?: "Pilih Aksesori",
                        onValueChange = {},
                        readOnly = true,
                        label = { Text("Pilih Produk Aksesori") },
                        trailingIcon = { ExposedDropdownMenuDefaults.TrailingIcon(expanded = expandedAksesori) },
                        modifier = Modifier
                            .menuAnchor()
                            .fillMaxWidth()
                    )
                    ExposedDropdownMenu(
                        expanded = expandedAksesori,
                        onDismissRequest = { expandedAksesori = false }
                    ) {
                        daftarAksesori.forEach { item ->
                            DropdownMenuItem(
                                text = {
                                    Text("${item.nama} • ${formatRupiah(item.hargaJual)} (Stok: ${item.stok})")
                                },
                                onClick = {
                                    aksesoriDipilihId = item.id
                                    expandedAksesori = false
                                }
                            )
                        }
                    }
                }''',
'''                Text("Pilih barang yang dibeli", style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.Bold)
                if (daftarAksesori.isEmpty()) {
                    Text("Belum ada barang. Tambahkan dahulu di menu Aksesori.", color = MaterialTheme.colorScheme.error)
                } else {
                    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        daftarAksesori.forEach { item ->
                            ElevatedCard(
                                onClick = { aksesoriDipilihId = item.id },
                                modifier = Modifier.fillMaxWidth(),
                                shape = RoundedCornerShape(14.dp),
                                colors = CardDefaults.elevatedCardColors(
                                    containerColor = if (aksesoriDipilihId == item.id)
                                        MaterialTheme.colorScheme.secondaryContainer
                                    else MaterialTheme.colorScheme.surface
                                )
                            ) {
                                Row(
                                    modifier = Modifier.fillMaxWidth().padding(14.dp),
                                    verticalAlignment = Alignment.CenterVertically,
                                    horizontalArrangement = Arrangement.SpaceBetween
                                ) {
                                    Column(modifier = Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(3.dp)) {
                                        Text(item.nama, fontWeight = FontWeight.SemiBold)
                                        Text("Stok: ${item.stok} • ${formatRupiah(item.hargaJual)}", style = MaterialTheme.typography.bodySmall)
                                    }
                                    if (aksesoriDipilihId == item.id) {
                                        Icon(Icons.Outlined.CheckCircle, contentDescription = "Dipilih", tint = MaterialTheme.colorScheme.primary)
                                    } else {
                                        Icon(Icons.Outlined.RadioButtonUnchecked, contentDescription = "Pilih barang", tint = MaterialTheme.colorScheme.outline)
                                    }
                                }
                            }
                        }
                    }
                }''',
    "buat pilihan produk aksesori langsung bisa diklik"
)
replace_once(
    'Text("Simpan Transaksi", style = MaterialTheme.typography.titleMedium)',
    'Text(if (layananDipilih == JenisLayanan.AKSESORI) "Jual Aksesori & Simpan" else "Simpan Transaksi", style = MaterialTheme.typography.titleMedium)',
    "label tombol jual aksesori"
)
source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_ACCESSORY_SELL_CLICK_SUCCESS")


# Revamp menu Kasir: layanan berupa kartu pilihan dan provider sesuai jenis layanan.
replace_once(
    '    PULSA("Pulsa"),',
    '    PULSA("Pulsa / Kuota Elektrik"),',
    "label pulsa dan kuota elektrik"
)

replace_once(
'''val daftarAplikasi = listOf(
    "DANA", "GoPay", "ShopeePay", "OVO",
    "BCA Mobile", "BRImo", "BNI Mobile", "SeaBank",
    "BukuAgent", "BukuPay", "Bukalapak", "Propana"
)''',
'''val daftarEwallet = listOf(
    "DANA", "GoPay", "OVO", "ShopeePay", "LinkAja",
    "AstraPay", "iSaku", "Sakuku", "DOKU Wallet", "MotionPay"
)
val daftarBank = listOf(
    "BCA", "BRI", "BNI", "Mandiri", "BTN", "CIMB Niaga",
    "Danamon", "PermataBank", "BSI", "SeaBank", "Bank Jago", "Bank Neo",
    "BukuAgent"
)
val daftarSumberTarikTunai = listOf(
    "Bukalapak", "Propana", "DANA", "GoPay", "OVO", "ShopeePay",
    "LinkAja", "BCA", "BRI", "BNI", "Mandiri", "SeaBank", "Bank Jago",
    "BSI", "BukuAgent", "BukuPay"
)''',
    "daftar provider ewallet bank dan tarik tunai"
)

replace_once(
'''    var aplikasiDipilih by remember { mutableStateOf(daftarAplikasi.first()) }''',
'''    var aplikasiDipilih by remember { mutableStateOf(daftarEwallet.first()) }''',
    "default provider ewallet"
)

replace_once(
'''            ExposedDropdownMenuBox(
                expanded = expandedLayanan,
                onExpandedChange = { expandedLayanan = !expandedLayanan }
            ) {
                OutlinedTextField(
                    value = layananDipilih.label,
                    onValueChange = {},
                    readOnly = true,
                    label = { Text("Jenis Layanan") },
                    trailingIcon = { ExposedDropdownMenuDefaults.TrailingIcon(expanded = expandedLayanan) },
                    modifier = Modifier
                        .menuAnchor()
                        .fillMaxWidth()
                )
                ExposedDropdownMenu(
                    expanded = expandedLayanan,
                    onDismissRequest = { expandedLayanan = false }
                ) {
                    JenisLayanan.entries.forEach { layanan ->
                        DropdownMenuItem(
                            text = { Text(layanan.label) },
                            onClick = {
                                layananDipilih = layanan
                                if (layanan == JenisLayanan.PULSA || layanan == JenisLayanan.TOKEN) {
                                    aplikasiDipilih = "Bukalapak"
                                }
                                expandedLayanan = false
                            }
                        )
                    }
                }
            }''',
'''            Text(
                "Pilih Layanan Kasir",
                style = MaterialTheme.typography.titleMedium,
                fontWeight = FontWeight.Bold
            )
            JenisLayanan.entries.chunked(2).forEach { barisLayanan ->
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(10.dp)
                ) {
                    barisLayanan.forEach { layanan ->
                        val terpilih = layananDipilih == layanan
                        ElevatedCard(
                            onClick = {
                                layananDipilih = layanan
                                aplikasiDipilih = when (layanan) {
                                    JenisLayanan.TOP_UP_EWALLET -> daftarEwallet.first()
                                    JenisLayanan.TRANSFER_BANK -> daftarBank.first()
                                    JenisLayanan.TARIK_TUNAI -> daftarSumberTarikTunai.first()
                                    JenisLayanan.PULSA, JenisLayanan.TOKEN -> "Bukalapak"
                                    JenisLayanan.AKSESORI -> aplikasiDipilih
                                }
                            },
                            modifier = Modifier.weight(1f).height(88.dp),
                            shape = RoundedCornerShape(16.dp),
                            colors = CardDefaults.elevatedCardColors(
                                containerColor = if (terpilih)
                                    MaterialTheme.colorScheme.primaryContainer
                                else MaterialTheme.colorScheme.surface
                            )
                        ) {
                            Column(
                                modifier = Modifier.fillMaxSize().padding(10.dp),
                                verticalArrangement = Arrangement.Center,
                                horizontalAlignment = Alignment.CenterHorizontally
                            ) {
                                Text(
                                    when (layanan) {
                                        JenisLayanan.TOP_UP_EWALLET -> "💳"
                                        JenisLayanan.TRANSFER_BANK -> "🏦"
                                        JenisLayanan.TARIK_TUNAI -> "💵"
                                        JenisLayanan.PULSA -> "📱"
                                        JenisLayanan.TOKEN -> "⚡"
                                        JenisLayanan.AKSESORI -> "🎧"
                                    },
                                    style = MaterialTheme.typography.titleLarge
                                )
                                Text(
                                    layanan.label,
                                    style = MaterialTheme.typography.labelMedium,
                                    fontWeight = if (terpilih) FontWeight.Bold else FontWeight.Medium,
                                    color = if (terpilih) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.onSurface,
                                    textAlign = androidx.compose.ui.text.style.TextAlign.Center
                                )
                            }
                        }
                    }
                    if (barisLayanan.size == 1) Spacer(Modifier.weight(1f))
                }
            }''',
    "ganti dropdown layanan dengan tombol kartu di kasir"
)

replace_once(
'''                    OutlinedTextField(
                        value = aplikasiDipilih,
                        onValueChange = {},
                        readOnly = true,
                        label = { Text("Aplikasi / Provider") },''',
'''                    val pilihanAplikasi = when (layananDipilih) {
                        JenisLayanan.TOP_UP_EWALLET -> daftarEwallet
                        JenisLayanan.TRANSFER_BANK -> daftarBank
                        JenisLayanan.TARIK_TUNAI -> daftarSumberTarikTunai
                        JenisLayanan.PULSA, JenisLayanan.TOKEN -> listOf("Bukalapak", "Propana")
                        JenisLayanan.AKSESORI -> emptyList()
                    }
                    val labelPilihan = when (layananDipilih) {
                        JenisLayanan.TOP_UP_EWALLET -> "Pilih E-Wallet"
                        JenisLayanan.TRANSFER_BANK -> "Pilih Bank Tujuan"
                        JenisLayanan.TARIK_TUNAI -> "Pilih Sumber / Provider"
                        JenisLayanan.PULSA, JenisLayanan.TOKEN -> "Pilih Provider"
                        JenisLayanan.AKSESORI -> "Provider"
                    }
                    OutlinedTextField(
                        value = aplikasiDipilih,
                        onValueChange = {},
                        readOnly = true,
                        label = { Text(labelPilihan) },''',
    "dropdown provider sesuai layanan"
)

replace_once(
'''                        val pilihanAplikasi = if (layananDipilih == JenisLayanan.PULSA || layananDipilih == JenisLayanan.TOKEN) {
                        listOf("Bukalapak", "Propana")
                    } else daftarAplikasi
                    pilihanAplikasi.forEach { app ->''',
'''                        pilihanAplikasi.forEach { app ->''',
    "gunakan daftar dropdown terpilih"
)

# Rp100.000 harus masuk rentang admin Rp3.000 untuk semua layanan berbasis admin.
replace_once(
    'RentangAdminUi(1, 1_000, 300_000, 5_000),\n        RentangAdminUi(2, 300_001, 600_000, 6_000),',
    'RentangAdminUi(1, 1_000, 99_999, 2_000),\n        RentangAdminUi(2, 100_000, 600_000, 3_000),',
    "tarif transfer antar bank nominal 100 ribu"
)
replace_once(
    'RentangAdminUi(1, 1_000, 300_000, 3_000),\n        RentangAdminUi(2, 300_001, 650_000, 5_000),',
    'RentangAdminUi(1, 1_000, 99_999, 2_000),\n        RentangAdminUi(2, 100_000, 650_000, 3_000),',
    "tarif transfer sesama bank nominal 100 ribu"
)
replace_once(
    'RentangAdminUi(1, 1_000, 99_000, 2_000),\n        RentangAdminUi(2, 100_001, 350_000, 3_000),',
    'RentangAdminUi(1, 1_000, 99_999, 2_000),\n        RentangAdminUi(2, 100_000, 350_000, 3_000),',
    "tarif ewallet dan tarik tunai nominal 100 ribu"
)


# Service cards are already created by the replace_once patch above.

source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_KASIR_SERVICE_BUTTONS_SUCCESS")


# Perhitungan Tarik Tunai: saldo masuk dikurangi biaya admin = uang tunai yang diserahkan.
replace_once(
    '    val totalBayar = when (layananDipilih) {\n        JenisLayanan.AKSESORI -> (produkAksesori?.hargaJual ?: 0L) * qtyAksesori\n        JenisLayanan.PULSA, JenisLayanan.TOKEN -> hargaJual\n        else -> nominal + biayaAdmin\n    }',
    '    val uangTunaiKeluar = (nominal - biayaAdmin).coerceAtLeast(0L)\n    val totalBayar = when (layananDipilih) {\n        JenisLayanan.AKSESORI -> (produkAksesori?.hargaJual ?: 0L) * qtyAksesori\n        JenisLayanan.PULSA, JenisLayanan.TOKEN -> hargaJual\n        JenisLayanan.TARIK_TUNAI -> uangTunaiKeluar\n        else -> nominal + biayaAdmin\n    }',
    "tarik tunai saldo masuk dikurangi admin"
)

replace_once(
    'label = { Text("Nominal Transaksi (Rp)") },',
    'label = { Text(if (layananDipilih == JenisLayanan.TARIK_TUNAI) "Saldo Masuk ke Akun (Rp)" else "Nominal Transaksi (Rp)") },',
    "label saldo masuk tarik tunai"
)

replace_once(
    '                            Text("Biaya Admin")\n                            Text(formatRupiah(biayaAdmin), fontWeight = FontWeight.Medium)\n                        }\n                    } else {',
    '                            Text("Biaya Admin")\n                            Text(formatRupiah(biayaAdmin), fontWeight = FontWeight.Medium)\n                        }\n                        if (layananDipilih == JenisLayanan.TARIK_TUNAI) {\n                            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {\n                                Text("Uang Tunai Keluar", fontWeight = FontWeight.Bold)\n                                Text(formatRupiah(uangTunaiKeluar), fontWeight = FontWeight.Bold, color = MaterialTheme.colorScheme.primary)\n                            }\n                        }\n                    } else {',
    "tampilkan uang tunai keluar"
)

replace_once(
'''            TopAppBar(
                title = {
                    Row(
                        modifier = Modifier.fillMaxWidth().padding(vertical = 6.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        Surface(
                            shape = RoundedCornerShape(18.dp),
                            color = Color(0xFF1769E0),
                            modifier = Modifier.size(54.dp)
                        ) {
                            Box(contentAlignment = Alignment.Center) {
                                Text("✨", style = MaterialTheme.typography.headlineSmall)
                            }
                        }
                        Column(
                            modifier = Modifier.weight(1f),
                            verticalArrangement = Arrangement.spacedBy(3.dp)
                        ) {
                            Text(
                                "SELAMAT DATANG",
                                style = MaterialTheme.typography.labelSmall,
                                fontWeight = FontWeight.Bold,
                                color = MaterialTheme.colorScheme.primary
                            )
                            Text(
                                "UswahKasir",
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.ExtraBold,
                                color = MaterialTheme.colorScheme.onSurface
                            )
                            Text(
                                "Pelayanan ramah, transaksi lancar, rezeki bertambah ✨",
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFFDCEAFF)
                )
            )''',
'''            TopAppBar(
                title = {
                    Surface(
                        modifier = Modifier.fillMaxWidth().padding(vertical = 5.dp),
                        shape = RoundedCornerShape(18.dp),
                        color = Color(0xFF102B59)
                    ) {
                        Column(
                            modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 13.dp),
                            verticalArrangement = Arrangement.spacedBy(5.dp)
                        ) {
                            Text(
                                "UswahKasir",
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.ExtraBold,
                                color = Color.White
                            )
                            Text(
                                "إِنَّ مَعَ الْعُسْرِ يُسْرًا",
                                style = MaterialTheme.typography.titleMedium,
                                fontWeight = FontWeight.Bold,
                                color = Color(0xFFFFD66B)
                            )
                            Text(
                                "“Maka sesungguhnya bersama kesulitan ada kemudahan.”  •  QS. Al-Insyirah: 6",
                                style = MaterialTheme.typography.bodySmall,
                                color = Color(0xFFE5EEFF)
                            )
                        }
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFFF5F8FF)
                )
            )''',
    "header islami dengan ayat motivasi kerja"
)

source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_TARIK_TUNAI_QURAN_HEADER_SUCCESS")


# Dashboard header: make Al-Insyirah verse 6 the main elegant calligraphy feature.
replace_once(
'''                            Text(
                                "UswahKasir",
                                style = MaterialTheme.typography.titleLarge,
                                fontWeight = FontWeight.ExtraBold,
                                color = Color.White
                            )
                            Text(
                                "إِنَّ مَعَ الْعُسْرِ يُسْرًا",
                                style = MaterialTheme.typography.titleMedium,
                                fontWeight = FontWeight.Bold,
                                color = Color(0xFFFFD66B)
                            )
                            Text(
                                "“Maka sesungguhnya bersama kesulitan ada kemudahan.”  •  QS. Al-Insyirah: 6",
                                style = MaterialTheme.typography.bodySmall,
                                color = Color(0xFFE5EEFF)
                            )''',
'''                            Text(
                                "✦  QS. AL-INSYIRAH : 6  ✦",
                                modifier = Modifier.fillMaxWidth(),
                                style = MaterialTheme.typography.labelSmall,
                                fontWeight = FontWeight.SemiBold,
                                color = Color(0xFFFFDFA0),
                                textAlign = androidx.compose.ui.text.style.TextAlign.Center
                            )
                            Text(
                                "إِنَّ مَعَ الْعُسْرِ يُسْرًا",
                                modifier = Modifier.fillMaxWidth().padding(vertical = 5.dp),
                                style = MaterialTheme.typography.headlineMedium,
                                fontFamily = androidx.compose.ui.text.font.FontFamily.Serif,
                                fontWeight = FontWeight.Bold,
                                color = Color(0xFFFFD66B),
                                textAlign = androidx.compose.ui.text.style.TextAlign.Center,
                                lineHeight = MaterialTheme.typography.headlineMedium.lineHeight
                            )
                            Box(
                                modifier = Modifier.fillMaxWidth(),
                                contentAlignment = Alignment.Center
                            ) {
                                Surface(
                                    modifier = Modifier.size(width = 76.dp, height = 1.dp),
                                    color = Color(0xFFB99552)
                                ) {}
                            }
                            Text(
                                "Sesungguhnya bersama kesulitan ada kemudahan.",
                                modifier = Modifier.fillMaxWidth(),
                                style = MaterialTheme.typography.bodySmall,
                                color = Color(0xFFE5EEFF),
                                textAlign = androidx.compose.ui.text.style.TextAlign.Center
                            )
                            Text(
                                "UswahKasir",
                                modifier = Modifier.fillMaxWidth(),
                                style = MaterialTheme.typography.titleMedium,
                                fontWeight = FontWeight.ExtraBold,
                                color = Color.White,
                                textAlign = androidx.compose.ui.text.style.TextAlign.Center
                            )''',
    "kaligrafi utama Al-Insyirah ayat 6 di dashboard"
)


# Dashboard beranda sesuai mockup yang disepakati.
replace_once(
'''                TabUtama.KASIR -> KasirScreen(
                    daftarTarif = daftarTarif,
                    daftarAksesori = daftarAksesori,
                    onSimpanTransaksi =''',
'''                TabUtama.KASIR -> KasirScreen(
                    daftarTarif = daftarTarif,
                    daftarAksesori = daftarAksesori,
                    riwayat = riwayatTransaksi,
                    onNavigateTab = { tabAktif = it },
                    onSimpanTransaksi =''',
    "hubungkan dashboard ke data transaksi"
)

replace_once(
'''fun KasirScreen(
    daftarTarif: Map<KategoriTarif, List<RentangAdminUi>>,
    daftarAksesori: List<ProdukAksesoriUi>,
    onSimpanTransaksi: (TransaksiKasir, Int?, Int) -> Unit
) {''',
'''fun KasirScreen(
    daftarTarif: Map<KategoriTarif, List<RentangAdminUi>>,
    daftarAksesori: List<ProdukAksesoriUi>,
    riwayat: List<TransaksiKasir>,
    onNavigateTab: (TabUtama) -> Unit,
    onSimpanTransaksi: (TransaksiKasir, Int?, Int) -> Unit
) {
    var tampilkanBeranda by remember { mutableStateOf(true) }''',
    "state dan data dashboard"
)

replace_once(
'''    val totalBayar = when (layananDipilih) {
        JenisLayanan.AKSESORI -> (produkAksesori?.hargaJual ?: 0L) * qtyAksesori
        JenisLayanan.PULSA, JenisLayanan.TOKEN -> hargaJual
        JenisLayanan.TARIK_TUNAI -> uangTunaiKeluar
        else -> nominal + biayaAdmin
    }

    Scaffold(''',
'''    if (tampilkanBeranda) {
        DashboardUswah(
            riwayat = riwayat,
            onPilihLayanan = { layanan ->
                layananDipilih = layanan
                aplikasiDipilih = when (layanan) {
                    JenisLayanan.TOP_UP_EWALLET -> daftarEwallet.first()
                    JenisLayanan.TRANSFER_BANK -> daftarBank.first()
                    JenisLayanan.TARIK_TUNAI -> daftarSumberTarikTunai.first()
                    JenisLayanan.PULSA, JenisLayanan.TOKEN -> "Bukalapak"
                    JenisLayanan.AKSESORI -> aplikasiDipilih
                }
                tampilkanBeranda = false
            },
            onRiwayat = { onNavigateTab(TabUtama.RIWAYAT) },
            onLaporan = { onNavigateTab(TabUtama.TARIF) }
        )
        return
    }

    Scaffold(''',
    "tampilkan dashboard sebelum scaffold kasir"
)
replace_once(
'''@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun KasirScreen(''',
'''@Composable
fun DashboardUswah(
    riwayat: List<TransaksiKasir>,
    onPilihLayanan: (JenisLayanan) -> Unit,
    onRiwayat: () -> Unit,
    onLaporan: () -> Unit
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
    Column(
        modifier = Modifier.fillMaxSize().background(Color(0xFFF3F7FF))
            .verticalScroll(rememberScrollState()).padding(horizontal = 16.dp, vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(15.dp)
    ) {
        Surface(
            modifier = Modifier.fillMaxWidth(), shape = RoundedCornerShape(25.dp),
            color = Color(0xFF102B59), shadowElevation = 5.dp
        ) {
            Column(
                modifier = Modifier.fillMaxWidth().padding(horizontal = 18.dp, vertical = 18.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(7.dp)
            ) {
                Text("☾     ✦     🕌     ✦     ☾", color = Color(0xFFFFDFA0), style = MaterialTheme.typography.titleMedium)
                Text("✦  QS. AL-INSYIRAH : 6  ✦", color = Color(0xFFFFDFA0),
                    style = MaterialTheme.typography.labelMedium, fontWeight = FontWeight.SemiBold)
                Text("إِنَّ مَعَ الْعُسْرِ يُسْرًا", color = Color(0xFFFFD66B),
                    style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Bold,
                    fontFamily = androidx.compose.ui.text.font.FontFamily.Serif,
                    textAlign = androidx.compose.ui.text.style.TextAlign.Center)
                Surface(modifier = Modifier.size(width = 72.dp, height = 1.dp), color = Color(0xFFB99552)) {}
                Text("Sesungguhnya bersama kesulitan ada kemudahan.",
                    color = Color(0xFFE5EEFF), style = MaterialTheme.typography.bodySmall,
                    textAlign = androidx.compose.ui.text.style.TextAlign.Center)
                Text("UswahKasir", color = Color.White, style = MaterialTheme.typography.titleLarge,
                    fontWeight = FontWeight.ExtraBold)
                Text("Pelayanan ramah • Transaksi lancar • Rezeki bertambah",
                    color = Color(0xFFD6E4FF), style = MaterialTheme.typography.labelSmall,
                    textAlign = androidx.compose.ui.text.style.TextAlign.Center)
            }
        }
        Row(modifier = Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
            Column(modifier = Modifier.weight(1f)) {
                Text("Selamat bekerja 👋", style = MaterialTheme.typography.titleLarge,
                    fontWeight = FontWeight.ExtraBold, color = Color(0xFF17345F))
                Text("Semoga hari ini lancar dan berkah", style = MaterialTheme.typography.bodySmall,
                    color = Color(0xFF64748B))
            }
            Surface(shape = RoundedCornerShape(50), color = Color(0xFFE2EDFF)) {
                Text(hariIni, modifier = Modifier.padding(horizontal = 12.dp, vertical = 8.dp),
                    color = Color(0xFF2457A6), style = MaterialTheme.typography.labelMedium,
                    fontWeight = FontWeight.Bold)
            }
        }
        Row(horizontalArrangement = Arrangement.spacedBy(11.dp), modifier = Modifier.fillMaxWidth()) {
            ElevatedCard(modifier = Modifier.weight(1f), shape = RoundedCornerShape(19.dp),
                colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFE5F0FF))) {
                Column(Modifier.padding(15.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                    Text("🧾  Transaksi Hari Ini", color = Color(0xFF315B91), style = MaterialTheme.typography.labelMedium)
                    Text(transaksiHariIni.size.toString(), color = Color(0xFF1557B8),
                        style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.ExtraBold)
                    Text("transaksi tersimpan", color = Color(0xFF64748B), style = MaterialTheme.typography.labelSmall)
                }
            }
            ElevatedCard(modifier = Modifier.weight(1f), shape = RoundedCornerShape(19.dp),
                colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFE0F7EF))) {
                Column(Modifier.padding(15.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                    Text("💰  Profit Hari Ini", color = Color(0xFF26745F), style = MaterialTheme.typography.labelMedium)
                    Text(formatRupiah(profitHariIni), color = Color(0xFF07836D),
                        style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.ExtraBold)
                    Text("akumulasi admin & laba", color = Color(0xFF548477), style = MaterialTheme.typography.labelSmall)
                }
            }
        }
        Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth()) {
            Text("Menu Layanan", style = MaterialTheme.typography.titleMedium,
                fontWeight = FontWeight.ExtraBold, color = Color(0xFF17345F), modifier = Modifier.weight(1f))
            Text("Pilih untuk mulai", style = MaterialTheme.typography.labelSmall, color = Color(0xFF718096))
        }
        menu.chunked(3).forEach { baris ->
            Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                baris.forEach { item ->
                    val warna = when (menu.indexOf(item)) {
                        0 -> Color(0xFFE5EEFF)
                        1 -> Color(0xFFDDF7F1)
                        2 -> Color(0xFFFFF1D6)
                        3 -> Color(0xFFFFE8E8)
                        4 -> Color(0xFFEDE7FF)
                        else -> Color(0xFFE2F3FA)
                    }
                    ElevatedCard(
                        onClick = { onPilihLayanan(item.third) },
                        modifier = Modifier.weight(1f).height(105.dp),
                        shape = RoundedCornerShape(18.dp),
                        colors = CardDefaults.elevatedCardColors(containerColor = warna)
                    ) {
                        Column(Modifier.fillMaxSize().padding(8.dp),
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.Center) {
                            Text(item.second, style = MaterialTheme.typography.headlineSmall)
                            Text(item.first, color = Color(0xFF243B5A),
                                style = MaterialTheme.typography.labelMedium, fontWeight = FontWeight.Bold,
                                textAlign = androidx.compose.ui.text.style.TextAlign.Center)
                        }
                    }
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

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun KasirScreen(''',
    "dashboard beranda UswahKasir"
)

replace_once(
    'import androidx.compose.foundation.horizontalScroll',
    'import androidx.compose.foundation.horizontalScroll\nimport androidx.compose.foundation.background',
    "import modifier background dashboard"
)

replace_once(
    '    val uangTunaiKeluar = (nominal - biayaAdmin).coerceAtLeast(0L)\n    if (tampilkanBeranda) {',
    '    val uangTunaiKeluar = (nominal - biayaAdmin).coerceAtLeast(0L)\n    val totalBayar = when (layananDipilih) {\n        JenisLayanan.AKSESORI -> (produkAksesori?.hargaJual ?: 0L) * qtyAksesori\n        JenisLayanan.PULSA, JenisLayanan.TOKEN -> hargaJual\n        JenisLayanan.TARIK_TUNAI -> uangTunaiKeluar\n        else -> nominal + biayaAdmin\n    }\n    if (tampilkanBeranda) {',
    "pulihkan perhitungan total bayar sebelum dashboard"
)


# UX correction: the first tab is the home dashboard, not a generic cashier form.
replace_once(
    'KASIR("Kasir", Icons.Outlined.PointOfSale),',
    'KASIR("Beranda", Icons.Outlined.Home),',
    "ubah tab Kasir menjadi Beranda"
)

# Once a dashboard service is opened, show only that service's own form.
def replace_between_once(start, end, replacement, label):
    global code
    a = code.find(start)
    b = code.find(end, a + len(start)) if a >= 0 else -1
    if a < 0 or b < 0 or code.find(start, a + 1) >= 0:
        raise SystemExit(f"Patch {label} gagal: batas bagian tidak ditemukan secara unik.")
    code = code[:a] + replacement + code[b:]

replace_between_once(
    '            Text(\n                "Pilih Layanan Kasir",',
    '            if (layananDipilih != JenisLayanan.AKSESORI) {',
    '''            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                Text(
                    when (layananDipilih) {
                        JenisLayanan.TOP_UP_EWALLET -> "💳"
                        JenisLayanan.TRANSFER_BANK -> "🏦"
                        JenisLayanan.TARIK_TUNAI -> "💵"
                        JenisLayanan.PULSA -> "📱"
                        JenisLayanan.TOKEN -> "⚡"
                        JenisLayanan.AKSESORI -> "🎧"
                    },
                    style = MaterialTheme.typography.headlineMedium
                )
                Column {
                    Text(
                        layananDipilih.label,
                        style = MaterialTheme.typography.titleLarge,
                        fontWeight = FontWeight.ExtraBold,
                        color = MaterialTheme.colorScheme.onSurface
                    )
                    Text(
                        "Lengkapi detail transaksi di bawah ini",
                        style = MaterialTheme.typography.bodySmall,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }

''',
    "hapus pilihan layanan berulang setelah masuk layanan"
)

replace_once(
    '''            TopAppBar(
                title = {
                    Surface(
                        modifier = Modifier.fillMaxWidth().padding(vertical = 5.dp),''',
    '''            TopAppBar(
                navigationIcon = {
                    TextButton(onClick = { tampilkanBeranda = true }) {
                        Text("‹ Beranda", fontWeight = FontWeight.Bold)
                    }
                },
                title = {
                    Surface(
                        modifier = Modifier.fillMaxWidth().padding(vertical = 5.dp),''',
    "tombol kembali ke Beranda dari formulir transaksi"
)


# Daily report: omzet, profit/admin and transaction list for a selected date.
replace_once(
    '    TARIF("Tarif Adm", Icons.Outlined.Tune)',
    '    TARIF("Laporan", Icons.Outlined.Assessment)',
    "ubah tab Tarif Adm menjadi Laporan"
)
replace_once(
    '                TabUtama.TARIF -> TarifAdminScreen(\n                    daftarPerKategori = daftarTarif\n                )',
    '                TabUtama.TARIF -> LaporanHarianScreen(\n                    riwayat = riwayatTransaksi,\n                    daftarPerKategori = daftarTarif\n                )',
    "hubungkan tab laporan harian"
)
replace_once(
'''@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun TarifAdminScreen(''',
'''@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun LaporanHarianScreen(
    riwayat: List<TransaksiKasir>,
    daftarPerKategori: MutableMap<KategoriTarif, List<RentangAdminUi>>
) {
    var tanggalDipilih by remember {
        mutableStateOf(SimpleDateFormat("dd/MM/yyyy", Locale("in", "ID")).format(Date()))
    }
    var bukaPengaturanTarif by remember { mutableStateOf(false) }
    if (bukaPengaturanTarif) {
        TarifAdminScreen(daftarPerKategori = daftarPerKategori)
        return
    }
    val transaksiTanggal = riwayat.filter { it.waktu.startsWith(tanggalDipilih.trim()) }
    val omzetTanggal = transaksiTanggal.sumOf { it.totalBayar }
    val profitTanggal = transaksiTanggal.sumOf { it.biayaAdminAtauLaba }
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Column {
                    Text("Laporan Harian", fontWeight = FontWeight.Bold)
                    Text("Ringkasan omzet, profit & transaksi", style = MaterialTheme.typography.bodySmall)
                } },
                actions = { TextButton(onClick = { bukaPengaturanTarif = true }) {
                    Icon(Icons.Outlined.Tune, contentDescription = null); Text(" Tarif")
                } }
            )
        }
    ) { innerPadding ->
        Column(
            modifier = Modifier.fillMaxSize().padding(innerPadding)
                .verticalScroll(rememberScrollState()).padding(horizontal = 16.dp, vertical = 12.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            OutlinedTextField(
                value = tanggalDipilih,
                onValueChange = { tanggalDipilih = it.filter { ch -> ch.isDigit() || ch == '/' }.take(10) },
                label = { Text("Tanggal laporan (dd/MM/yyyy)") },
                placeholder = { Text("15/12/2026") },
                singleLine = true,
                modifier = Modifier.fillMaxWidth()
            )
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp), modifier = Modifier.fillMaxWidth()) {
                ElevatedCard(modifier = Modifier.weight(1f),
                    colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFE5F0FF)),
                    shape = RoundedCornerShape(18.dp)) {
                    Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                        Text("Omzet", color = Color(0xFF315B91), style = MaterialTheme.typography.labelMedium)
                        Text(formatRupiah(omzetTanggal), color = Color(0xFF1557B8),
                            style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.ExtraBold)
                    }
                }
                ElevatedCard(modifier = Modifier.weight(1f),
                    colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFE0F7EF)),
                    shape = RoundedCornerShape(18.dp)) {
                    Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                        Text("Profit", color = Color(0xFF26745F), style = MaterialTheme.typography.labelMedium)
                        Text(formatRupiah(profitTanggal), color = Color(0xFF07836D),
                            style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.ExtraBold)
                    }
                }
            }
            Surface(shape = RoundedCornerShape(14.dp), color = Color(0xFFF0F4FA)) {
                Row(Modifier.fillMaxWidth().padding(14.dp), horizontalArrangement = Arrangement.SpaceBetween) {
                    Text("Jumlah transaksi", color = Color(0xFF52647D))
                    Text("${transaksiTanggal.size} transaksi", fontWeight = FontWeight.Bold, color = Color(0xFF17345F))
                }
            }
            Text("Catatan Transaksi", style = MaterialTheme.typography.titleMedium,
                fontWeight = FontWeight.ExtraBold, color = Color(0xFF17345F))
            if (transaksiTanggal.isEmpty()) {
                ElevatedCard(shape = RoundedCornerShape(16.dp), modifier = Modifier.fillMaxWidth()) {
                    Box(Modifier.fillMaxWidth().padding(24.dp), contentAlignment = Alignment.Center) {
                        Text("Belum ada transaksi pada tanggal ini.", color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            } else {
                transaksiTanggal.forEach { trx ->
                    ElevatedCard(shape = RoundedCornerShape(15.dp), modifier = Modifier.fillMaxWidth()) {
                        Column(Modifier.fillMaxWidth().padding(13.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Text(trx.layanan, modifier = Modifier.weight(1f), fontWeight = FontWeight.Bold,
                                    color = Color(0xFF17345F))
                                Text(trx.waktu.substringAfter(" ").ifBlank { trx.waktu },
                                    style = MaterialTheme.typography.labelSmall, color = Color(0xFF718096))
                            }
                            Text(trx.detail, style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant)
                            HorizontalDivider(color = Color(0xFFE8EEF7))
                            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                                Text("Omzet", style = MaterialTheme.typography.labelMedium, color = Color(0xFF64748B))
                                Text(formatRupiah(trx.totalBayar), fontWeight = FontWeight.SemiBold)
                            }
                            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                                Text("Profit / Admin", style = MaterialTheme.typography.labelMedium, color = Color(0xFF64748B))
                                Text("+${formatRupiah(trx.biayaAdminAtauLaba)}", fontWeight = FontWeight.Bold,
                                    color = Color(0xFF07836D))
                            }
                        }
                    }
                }
            }
            OutlinedButton(onClick = { bukaPengaturanTarif = true }, modifier = Modifier.fillMaxWidth()) {
                Icon(Icons.Outlined.Tune, contentDescription = null); Text("  Pengaturan Tarif Admin")
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun TarifAdminScreen(''',
    "tambahkan laporan harian omzet profit dan rincian transaksi"
)

source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_DASHBOARD_MOCKUP_SUCCESS")


# Android system Back from an opened service form returns to the home dashboard.
replace_once(
    'import androidx.compose.foundation.horizontalScroll',
    'import androidx.compose.foundation.horizontalScroll\nimport androidx.activity.compose.BackHandler\nimport androidx.compose.foundation.background',
    "import Android BackHandler and background"
)
replace_once(
    '    var tampilkanBeranda by remember { mutableStateOf(true) }',
    '    var tampilkanBeranda by remember { mutableStateOf(true) }\n    BackHandler(enabled = !tampilkanBeranda) { tampilkanBeranda = true }',
    "tombol Back HP kembali ke Beranda"
)

# After each valid transaction is saved, return to the service dashboard.
replace_once(
    '                            pesanSnackbar = "Transaksi aksesori tersimpan & stok diperbarui."',
    '                            pesanSnackbar = "Transaksi aksesori tersimpan & stok diperbarui."\n                            tampilkanBeranda = true',
    "kembali ke Beranda setelah penjualan aksesori"
)
old_success_message = '                            pesanSnackbar = "Transaksi berhasil dicatat!"'
new_success_message = old_success_message + '\n                            tampilkanBeranda = true'
if code.count(old_success_message) != 2:
    raise SystemExit("Patch kembali ke Beranda gagal: jumlah blok transaksi berhasil bukan 2.")
code = code.replace(old_success_message, new_success_message)


# Save historical transaction price snapshots; old records remain readable.
replace_once(
'''    val totalBayar: Long
)''',
'''    val totalBayar: Long,
    val hargaModal: Long = nominalPokok,
    val hargaJual: Long = totalBayar
)''',
"snapshot harga modal jual"
)
replace_once(
'''            put("biaya", item.biayaAdminAtauLaba); put("total", item.totalBayar)''',
'''            put("biaya", item.biayaAdminAtauLaba); put("total", item.totalBayar)
            put("hargaModal", item.hargaModal); put("hargaJual", item.hargaJual)''',
"simpan snapshot harga"
)
replace_once(
'''            o.getString("detail"), o.getLong("nominalPokok"), o.getLong("biaya"), o.getLong("total"))''',
'''            o.getString("detail"), o.getLong("nominalPokok"), o.getLong("biaya"), o.getLong("total"),
            o.optLong("hargaModal", o.getLong("nominalPokok")),
            o.optLong("hargaJual", o.getLong("total")))''',
"muat snapshot harga"
)
replace_once(
'''                                    biayaAdminAtauLaba = laba,
                                    totalBayar = totalBayar''',
'''                                    biayaAdminAtauLaba = laba,
                                    totalBayar = totalBayar,
                                    hargaModal = item.hargaModal * qtyAksesori,
                                    hargaJual = item.hargaJual * qtyAksesori''',
"snapshot harga aksesori"
)
replace_once(
'''                                    biayaAdminAtauLaba = labaPulsaToken,
                                    totalBayar = hargaJual''',
'''                                    biayaAdminAtauLaba = labaPulsaToken,
                                    totalBayar = hargaJual,
                                    hargaModal = hargaModal,
                                    hargaJual = hargaJual''',
"snapshot pulsa token"
)
replace_once(
'''                                    biayaAdminAtauLaba = biayaAdmin,
                                    totalBayar = totalBayar''',
'''                                    biayaAdminAtauLaba = biayaAdmin,
                                    totalBayar = totalBayar,
                                    hargaModal = nominal,
                                    hargaJual = totalBayar''',
"snapshot layanan lainnya"
)

# Shared transaction detail dialog.
replace_once(
'''@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun RiwayatScreen(riwayat: List<TransaksiKasir>) {''',
'''@Composable
fun DetailTransaksiDialog(transaksi: TransaksiKasir, onTutup: () -> Unit) {
    AlertDialog(
        onDismissRequest = onTutup,
        title = { Text("Detail Transaksi", fontWeight = FontWeight.Bold) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text(transaksi.layanan, fontWeight = FontWeight.Bold,
                    color = MaterialTheme.colorScheme.primary)
                Text(transaksi.detail)
                HorizontalDivider()
                val rincian = listOf(
                    "Tanggal & Jam" to transaksi.waktu,
                    "Harga Modal" to formatRupiah(transaksi.hargaModal),
                    "Harga Jual / Omzet" to formatRupiah(transaksi.hargaJual),
                    "Profit / Admin" to formatRupiah(transaksi.biayaAdminAtauLaba),
                    "Total Dibayar" to formatRupiah(transaksi.totalBayar)
                )
                rincian.forEach { pasangan ->
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                        Text(pasangan.first, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        Text(pasangan.second, fontWeight = FontWeight.SemiBold)
                    }
                }
            }
        },
        confirmButton = { TextButton(onClick = onTutup) { Text("Tutup") } }
    )
}

@Composable
fun RiwayatScreen(riwayat: List<TransaksiKasir>) {''',
"dialog detail transaksi"
)

# Make each history row clickable and show the shared detail dialog.
replace_once(
'''fun RiwayatScreen(riwayat: List<TransaksiKasir>) {
    val totalOmzet''',
'''fun RiwayatScreen(riwayat: List<TransaksiKasir>) {
    var transaksiDipilih by remember { mutableStateOf<TransaksiKasir?>(null) }
    val totalOmzet''',
"state detail riwayat"
)
replace_once(
'''                        ElevatedCard(shape = RoundedCornerShape(12.dp), modifier = Modifier.fillMaxWidth()) {
                            Row(''',
'''                        ElevatedCard(onClick = { transaksiDipilih = trx }, shape = RoundedCornerShape(12.dp), modifier = Modifier.fillMaxWidth()) {
                            Row(''',
"klik transaksi riwayat"
)
replace_once(
'''                                    Text(formatRupiah(trx.totalBayar), fontWeight = FontWeight.Bold)''',
'''                                    Text(formatRupiah(trx.hargaJual), fontWeight = FontWeight.Bold)
                                    Text("Lihat detail ›", style = MaterialTheme.typography.labelSmall,
                                        color = MaterialTheme.colorScheme.primary)''',
"petunjuk detail riwayat"
)
replace_once(
'''        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun StokAksesoriScreen(''',
'''        }
    }
    transaksiDipilih?.let { DetailTransaksiDialog(it) { transaksiDipilih = null } }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun StokAksesoriScreen(''',
"tampilkan dialog detail riwayat"
)

# Daily report: date list -> selected date -> transaction -> detail.
def replace_function_once(start, end, replacement, label):
    global code
    a = code.find(start)
    b = code.find(end, a + len(start)) if a >= 0 else -1
    if a < 0 or b < 0 or code.find(start, a + 1) >= 0:
        raise SystemExit(f"Patch {label} gagal: batas fungsi tidak unik.")
    code = code[:a] + replacement + code[b:]

replace_function_once(
'''@Composable
fun LaporanHarianScreen(''',
'''@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun TarifAdminScreen(''',
'''@Composable
fun LaporanHarianScreen(
    riwayat: List<TransaksiKasir>,
    daftarPerKategori: MutableMap<KategoriTarif, List<RentangAdminUi>>
) {
    var bukaPengaturanTarif by remember { mutableStateOf(false) }
    var tanggalDipilih by remember { mutableStateOf<String?>(null) }
    var transaksiDipilih by remember { mutableStateOf<TransaksiKasir?>(null) }
    if (bukaPengaturanTarif) {
        TarifAdminScreen(daftarPerKategori = daftarPerKategori)
        return
    }
    val rekap = riwayat.groupBy { it.waktu.substringBefore(" ") }
        .toList().sortedByDescending { pasangan ->
            runCatching { SimpleDateFormat("dd/MM/yyyy", Locale("in", "ID")).parse(pasangan.first)?.time ?: 0L }
                .getOrDefault(0L)
        }
    val itemsTanggal = rekap.firstOrNull { it.first == tanggalDipilih }?.second.orEmpty()
    Scaffold(topBar = {
        TopAppBar(
            title = { Text(if (tanggalDipilih == null) "Laporan Harian" else "Laporan " + tanggalDipilih,
                fontWeight = FontWeight.Bold) },
            navigationIcon = {
                if (tanggalDipilih != null) TextButton(onClick = {
                    tanggalDipilih = null; transaksiDipilih = null
                }) { Text("‹ Semua") }
            },
            actions = { TextButton(onClick = { bukaPengaturanTarif = true }) {
                Icon(Icons.Outlined.Tune, contentDescription = null); Text(" Tarif")
            } }
        )
    }) { innerPadding ->
        Column(Modifier.fillMaxSize().padding(innerPadding).padding(16.dp)) {
            if (tanggalDipilih == null) {
                if (rekap.isEmpty()) {
                    Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                        Text("Belum ada laporan transaksi.")
                    }
                } else {
                    LazyColumn(verticalArrangement = Arrangement.spacedBy(9.dp)) {
                        items(rekap, key = { it.first }) { pasangan ->
                            val omzet = pasangan.second.sumOf { it.totalBayar }
                            val profit = pasangan.second.sumOf { it.biayaAdminAtauLaba }
                            ElevatedCard(onClick = { tanggalDipilih = pasangan.first },
                                modifier = Modifier.fillMaxWidth(), shape = RoundedCornerShape(15.dp)) {
                                Column(Modifier.fillMaxWidth().padding(14.dp),
                                    verticalArrangement = Arrangement.spacedBy(6.dp)) {
                                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                                        Text(pasangan.first, fontWeight = FontWeight.ExtraBold,
                                            color = MaterialTheme.colorScheme.primary)
                                        Text(pasangan.second.size.toString() + " transaksi")
                                    }
                                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                                        Text("Omzet: " + formatRupiah(omzet), fontWeight = FontWeight.Bold)
                                        Text("Profit: " + formatRupiah(profit), fontWeight = FontWeight.Bold,
                                            color = Color(0xFF07836D))
                                    }
                                    Text("Ketuk untuk melihat rincian tanggal ini ›",
                                        style = MaterialTheme.typography.labelSmall,
                                        color = MaterialTheme.colorScheme.primary)
                                }
                            }
                        }
                    }
                }
            } else {
                val omzet = itemsTanggal.sumOf { it.totalBayar }
                val profit = itemsTanggal.sumOf { it.biayaAdminAtauLaba }
                Column(Modifier.fillMaxSize(), verticalArrangement = Arrangement.spacedBy(9.dp)) {
                    Text("Omzet  " + formatRupiah(omzet), fontWeight = FontWeight.Bold)
                    Text("Profit / Admin  " + formatRupiah(profit), fontWeight = FontWeight.Bold,
                        color = Color(0xFF07836D))
                    Text(itemsTanggal.size.toString() + " transaksi • Ketuk untuk detail")
                    LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        items(itemsTanggal, key = { it.id }) { trx ->
                            ElevatedCard(onClick = { transaksiDipilih = trx },
                                modifier = Modifier.fillMaxWidth(), shape = RoundedCornerShape(13.dp)) {
                                Row(Modifier.fillMaxWidth().padding(12.dp),
                                    horizontalArrangement = Arrangement.SpaceBetween,
                                    verticalAlignment = Alignment.CenterVertically) {
                                    Column(Modifier.weight(1f)) {
                                        Text(trx.layanan, fontWeight = FontWeight.Bold)
                                        Text(trx.detail, style = MaterialTheme.typography.bodySmall)
                                        Text(trx.waktu.substringAfter(" "),
                                            style = MaterialTheme.typography.labelSmall)
                                    }
                                    Column(horizontalAlignment = Alignment.End) {
                                        Text(formatRupiah(trx.hargaJual), fontWeight = FontWeight.Bold)
                                        Text("Detail ›", color = MaterialTheme.colorScheme.primary,
                                            style = MaterialTheme.typography.labelSmall)
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    transaksiDipilih?.let { DetailTransaksiDialog(it) { transaksiDipilih = null } }
}
''',
"laporan harian rekap berdasarkan tanggal"
)

# Full Android back-stack behavior across tabs and nested report screens.
replace_once(
    'import android.os.Bundle',
    'import android.os.Bundle\nimport android.app.Activity\nimport android.widget.Toast',
    "import activity and toast for double-back exit"
)
replace_once(
    '    val context = LocalContext.current\n    val stokAwal = listOf(',
    '''    val context = LocalContext.current
    var lastBackPress by remember { mutableLongStateOf(0L) }
    BackHandler(enabled = true) {
        if (tabAktif != TabUtama.KASIR) {
            tabAktif = TabUtama.KASIR
            lastBackPress = 0L
        } else {
            val now = System.currentTimeMillis()
            if (now - lastBackPress < 2000L) {
                (context as? Activity)?.finish()
            } else {
                lastBackPress = now
                Toast.makeText(context, "Ketuk sekali lagi untuk keluar aplikasi", Toast.LENGTH_SHORT).show()
            }
        }
    }
    val stokAwal = listOf(''',
    "back antar tab dan konfirmasi keluar dua kali"
)
replace_once(
    '''    var transaksiDipilih by remember { mutableStateOf<TransaksiKasir?>(null) }
    if (bukaPengaturanTarif) {''',
    '''    var transaksiDipilih by remember { mutableStateOf<TransaksiKasir?>(null) }
    BackHandler(enabled = bukaPengaturanTarif || transaksiDipilih != null || tanggalDipilih != null) {
        when {
            transaksiDipilih != null -> transaksiDipilih = null
            tanggalDipilih != null -> tanggalDipilih = null
            bukaPengaturanTarif -> bukaPengaturanTarif = false
        }
    }
    if (bukaPengaturanTarif) {''',
    "back bertingkat laporan tanggal dan detail transaksi"
)
# The shared history screen uses Material3 TopAppBar, which is experimental.
replace_once(
    '@Composable\nfun RiwayatScreen(riwayat: List<TransaksiKasir>) {',
    '@OptIn(ExperimentalMaterial3Api::class)\n@Composable\nfun RiwayatScreen(riwayat: List<TransaksiKasir>) {',
    "izin API eksperimental TopAppBar RiwayatScreen"
)

# Persist all patches, including the Android system BackHandler patch above.
source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_BACKHANDLER_PERSISTED")


# Tarik Tunai detail uses saldo masuk and cash keluar, never modal/jual labels.
replace_once(
'''                val rincian = listOf(
                    "Tanggal & Jam" to transaksi.waktu,
                    "Harga Modal" to formatRupiah(transaksi.hargaModal),
                    "Harga Jual / Omzet" to formatRupiah(transaksi.hargaJual),
                    "Profit / Admin" to formatRupiah(transaksi.biayaAdminAtauLaba),
                    "Total Dibayar" to formatRupiah(transaksi.totalBayar)
                )''',
'''                val rincian = if (transaksi.layanan.contains("Tarik Tunai", ignoreCase = true)) {
                    listOf(
                        "Tanggal & Jam" to transaksi.waktu,
                        "Saldo Masuk" to formatRupiah(transaksi.nominalPokok),
                        "Cash Keluar" to formatRupiah(transaksi.totalBayar),
                        "Profit / Admin" to formatRupiah(transaksi.biayaAdminAtauLaba)
                    )
                } else {
                    listOf(
                        "Tanggal & Jam" to transaksi.waktu,
                        "Harga Modal" to formatRupiah(transaksi.hargaModal),
                        "Harga Jual / Omzet" to formatRupiah(transaksi.hargaJual),
                        "Profit / Admin" to formatRupiah(transaksi.biayaAdminAtauLaba),
                        "Total Dibayar" to formatRupiah(transaksi.totalBayar)
                    )
                }''',
"detail tarik tunai saldo masuk dan cash keluar"
)
source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_TARIK_TUNAI_DETAIL_SUCCESS")


# Voucher / starter-pack navigation and layout preview.
replace_once(
'''fun DashboardUswah(
    riwayat: List<TransaksiKasir>,
    onPilihLayanan: (JenisLayanan) -> Unit,
    onRiwayat: () -> Unit,
    onLaporan: () -> Unit
)''',
'''fun DashboardUswah(
    riwayat: List<TransaksiKasir>,
    onPilihLayanan: (JenisLayanan) -> Unit,
    onRiwayat: () -> Unit,
    onLaporan: () -> Unit,
    onVoucher: () -> Unit,
    onPerdana: () -> Unit,
    onEditStok: () -> Unit
)''',
"dashboard callbacks voucher perdana"
)
replace_once(
'''            onRiwayat = { onNavigateTab(TabUtama.RIWAYAT) },
            onLaporan = { onNavigateTab(TabUtama.TARIF) }
        )''',
'''            onRiwayat = { onNavigateTab(TabUtama.RIWAYAT) },
            onLaporan = { onNavigateTab(TabUtama.TARIF) },
            onVoucher = { halamanKatalog = "Voucher" },
            onPerdana = { halamanKatalog = "Kartu Perdana" },
            onEditStok = { halamanKatalog = "Edit Stok Voucher & Perdana" }
        )''',
"hubungkan dashboard ke menu voucher perdana"
)
replace_once(
'''    var tampilkanBeranda by remember { mutableStateOf(true) }
    BackHandler(enabled = !tampilkanBeranda) { tampilkanBeranda = true }''',
'''    var tampilkanBeranda by remember { mutableStateOf(true) }
    var halamanKatalog by remember { mutableStateOf<String?>(null) }
    BackHandler(enabled = !tampilkanBeranda || halamanKatalog != null) {
        if (halamanKatalog != null) halamanKatalog = null else tampilkanBeranda = true
    }''',
"back katalog voucher perdana"
)
replace_once(
'''    if (tampilkanBeranda) {
        DashboardUswah(''',
'''    if (halamanKatalog != null) {
        when (halamanKatalog) {
            "Voucher" -> KatalogOperatorScreen("Voucher", onBack = { halamanKatalog = null })
            "Kartu Perdana" -> KatalogOperatorScreen("Kartu Perdana", onBack = { halamanKatalog = null })
            else -> EditVoucherPerdanaScreen(onBack = { halamanKatalog = null })
        }
        return
    }
    if (tampilkanBeranda) {
        DashboardUswah(''',
"tampilkan halaman voucher perdana"
)
replace_once(
'''        Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth()) {
            Text("Aktivitas Transaksi Terbaru",''',
'''        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(9.dp)) {
            ElevatedCard(onClick = onVoucher, modifier = Modifier.weight(1f).height(96.dp),
                shape = RoundedCornerShape(17.dp), colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFFFF0D9))) {
                Column(Modifier.fillMaxSize().padding(8.dp), horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center) {
                    Text("🎟️", style = MaterialTheme.typography.headlineSmall)
                    Text("Voucher", fontWeight = FontWeight.Bold, color = Color(0xFF6C4A12))
                }
            }
            ElevatedCard(onClick = onPerdana, modifier = Modifier.weight(1f).height(96.dp),
                shape = RoundedCornerShape(17.dp), colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFE2F4FF))) {
                Column(Modifier.fillMaxSize().padding(8.dp), horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center) {
                    Text("📦", style = MaterialTheme.typography.headlineSmall)
                    Text("Kartu Perdana", fontWeight = FontWeight.Bold, color = Color(0xFF174D70))
                }
            }
            ElevatedCard(onClick = onEditStok, modifier = Modifier.weight(1f).height(96.dp),
                shape = RoundedCornerShape(17.dp), colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFECE8FF))) {
                Column(Modifier.fillMaxSize().padding(8.dp), horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center) {
                    Text("⚙️", style = MaterialTheme.typography.headlineSmall)
                    Text("Edit Stok", fontWeight = FontWeight.Bold, color = Color(0xFF49377D))
                }
            }
        }
        Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth()) {
            Text("Aktivitas Transaksi Terbaru",''',
"tambah tombol voucher perdana edit stok"
)
replace_once(
'''@Composable
fun DashboardUswah(''',
'''@Composable
fun KatalogOperatorScreen(jenis: String, onBack: () -> Unit) {
    val operator = listOf(
        Triple("Telkomsel", "T", Color(0xFFE53935)),
        Triple("Indosat", "IM3", Color(0xFFFFB300)),
        Triple("XL", "XL", Color(0xFF1976D2)),
        Triple("AXIS", "AXIS", Color(0xFF673AB7)),
        Triple("Tri", "3", Color(0xFF512DA8)),
        Triple("Smartfren", "SF", Color(0xFFD32F2F))
    )
    val context = LocalContext.current
    val produkTersedia = remember(jenis) {
        val raw = context.getSharedPreferences("uswah_produk", android.content.Context.MODE_PRIVATE)
            .getString("produk", "[]") ?: "[]"
        runCatching {
            val arr = org.json.JSONArray(raw)
            (0 until arr.length()).map { arr.getJSONObject(it) }
                .filter { it.optString("jenis") == jenis && it.optInt("stok") > 0 }
        }.getOrDefault(emptyList())
    }
    val kuota = produkTersedia.map { it.optString("kuota").ifBlank { it.optString("nama") } }.distinct()
    var dipilih by remember { mutableStateOf<String?>(null) }
    var kuotaDipilih by remember { mutableStateOf<String?>(null) }
    Scaffold(topBar = {
        TopAppBar(title = { Text(jenis, fontWeight = FontWeight.Bold) },
            navigationIcon = { TextButton(onClick = onBack) { Text("‹ Kembali") } })
    }) { padding ->
        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp).verticalScroll(rememberScrollState()),
            verticalArrangement = Arrangement.spacedBy(13.dp)) {
            Text("PILIH OPERATOR", fontWeight = FontWeight.ExtraBold, color = Color(0xFF17345F))
            operator.chunked(3).forEach { baris ->
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(9.dp)) {
                    baris.forEach { op ->
                        ElevatedCard(onClick = { dipilih = op.first; kuotaDipilih = null },
                            modifier = Modifier.weight(1f).height(100.dp), shape = RoundedCornerShape(16.dp),
                            colors = CardDefaults.elevatedCardColors(containerColor =
                                if (dipilih == op.first) Color(0xFFDCEAFF) else Color.White)) {
                            Column(Modifier.fillMaxSize(), horizontalAlignment = Alignment.CenterHorizontally,
                                verticalArrangement = Arrangement.Center) {
                                Surface(shape = CircleShape, color = op.third, modifier = Modifier.size(42.dp)) {
                                    Box(contentAlignment = Alignment.Center) {
                                        Text(op.second, color = Color.White, fontWeight = FontWeight.ExtraBold)
                                    }
                                }
                                Text(op.first, fontWeight = FontWeight.Bold, style = MaterialTheme.typography.labelMedium)
                            }
                        }
                    }
                }
            }
            if (dipilih != null) {
                HorizontalDivider()
                Text(dipilih + " • Pilihan Kuota", fontWeight = FontWeight.ExtraBold,
                    style = MaterialTheme.typography.titleMedium, color = Color(0xFF17345F))
                Text("Paket yang tampil hanya produk dengan stok tersedia.",
                    style = MaterialTheme.typography.bodySmall, color = Color(0xFF64748B))
                val paketOperator = produkTersedia.filter { it.optString("operator") == dipilih }
                if (paketOperator.isEmpty()) {
                    Text("Belum ada stok " + jenis.lowercase() + " untuk " + dipilih + ".")
                }
                paketOperator.chunked(2).forEach { baris ->
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        baris.forEach { item ->
                            val q = item.optString("kuota").ifBlank { item.optString("nama") }
                            FilterChip(selected = kuotaDipilih == q, onClick = { kuotaDipilih = q },
                                label = { Text(q + " • " + item.optInt("stok")) }, modifier = Modifier.weight(1f))
                        }
                    }
                }
                if (kuotaDipilih != null) {
                    Surface(color = Color(0xFFE2F7EF), shape = RoundedCornerShape(14.dp),
                        modifier = Modifier.fillMaxWidth()) {
                        Text("Dipilih: " + dipilih + " • " + kuotaDipilih,
                            modifier = Modifier.padding(14.dp), color = Color(0xFF08745D), fontWeight = FontWeight.Bold)
                    }
                }
            }
        }
    }
}

@Composable
fun EditVoucherPerdanaScreen(onBack: () -> Unit) {
    var tab by remember { mutableStateOf("Voucher") }
    var showForm by remember { mutableStateOf(false) }
    var operator by remember { mutableStateOf("Telkomsel") }
    var nama by remember { mutableStateOf("") }
    var kuota by remember { mutableStateOf("") }
    var modal by remember { mutableStateOf("") }
    var jual by remember { mutableStateOf("") }
    var stok by remember { mutableStateOf("") }
    val context = LocalContext.current
    var daftarProduk by remember {
        mutableStateOf(runCatching {
            val raw = context.getSharedPreferences("uswah_produk", android.content.Context.MODE_PRIVATE)
                .getString("produk", "[]") ?: "[]"
            val arr = org.json.JSONArray(raw)
            (0 until arr.length()).map { arr.getJSONObject(it) }
        }.getOrDefault(emptyList()))
    }
    Scaffold(topBar = {
        TopAppBar(title = { Text("Edit Voucher & Perdana", fontWeight = FontWeight.Bold) },
            navigationIcon = { TextButton(onClick = onBack) { Text("‹ Kembali") } })
    }) { padding ->
        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp), verticalArrangement = Arrangement.spacedBy(13.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                FilterChip(selected = tab == "Voucher", onClick = { tab = "Voucher" }, label = { Text("Voucher") })
                FilterChip(selected = tab == "Kartu Perdana", onClick = { tab = "Kartu Perdana" }, label = { Text("Kartu Perdana") })
            }
            Text("Kelola nama produk, operator, harga modal, harga jual, dan stok.",
                style = MaterialTheme.typography.bodySmall, color = Color(0xFF64748B))
            Button(onClick = { showForm = true }, modifier = Modifier.fillMaxWidth()) { Text("+ Tambah " + tab) }
            val produkTab = daftarProduk.filter { it.optString("jenis") == tab }
            if (produkTab.isEmpty()) {
                Column(Modifier.fillMaxWidth().padding(24.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    Text("📦", style = MaterialTheme.typography.displaySmall)
                    Text("Belum ada " + tab.lowercase() + ".", fontWeight = FontWeight.Bold)
                    Text("Produk yang ditambahkan akan tampil di daftar stok.",
                        style = MaterialTheme.typography.bodySmall, color = Color(0xFF64748B))
                }
            } else {
                produkTab.forEach { p ->
                    ElevatedCard(Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                            Text(p.optString("nama"), fontWeight = FontWeight.Bold)
                            Text(p.optString("operator") + " • " + p.optString("kuota"))
                            Text("Modal Rp" + p.optString("modal") + " | Jual Rp" + p.optString("jual") + " | Stok " + p.optInt("stok"))
                        }
                    }
                }
            }
        }
    }
    if (showForm) {
        AlertDialog(onDismissRequest = { showForm = false }, title = { Text("Tambah " + tab) },
            text = {
                Column(Modifier.verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    var expanded by remember { mutableStateOf(false) }
                    ExposedDropdownMenuBox(expanded = expanded, onExpandedChange = { expanded = !expanded }) {
                        OutlinedTextField(value = operator, onValueChange = {}, readOnly = true,
                            label = { Text("Operator") },
                            trailingIcon = { ExposedDropdownMenuDefaults.TrailingIcon(expanded = expanded) },
                            modifier = Modifier.menuAnchor().fillMaxWidth())
                        ExposedDropdownMenu(expanded = expanded, onDismissRequest = { expanded = false }) {
                            listOf("Telkomsel", "Indosat", "XL", "AXIS", "Tri", "Smartfren").forEach { op ->
                                DropdownMenuItem(text = { Text(op) }, onClick = { operator = op; expanded = false })
                            }
                        }
                    }
                    OutlinedTextField(value = nama, onValueChange = { nama = it }, label = { Text("Nama Produk") })
                    OutlinedTextField(value = kuota, onValueChange = { kuota = it }, label = { Text("Nominal / Kuota") })
                    OutlinedTextField(value = modal, onValueChange = { modal = it.filter(Char::isDigit) }, label = { Text("Harga Modal (Rp)") })
                    OutlinedTextField(value = jual, onValueChange = { jual = it.filter(Char::isDigit) }, label = { Text("Harga Jual (Rp)") })
                    OutlinedTextField(value = stok, onValueChange = { stok = it.filter(Char::isDigit) }, label = { Text("Stok Awal") })
                }
            },
            confirmButton = { TextButton(onClick = {
                if (nama.isNotBlank() && jual.isNotBlank() && modal.isNotBlank() && stok.isNotBlank()) {
                    val item = org.json.JSONObject().apply {
                        put("jenis", tab); put("operator", operator); put("nama", nama)
                        put("kuota", kuota.ifBlank { nama }); put("modal", modal); put("jual", jual)
                        put("stok", stok.toIntOrNull() ?: 0)
                    }
                    daftarProduk = daftarProduk + item
                    val arr = org.json.JSONArray()
                    daftarProduk.forEach { arr.put(it) }
                    context.getSharedPreferences("uswah_produk", android.content.Context.MODE_PRIVATE)
                        .edit().putString("produk", arr.toString()).apply()
                    nama = ""; kuota = ""; modal = ""; jual = ""; stok = ""
                    showForm = false
                }
            }) { Text("Simpan") } },
            dismissButton = { TextButton(onClick = { showForm = false }) { Text("Batal") } }
        )
    }
}

@Composable
fun DashboardUswah(''',
"buat layar katalog operator dan form edit stok"
)


# Opt in to the Material 3 experimental APIs used by the new screens.
code = code.replace(
    "@Composable\nfun KatalogOperatorScreen(",
    "@OptIn(ExperimentalMaterial3Api::class)\n@Composable\nfun KatalogOperatorScreen("
)
code = code.replace(
    "@Composable\nfun EditVoucherPerdanaScreen(",
    "@OptIn(ExperimentalMaterial3Api::class)\n@Composable\nfun EditVoucherPerdanaScreen("
)


# Move Edit Stok out of the dashboard and into the bottom navigation.
replace_once(
    '    STOK("Aksesori", Icons.Outlined.Inventory2),\n    TARIF("Laporan", Icons.Outlined.Assessment)',
    '    STOK("Aksesori", Icons.Outlined.Inventory2),\n    EDIT_STOK("Voucher & Perdana", Icons.Outlined.Edit),\n    TARIF("Laporan", Icons.Outlined.Assessment)',
    "tab Edit Stok di antara Aksesori dan Laporan"
)
replace_once(
    '                TabUtama.STOK -> StokAksesoriScreen(\n                    daftarBarang = daftarAksesori,\n                    onUpdateDaftar = { daftarAksesori = it }\n                )\n                TabUtama.TARIF -> LaporanHarianScreen(',
    '                TabUtama.STOK -> StokAksesoriScreen(\n                    daftarBarang = daftarAksesori,\n                    onUpdateDaftar = { daftarAksesori = it }\n                )\n                TabUtama.EDIT_STOK -> EditVoucherPerdanaScreen(onBack = { tabAktif = TabUtama.KASIR })\n                TabUtama.TARIF -> LaporanHarianScreen(',
    "hubungkan tab Edit Stok ke halaman pengelolaan voucher dan perdana"
)
replace_once(
    '    onVoucher: () -> Unit,\n    onPerdana: () -> Unit,\n    onEditStok: () -> Unit',
    '    onVoucher: () -> Unit,\n    onPerdana: () -> Unit',
    "hapus callback Edit Stok dari dashboard"
)
replace_once(
    '            onVoucher = { halamanKatalog = "Voucher" },\n            onPerdana = { halamanKatalog = "Kartu Perdana" },\n            onEditStok = { halamanKatalog = "Edit Stok Voucher & Perdana" }',
    '            onVoucher = { halamanKatalog = "Voucher" },\n            onPerdana = { halamanKatalog = "Kartu Perdana" }',
    "hapus routing Edit Stok dari dashboard"
)
replace_once(
    '            ElevatedCard(onClick = onEditStok, modifier = Modifier.weight(1f).height(96.dp),\n                shape = RoundedCornerShape(17.dp), colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFECE8FF))) {\n                Column(Modifier.fillMaxSize().padding(8.dp), horizontalAlignment = Alignment.CenterHorizontally,\n                    verticalArrangement = Arrangement.Center) {\n                    Text("⚙️", style = MaterialTheme.typography.headlineSmall)\n                    Text("Edit Stok", fontWeight = FontWeight.Bold, color = Color(0xFF49377D))\n                }\n            }\n',
    '',
    "hapus kartu Edit Stok dari dashboard"
)

# Persist all patches, including Voucher and Kartu Perdana additions above.
source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_VOUCHER_PERDANA_SUCCESS")


# Follow-up: real voucher/perdana checkout, editable inventory, and split turnover.
replace_once(
'''fun KatalogOperatorScreen(jenis: String, onBack: () -> Unit) {''',
'''fun KatalogOperatorScreen(
    jenis: String,
    onBack: () -> Unit,
    onBayar: (org.json.JSONObject) -> Unit
) {''',
    "callback pembayaran voucher dan perdana"
)
replace_once(
'''    val produkTersedia = remember(jenis) {
        val raw = context.getSharedPreferences("uswah_produk", android.content.Context.MODE_PRIVATE)
            .getString("produk", "[]") ?: "[]"
        runCatching {
            val arr = org.json.JSONArray(raw)
            (0 until arr.length()).map { arr.getJSONObject(it) }
                .filter { it.optString("jenis") == jenis && it.optInt("stok") > 0 }
        }.getOrDefault(emptyList())
    }''',
'''    var produkTersedia by remember(jenis) {
        mutableStateOf(runCatching {
            val raw = context.getSharedPreferences("uswah_produk", android.content.Context.MODE_PRIVATE)
                .getString("produk", "[]") ?: "[]"
            val arr = org.json.JSONArray(raw)
            (0 until arr.length()).map { arr.getJSONObject(it) }
                .filter { it.optString("jenis") == jenis && it.optInt("stok") > 0 }
        }.getOrDefault(emptyList()))
    }''',
    "stok katalog bisa diperbarui setelah pembayaran"
)
replace_once(
'''                if (kuotaDipilih != null) {
                    Surface(color = Color(0xFFE2F7EF), shape = RoundedCornerShape(14.dp),
                        modifier = Modifier.fillMaxWidth()) {
                        Text("Dipilih: " + dipilih + " • " + kuotaDipilih,
                            modifier = Modifier.padding(14.dp), color = Color(0xFF08745D), fontWeight = FontWeight.Bold)
                    }
                }''',
'''                val produkDipilih = paketOperator.firstOrNull {
                    it.optString("kuota").ifBlank { it.optString("nama") } == kuotaDipilih
                }
                produkDipilih?.let { item ->
                    ElevatedCard(modifier = Modifier.fillMaxWidth(),
                        colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFEAF4FF))) {
                        Column(Modifier.fillMaxWidth().padding(15.dp),
                            verticalArrangement = Arrangement.spacedBy(7.dp)) {
                            Text(item.optString("nama"), fontWeight = FontWeight.ExtraBold,
                                style = MaterialTheme.typography.titleMedium)
                            Text("Modal: " + formatRupiah(item.optLong("modal")) +
                                "  •  Harga jual: " + formatRupiah(item.optLong("jual")))
                            Text("Stok tersedia: " + item.optInt("stok"),
                                color = Color(0xFF08745D), fontWeight = FontWeight.SemiBold)
                            Button(
                                onClick = {
                                    val stokSaatIni = item.optInt("stok")
                                    if (stokSaatIni > 0) {
                                        val modalProduk = item.optLong("modal")
                                        val jualProduk = item.optLong("jual")
                                        if (jualProduk <= 0L || modalProduk < 0L) return@Button
                                        val idProduk = item.optLong("id", System.currentTimeMillis())
                                        val semua = runCatching {
                                            val raw = context.getSharedPreferences("uswah_produk", android.content.Context.MODE_PRIVATE)
                                                .getString("produk", "[]") ?: "[]"
                                            val arr = org.json.JSONArray(raw)
                                            (0 until arr.length()).map { arr.getJSONObject(it) }
                                        }.getOrDefault(emptyList())
                                        val index = semua.indexOfFirst {
                                            it.optLong("id", -1L) == idProduk ||
                                                (it === item)
                                        }
                                        if (index >= 0) {
                                            val terjual = org.json.JSONObject(semua[index].toString())
                                            terjual.put("id", idProduk)
                                            terjual.put("stok", stokSaatIni - 1)
                                            val diperbarui = semua.toMutableList()
                                            diperbarui[index] = terjual
                                            val arr = org.json.JSONArray()
                                            diperbarui.forEach { arr.put(it) }
                                            context.getSharedPreferences("uswah_produk", android.content.Context.MODE_PRIVATE)
                                                .edit().putString("produk", arr.toString()).apply()
                                            produkTersedia = produkTersedia.mapNotNull { p ->
                                                if (p === item || p.optLong("id", -2L) == idProduk) {
                                                    if (stokSaatIni - 1 > 0) terjual else null
                                                } else p
                                            }
                                            onBayar(org.json.JSONObject(item.toString()).apply {
                                                put("id", idProduk)
                                            })
                                            kuotaDipilih = null
                                        }
                                    }
                                },
                                modifier = Modifier.fillMaxWidth()
                            ) { Text("Bayar • " + formatRupiah(item.optLong("jual"))) }
                        }
                    }
                }''',
    "tombol bayar dan pengurangan stok voucher perdana"
)

replace_once(
'''            "Voucher" -> KatalogOperatorScreen("Voucher", onBack = { halamanKatalog = null })
            "Kartu Perdana" -> KatalogOperatorScreen("Kartu Perdana", onBack = { halamanKatalog = null })''',
'''            "Voucher" -> KatalogOperatorScreen(
                "Voucher",
                onBack = { halamanKatalog = null },
                onBayar = { produk ->
                    val modalProduk = produk.optLong("modal")
                    val jualProduk = produk.optLong("jual")
                    val waktuBayar = SimpleDateFormat("dd/MM/yyyy HH:mm", Locale("in", "ID")).format(Date())
                    onSimpanTransaksi(
                        TransaksiKasir(
                            id = (System.currentTimeMillis() % 1_000_000).toInt(),
                            waktu = waktuBayar,
                            layanan = "Voucher",
                            detail = produk.optString("operator") + " • " + produk.optString("nama"),
                            nominalPokok = modalProduk,
                            biayaAdminAtauLaba = jualProduk - modalProduk,
                            totalBayar = jualProduk,
                            hargaModal = modalProduk,
                            hargaJual = jualProduk
                        ), null, 0
                    )
                    tampilkanBeranda = true
                    halamanKatalog = null
                }
            )
            "Kartu Perdana" -> KatalogOperatorScreen(
                "Kartu Perdana",
                onBack = { halamanKatalog = null },
                onBayar = { produk ->
                    val modalProduk = produk.optLong("modal")
                    val jualProduk = produk.optLong("jual")
                    val waktuBayar = SimpleDateFormat("dd/MM/yyyy HH:mm", Locale("in", "ID")).format(Date())
                    onSimpanTransaksi(
                        TransaksiKasir(
                            id = (System.currentTimeMillis() % 1_000_000).toInt(),
                            waktu = waktuBayar,
                            layanan = "Kartu Perdana",
                            detail = produk.optString("operator") + " • " + produk.optString("nama"),
                            nominalPokok = modalProduk,
                            biayaAdminAtauLaba = jualProduk - modalProduk,
                            totalBayar = jualProduk,
                            hargaModal = modalProduk,
                            hargaJual = jualProduk
                        ), null, 0
                    )
                    tampilkanBeranda = true
                    halamanKatalog = null
                }
            )''',
    "simpan pembayaran voucher perdana ke riwayat kasir"
)

replace_once(
'''    var stok by remember { mutableStateOf("") }
    val context = LocalContext.current''',
'''    var stok by remember { mutableStateOf("") }
    var editIndex by remember { mutableStateOf<Int?>(null) }
    val context = LocalContext.current''',
    "state mode edit produk voucher perdana"
)
replace_once(
'''                produkTab.forEach { p ->
                    ElevatedCard(Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                            Text(p.optString("nama"), fontWeight = FontWeight.Bold)
                            Text(p.optString("operator") + " • " + p.optString("kuota"))
                            Text("Modal Rp" + p.optString("modal") + " | Jual Rp" + p.optString("jual") + " | Stok " + p.optInt("stok"))
                        }
                    }
                }''',
'''                produkTab.forEach { p ->
                    ElevatedCard(
                        onClick = {
                            editIndex = daftarProduk.indexOf(p)
                            operator = p.optString("operator", "Telkomsel")
                            nama = p.optString("nama")
                            kuota = p.optString("kuota")
                            modal = p.optString("modal")
                            jual = p.optString("jual")
                            stok = p.optInt("stok").toString()
                            showForm = true
                        },
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Text(p.optString("nama"), modifier = Modifier.weight(1f), fontWeight = FontWeight.Bold)
                                Text("EDIT", color = MaterialTheme.colorScheme.primary,
                                    style = MaterialTheme.typography.labelSmall, fontWeight = FontWeight.Bold)
                            }
                            Text(p.optString("operator") + " • " + p.optString("kuota"))
                            Text("Modal " + formatRupiah(p.optLong("modal")) +
                                " | Jual " + formatRupiah(p.optLong("jual")) + " | Stok " + p.optInt("stok"))
                            Text("Ketuk untuk ubah stok atau harga",
                                style = MaterialTheme.typography.labelSmall, color = Color(0xFF64748B))
                        }
                    }
                }''',
    "kartu produk bisa dibuka untuk edit stok dan harga"
)
replace_once(
'''        AlertDialog(onDismissRequest = { showForm = false }, title = { Text("Tambah " + tab) },''',
'''        AlertDialog(onDismissRequest = { showForm = false }, title = {
            Text(if (editIndex == null) "Tambah " + tab else "Edit " + tab)
        },''',
    "judul dialog tambah atau edit"
)
replace_once(
'''                    val item = org.json.JSONObject().apply {
                        put("jenis", tab); put("operator", operator); put("nama", nama)
                        put("kuota", kuota.ifBlank { nama }); put("modal", modal); put("jual", jual)
                        put("stok", stok.toIntOrNull() ?: 0)
                    }
                    daftarProduk = daftarProduk + item
                    val arr = org.json.JSONArray()
                    daftarProduk.forEach { arr.put(it) }''',
'''                    val item = org.json.JSONObject().apply {
                        val indexEdit = editIndex
                        val dataLama = indexEdit?.let { daftarProduk.getOrNull(it) }
                        put("id", dataLama?.optLong("id")?.takeIf { it > 0L } ?: (System.currentTimeMillis() + (indexEdit ?: 0)))
                        put("jenis", tab); put("operator", operator); put("nama", nama)
                        put("kuota", kuota.ifBlank { nama }); put("modal", modal.toLongOrNull() ?: 0L)
                        put("jual", jual.toLongOrNull() ?: 0L)
                        put("stok", stok.toIntOrNull() ?: 0)
                    }
                    daftarProduk = if (editIndex != null && editIndex!! in daftarProduk.indices) {
                        daftarProduk.toMutableList().also { it[editIndex!!] = item }
                    } else daftarProduk + item
                    val arr = org.json.JSONArray()
                    daftarProduk.forEach { arr.put(it) }''',
    "simpan perubahan produk tanpa duplikasi"
)
replace_once(
'''                    nama = ""; kuota = ""; modal = ""; jual = ""; stok = ""
                    showForm = false''',
'''                    nama = ""; kuota = ""; modal = ""; jual = ""; stok = ""
                    editIndex = null
                    showForm = false''',
    "reset form edit setelah simpan"
)
replace_once(
'''            dismissButton = { TextButton(onClick = { showForm = false }) { Text("Batal") } }''',
'''            dismissButton = { TextButton(onClick = {
                showForm = false
                editIndex = null
                nama = ""; kuota = ""; modal = ""; jual = ""; stok = ""
            }) { Text("Batal") } }''',
    "reset mode edit saat batal"
)

replace_once(
'''                val omzet = itemsTanggal.sumOf { it.totalBayar }
                val profit = itemsTanggal.sumOf { it.biayaAdminAtauLaba }
                Column(Modifier.fillMaxSize(), verticalArrangement = Arrangement.spacedBy(9.dp)) {
                    Text("Omzet  " + formatRupiah(omzet), fontWeight = FontWeight.Bold)
                    Text("Profit / Admin  " + formatRupiah(profit), fontWeight = FontWeight.Bold,
                        color = Color(0xFF07836D))''',
'''                val omzetTransaksi = itemsTanggal.filter {
                    it.layanan.startsWith("Top Up") || it.layanan.startsWith("Transfer") ||
                        it.layanan.startsWith("Tarik Tunai") || it.layanan.startsWith("Token") ||
                        it.layanan.startsWith("Pulsa")
                }.sumOf { it.totalBayar }
                val omzetFisik = itemsTanggal.filter {
                    it.layanan.startsWith("Voucher") || it.layanan.startsWith("Kartu Perdana") ||
                        it.layanan.startsWith("Aksesori")
                }.sumOf { it.totalBayar }
                val omzet = omzetTransaksi + omzetFisik
                val profit = itemsTanggal.sumOf { it.biayaAdminAtauLaba }
                Column(Modifier.fillMaxSize(), verticalArrangement = Arrangement.spacedBy(9.dp)) {
                    Text("Total Omzet  " + formatRupiah(omzet), fontWeight = FontWeight.ExtraBold)
                    ElevatedCard(modifier = Modifier.fillMaxWidth(),
                        colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFE8F1FF))) {
                        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                            Text("OMZET TRANSAKSI", fontWeight = FontWeight.Bold, color = Color(0xFF2457A6))
                            Text(formatRupiah(omzetTransaksi), fontWeight = FontWeight.ExtraBold,
                                style = MaterialTheme.typography.titleLarge)
                            Text("Top up • Transfer bank • Tarik tunai • Token • Pulsa/kuota",
                                style = MaterialTheme.typography.labelSmall, color = Color(0xFF64748B))
                        }
                    }
                    ElevatedCard(modifier = Modifier.fillMaxWidth(),
                        colors = CardDefaults.elevatedCardColors(containerColor = Color(0xFFE2F7EF))) {
                        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                            Text("OMZET FISIK", fontWeight = FontWeight.Bold, color = Color(0xFF08745D))
                            Text(formatRupiah(omzetFisik), fontWeight = FontWeight.ExtraBold,
                                style = MaterialTheme.typography.titleLarge)
                            Text("Voucher • Aksesori • Kartu perdana",
                                style = MaterialTheme.typography.labelSmall, color = Color(0xFF64748B))
                        }
                    }
                    Text("Profit / Admin  " + formatRupiah(profit), fontWeight = FontWeight.Bold,
                        color = Color(0xFF07836D))''',
    "pisahkan omzet transaksi dan omzet fisik pada laporan harian"
)

source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_VOUCHER_CHECKOUT_REPORT_SUCCESS")



# Tambahkan kaligrafi Al-Insyirah pada seluruh menu yang diminta.
replace_once(
    '''@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun KatalogOperatorScreen(''',
    '''@Composable
private fun HeaderAyatMenu() {
    Surface(
        modifier = Modifier.fillMaxWidth(),
        shape = RoundedCornerShape(18.dp),
        color = Color(0xFF102B59),
        shadowElevation = 3.dp
    ) {
        Column(
            modifier = Modifier.fillMaxWidth().padding(horizontal = 14.dp, vertical = 10.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(3.dp)
        ) {
            Text(
                "✦  QS. AL-INSYIRAH : 6  ✦",
                color = Color(0xFFFFDFA0),
                style = MaterialTheme.typography.labelSmall,
                fontWeight = FontWeight.SemiBold
            )
            Text(
                "إِنَّ مَعَ الْعُسْرِ يُسْرًا",
                color = Color(0xFFFFD66B),
                style = MaterialTheme.typography.headlineSmall,
                fontWeight = FontWeight.Bold,
                fontFamily = androidx.compose.ui.text.font.FontFamily.Serif,
                textAlign = androidx.compose.ui.text.style.TextAlign.Center
            )
            Text(
                "Sesungguhnya bersama kesulitan ada kemudahan.",
                color = Color(0xFFE5EEFF),
                style = MaterialTheme.typography.bodySmall,
                textAlign = androidx.compose.ui.text.style.TextAlign.Center
            )
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun KatalogOperatorScreen(''',
    "header kaligrafi reusable untuk semua menu"
)
replace_once(
    '''        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp).verticalScroll(rememberScrollState()),
            verticalArrangement = Arrangement.spacedBy(13.dp)) {
            Text("PILIH OPERATOR",''',
    '''        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp).verticalScroll(rememberScrollState()),
            verticalArrangement = Arrangement.spacedBy(13.dp)) {
            HeaderAyatMenu()
            Text("PILIH OPERATOR",''',
    "kaligrafi menu voucher dan perdana"
)
replace_once(
    '''        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp), verticalArrangement = Arrangement.spacedBy(13.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {''',
    '''        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp), verticalArrangement = Arrangement.spacedBy(13.dp)) {
            HeaderAyatMenu()
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {''',
    "kaligrafi menu pengelolaan voucher dan perdana"
)
replace_once(
    '''        ) {
            ElevatedCard(
                shape = RoundedCornerShape(14.dp),''',
    '''        ) {
            HeaderAyatMenu()
            ElevatedCard(
                shape = RoundedCornerShape(14.dp),''',
    "kaligrafi menu riwayat"
)
replace_once(
    '''                        Text(
                            text = "${daftarBarang.size} produk • $jumlahStokMenipis stok menipis/habis",
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )''',
    '''                        Text(
                            text = "${daftarBarang.size} produk • $jumlahStokMenipis stok menipis/habis",
                            style = MaterialTheme.typography.bodySmall,
                            color = Color.White
                        )''',
    "putihkan tulisan jumlah produk dan stok aksesori"
)
replace_once(
    '''        ) {
            OutlinedTextField(
                value = kataPencarian,''',
    '''        ) {
            HeaderAyatMenu()
            OutlinedTextField(
                value = kataPencarian,''',
    "kaligrafi menu aksesori"
)
replace_once(
    '''        Column(Modifier.fillMaxSize().padding(innerPadding).padding(16.dp)) {
            if (tanggalDipilih == null) {''',
    '''        Column(Modifier.fillMaxSize().padding(innerPadding).padding(16.dp)) {
            HeaderAyatMenu()
            if (tanggalDipilih == null) {''',
    "kaligrafi menu laporan"
)

source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_MENU_KALIGRAFI_SUCCESS")

# Posisikan kaligrafi pada header paling atas, sebelum judul setiap menu.
replace_once(
    'TopAppBar(title = { Text(jenis, fontWeight = FontWeight.Bold) },',
    'TopAppBar(title = { Column(horizontalAlignment = Alignment.Start) { HeaderAyatMenu(); Text(jenis, fontWeight = FontWeight.Bold) } },',
    "kaligrafi di atas judul katalog"
)
replace_once(
    'TopAppBar(title = { Text("Edit Voucher & Perdana", fontWeight = FontWeight.Bold) },',
    'TopAppBar(title = { Column { HeaderAyatMenu(); Text("Edit Voucher & Perdana", fontWeight = FontWeight.Bold) } },',
    "kaligrafi di atas judul pengelolaan voucher"
)
replace_once(
    'title = { Text("Riwayat Transaksi", fontWeight = FontWeight.SemiBold, color = Color.White) },',
    'title = { Column { HeaderAyatMenu(); Text("Riwayat Transaksi", fontWeight = FontWeight.SemiBold, color = Color.White) } },',
    "kaligrafi di atas judul riwayat"
)
replace_once(
    '''                title = {
                    Column {
                        Text("Stok Aksesori", fontWeight = FontWeight.SemiBold, color = Color.White)''',
    '''                title = {
                    Column {
                        HeaderAyatMenu()
                        Text("Stok Aksesori", fontWeight = FontWeight.SemiBold, color = Color.White)''',
    "kaligrafi di atas judul aksesori"
)
replace_once(
    '''            title = { Text(if (tanggalDipilih == null) "Laporan Harian" else "Laporan " + tanggalDipilih,
                fontWeight = FontWeight.Bold) },''',
    '''            title = { Column {
                HeaderAyatMenu()
                Text(if (tanggalDipilih == null) "Laporan Harian" else "Laporan " + tanggalDipilih,
                    fontWeight = FontWeight.Bold)
            } },''',
    "kaligrafi di atas judul laporan"
)

# Hapus kaligrafi yang sebelumnya berada di bawah TopAppBar.
replace_once(
    '''        ) {
            HeaderAyatMenu()
            ElevatedCard(
                shape = RoundedCornerShape(14.dp),''',
    '''        ) {
            ElevatedCard(
                shape = RoundedCornerShape(14.dp),''',
    "hapus kaligrafi duplikat dari isi riwayat"
)
replace_once(
    '''        ) {
            HeaderAyatMenu()
            OutlinedTextField(
                value = kataPencarian,''',
    '''        ) {
            OutlinedTextField(
                value = kataPencarian,''',
    "hapus kaligrafi duplikat dari isi aksesori"
)
replace_once(
    '''        Column(Modifier.fillMaxSize().padding(innerPadding).padding(16.dp)) {
            HeaderAyatMenu()
            if (tanggalDipilih == null) {''',
    '''        Column(Modifier.fillMaxSize().padding(innerPadding).padding(16.dp)) {
            if (tanggalDipilih == null) {''',
    "hapus kaligrafi duplikat dari isi laporan"
)
replace_once(
    '''        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp).verticalScroll(rememberScrollState()),
            verticalArrangement = Arrangement.spacedBy(13.dp)) {
            HeaderAyatMenu()
            Text("PILIH OPERATOR",''',
    '''        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp).verticalScroll(rememberScrollState()),
            verticalArrangement = Arrangement.spacedBy(13.dp)) {
            Text("PILIH OPERATOR",''',
    "hapus kaligrafi duplikat dari isi katalog"
)
replace_once(
    '''        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp), verticalArrangement = Arrangement.spacedBy(13.dp)) {
            HeaderAyatMenu()
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {''',
    '''        Column(Modifier.fillMaxSize().padding(padding).padding(16.dp), verticalArrangement = Arrangement.spacedBy(13.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {''',
    "hapus kaligrafi duplikat dari isi pengelolaan voucher"
)

source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_KALIGRAFI_HEADER_ATAS_SUCCESS")


# Perbaikan posisi kaligrafi: letakkan banner DI LUAR TopAppBar agar tidak terpotong tinggi toolbar.
replace_once(
'''Scaffold(topBar = {
        TopAppBar(title = { Column(horizontalAlignment = Alignment.Start) { HeaderAyatMenu(); Text(jenis, fontWeight = FontWeight.Bold) } },
            navigationIcon = { TextButton(onClick = onBack) { Text("‹ Kembali") } })
    }) { padding ->''',
'''Scaffold(topBar = {
        Column {
            HeaderAyatMenu()
            TopAppBar(title = { Text(jenis, fontWeight = FontWeight.Bold) },
                navigationIcon = { TextButton(onClick = onBack) { Text("‹ Kembali") } })
        }
    }) { padding ->''',
"banner katalog di luar TopAppBar"
)
replace_once(
'''Scaffold(topBar = {
        TopAppBar(title = { Column { HeaderAyatMenu(); Text("Edit Voucher & Perdana", fontWeight = FontWeight.Bold) } },
            navigationIcon = { TextButton(onClick = onBack) { Text("‹ Kembali") } })
    }) { padding ->''',
'''Scaffold(topBar = {
        Column {
            HeaderAyatMenu()
            TopAppBar(title = { Text("Edit Voucher & Perdana", fontWeight = FontWeight.Bold) },
                navigationIcon = { TextButton(onClick = onBack) { Text("‹ Kembali") } })
        }
    }) { padding ->''',
"banner edit voucher di luar TopAppBar"
)
replace_once(
'''        topBar = {
            TopAppBar(
                title = { Column { HeaderAyatMenu(); Text("Riwayat Transaksi", fontWeight = FontWeight.SemiBold, color = Color.White) } },
                colors = TopAppBarDefaults.topAppBarColors(''',
'''        topBar = {
            Column {
                HeaderAyatMenu()
                TopAppBar(
                title = { Text("Riwayat Transaksi", fontWeight = FontWeight.SemiBold, color = Color.White) },
                colors = TopAppBarDefaults.topAppBarColors(''',
"banner riwayat di luar TopAppBar"
)
replace_once(
'''                ),
            )
        }
    ) { innerPadding ->''',
'''                ),
                )
            }
        }
    ) { innerPadding ->''',
"penutup kolom header riwayat"
)
replace_once(
'''        topBar = {
            TopAppBar(
                title = {
                    Column {
                        HeaderAyatMenu()
                        Text("Stok Aksesori", fontWeight = FontWeight.SemiBold, color = Color.White)''',
'''        topBar = {
            Column {
                HeaderAyatMenu()
                TopAppBar(
                title = {
                    Column {
                        Text("Stok Aksesori", fontWeight = FontWeight.SemiBold, color = Color.White)''',
"banner aksesori di luar TopAppBar"
)
replace_once(
'''                    actionIconContentColor = Color.White
                )
            )
        },
        floatingActionButton = {''',
'''                    actionIconContentColor = Color.White
                )
                )
            }
        },
        floatingActionButton = {''',
"penutup kolom header aksesori"
)
replace_once(
'''    Scaffold(topBar = {
        TopAppBar(
            title = { Column {
                HeaderAyatMenu()
                Text(if (tanggalDipilih == null) "Laporan Harian" else "Laporan " + tanggalDipilih,
                    fontWeight = FontWeight.Bold)
            } },''',
'''    Scaffold(topBar = {
        Column {
        HeaderAyatMenu()
        TopAppBar(
            title = { Text(if (tanggalDipilih == null) "Laporan Harian" else "Laporan " + tanggalDipilih,
                fontWeight = FontWeight.Bold) },''',
"banner laporan di luar TopAppBar"
)
replace_once(
'''            } }
        )
    }) { innerPadding ->''',
'''            } }
        )
        }
    }) { innerPadding ->''',
"penutup kolom header laporan"
)


# Simpan tarif admin agar perubahan tidak hilang saat aplikasi ditutup.
old_tarif_state = '''    val daftarTarif = remember {
        mutableStateMapOf<KategoriTarif, List<RentangAdminUi>>().apply {
            KategoriTarif.entries.forEach { put(it, presetTarifUswahCell(it)) }
        }
    }

    val context = LocalContext.current
'''
new_tarif_state = '''    val context = LocalContext.current
    val daftarTarif = remember {
        mutableStateMapOf<KategoriTarif, List<RentangAdminUi>>().apply {
            val prefs = context.getSharedPreferences(PREFS_USWAH, Context.MODE_PRIVATE)
            KategoriTarif.entries.forEach { kategori ->
                val raw = prefs.getString("tarif_${kategori.name}", null)
                val data = if (raw == null) {
                    presetTarifUswahCell(kategori)
                } else {
                    runCatching {
                        val arr = JSONArray(raw)
                        List(arr.length()) { index ->
                            arr.getJSONObject(index).let { item ->
                                RentangAdminUi(
                                    item.getInt("id"),
                                    item.getLong("min"),
                                    item.getLong("max"),
                                    item.getLong("admin")
                                )
                            }
                        }
                    }.getOrElse { presetTarifUswahCell(kategori) }
                }
                put(kategori, data)
            }
        }
    }
'''
if old_tarif_state not in code:
    raise SystemExit("Patch penyimpanan tarif gagal: bagian state tarif tidak ditemukan.")
code = code.replace(old_tarif_state, new_tarif_state, 1)

old_riwayat_effect = '''    LaunchedEffect(riwayatTransaksi) { simpanRiwayat(context, riwayatTransaksi) }
'''
new_riwayat_effect = '''    LaunchedEffect(riwayatTransaksi) { simpanRiwayat(context, riwayatTransaksi) }
    LaunchedEffect(daftarTarif.toMap()) {
        val editor = context.getSharedPreferences(PREFS_USWAH, Context.MODE_PRIVATE).edit()
        KategoriTarif.entries.forEach { kategori ->
            val array = JSONArray()
            daftarTarif[kategori].orEmpty().forEach { rentang ->
                array.put(JSONObject().apply {
                    put("id", rentang.id)
                    put("min", rentang.minNominal)
                    put("max", rentang.maxNominal)
                    put("admin", rentang.biayaAdmin)
                })
            }
            editor.putString("tarif_${kategori.name}", array.toString())
        }
        editor.apply()
    }
'''
if old_riwayat_effect not in code:
    raise SystemExit("Patch penyimpanan tarif gagal: titik LaunchedEffect riwayat tidak ditemukan.")
code = code.replace(old_riwayat_effect, new_riwayat_effect, 1)

# Banner kaligrafi yang terisi rapi, konsisten, dan tidak menyisakan bidang biru kosong.
header_start = code.find("@Composable\nprivate fun HeaderAyatMenu() {")
if header_start < 0:
    raise SystemExit("Patch banner gagal: HeaderAyatMenu tidak ditemukan.")
header_end = code.find("\n\n@OptIn", header_start)
if header_end < 0:
    raise SystemExit("Patch banner gagal: batas HeaderAyatMenu tidak ditemukan.")
new_header = '''@Composable
private fun HeaderAyatMenu() {
    Surface(
        modifier = Modifier.fillMaxWidth(),
        shape = RoundedCornerShape(bottomStart = 22.dp, bottomEnd = 22.dp),
        color = Color(0xFF102B59),
        shadowElevation = 4.dp
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .heightIn(min = 154.dp)
                .padding(horizontal = 16.dp, vertical = 13.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(5.dp)
        ) {
            Text(
                "✦  ۞  ✦  ۞  ✦",
                color = Color(0xFFFFDFA0),
                style = MaterialTheme.typography.labelSmall,
                fontWeight = FontWeight.Bold
            )
            Text(
                "QS. AL-INSYIRAH : 6",
                color = Color(0xFFFFDFA0),
                style = MaterialTheme.typography.labelSmall,
                fontWeight = FontWeight.Bold
            )
            Text(
                "إِنَّ مَعَ الْعُسْرِ يُسْرًا",
                color = Color(0xFFFFD66B),
                style = MaterialTheme.typography.headlineMedium,
                fontWeight = FontWeight.Bold,
                fontFamily = androidx.compose.ui.text.font.FontFamily.Serif,
                textAlign = androidx.compose.ui.text.style.TextAlign.Center
            )
            Text(
                "Sesungguhnya bersama kesulitan ada kemudahan.",
                color = Color(0xFFE5EEFF),
                style = MaterialTheme.typography.bodySmall,
                textAlign = androidx.compose.ui.text.style.TextAlign.Center
            )
            Text(
                "۞  ✦  ۞",
                color = Color(0xFFFFDFA0),
                style = MaterialTheme.typography.labelSmall
            )
        }
    }
}'''
code = code[:header_start] + new_header + code[header_end:]

# Samakan banner pada halaman pengaturan tarif yang dibuka dari laporan.
tarif_start = code.find("fun TarifAdminScreen(")
if tarif_start >= 0:
    tail = code[tarif_start:]
    old_top = '''    Scaffold(
        topBar = {
            TopAppBar(
'''
    new_top = '''    Scaffold(
        topBar = {
            Column {
                HeaderAyatMenu()
                TopAppBar(
'''
    if old_top not in tail:
        raise SystemExit("Patch banner tarif gagal: TopAppBar pengaturan tarif tidak ditemukan.")
    tail = tail.replace(old_top, new_top, 1)
    old_close = '''            )
        },
        floatingActionButton = {
'''
    new_close = '''                )
            }
        },
        floatingActionButton = {
'''
    if old_close not in tail:
        raise SystemExit("Patch banner tarif gagal: penutup TopAppBar pengaturan tarif tidak ditemukan.")
    tail = tail.replace(old_close, new_close, 1)
    code = code[:tarif_start] + tail


source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_KALIGRAFI_FULL_VISIBLE_SUCCESS")
