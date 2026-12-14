from pathlib import Path
import sys

source = Path(sys.argv[1]) / "app/src/main/java/com/uswahkasir/MainActivity.kt"
code = source.read_text(encoding="utf-8")

def replace_once(old, new, label):
    global code
    count = code.count(old)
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
                    Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
                        Text(
                            "Selamat datang di Uswah Kasir",
                            style = MaterialTheme.typography.labelMedium,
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
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFFEAF2FF)
                )
            )''',
    "header sapaan dan motivasi UswahKasir"
)

source.write_text(code, encoding="utf-8")
print("PATCH_USWAH_SUCCESS")
