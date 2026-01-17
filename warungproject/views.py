from django.shortcuts import render, redirect
from django.contrib import messages
from datetime import date

# --- 1. SIMULASI DATABASE (Source of Truth) ---
# Data Barang (12 Item untuk Tampilan Penuh)
# img: Path relatif ke folder static
DATA_BARANG = [
    {'id': 1, 'nama': 'Minyak Goreng 2L', 'harga_modal': 35000, 'harga_jual': 38000, 'stok': 24, 'kategori': 'Sembako', 'img': 'images/minyak.jpg'},
    {'id': 2, 'nama': 'Telur Ayam (kg)', 'harga_modal': 26000, 'harga_jual': 28000, 'stok': 3, 'kategori': 'Sembako', 'img': 'images/telur.jpg'},
    {'id': 3, 'nama': 'Gula Pasir 1kg', 'harga_modal': 13000, 'harga_jual': 16000, 'stok': 15, 'kategori': 'Sembako', 'img': 'images/gula.jpg'},
    {'id': 4, 'nama': 'Sabun Cuci Piring', 'harga_modal': 10000, 'harga_jual': 12500, 'stok': 4, 'kategori': 'Pembersih', 'img': 'images/sabuncucipiring.jpg'},
    {'id': 5, 'nama': 'Kopi Sachet Mix', 'harga_modal': 1200, 'harga_jual': 2000, 'stok': 50, 'kategori': 'Minuman', 'img': 'images/kopi.jpg'},
    {'id': 6, 'nama': 'Beras Premium 5kg', 'harga_modal': 65000, 'harga_jual': 72000, 'stok': 10, 'kategori': 'Sembako', 'img': 'images/beras.jpg'},
    {'id': 7, 'nama': 'Mie Instan Goreng', 'harga_modal': 2800, 'harga_jual': 3500, 'stok': 40, 'kategori': 'Makanan', 'img': 'images/mie.png'},
    {'id': 8, 'nama': 'Teh Celup Kotak', 'harga_modal': 5000, 'harga_jual': 7000, 'stok': 12, 'kategori': 'Minuman', 'img': 'images/tehkotak.jpg'},
    {'id': 9, 'nama': 'Deterjen Bubuk 1kg', 'harga_modal': 18000, 'harga_jual': 22000, 'stok': 8, 'kategori': 'Pembersih', 'img': 'images/deterjen.jpg'},
    {'id': 10, 'nama': 'Tepung Terigu 1kg', 'harga_modal': 10000, 'harga_jual': 13000, 'stok': 20, 'kategori': 'Sembako', 'img': 'images/tepung.jpg'},
    {'id': 11, 'nama': 'Kecap Manis 500ml', 'harga_modal': 15000, 'harga_jual': 18500, 'stok': 5, 'kategori': 'Sembako', 'img': 'images/kecap.jpg'},
    {'id': 12, 'nama': 'Sampu Sachet (Renceng)', 'harga_modal': 8000, 'harga_jual': 12000, 'stok': 15, 'kategori': 'Pembersih', 'img': 'images/shampo.jpg'},
]

DATA_SUPPLIER = [
    {'nama': 'Agen Gas Elpiji 3kg', 'jenis': 'Bahan Bakar', 'telp': '0812-3456-7890'},
    {'nama': 'Distributor Beras Makmur', 'jenis': 'Sembako', 'telp': '0812-9876-5432'},
    {'nama': 'Toko Plastik Jaya', 'jenis': 'Perlengkapan', 'telp': '0819-8888-7777'},
]

DATA_KEUANGAN = [
    {'id': 1, 'jenis': 'Masuk', 'jumlah': 5000000, 'keterangan': 'Modal Awal Warung', 'tanggal': '2025-01-01'},
]

# --- 2. FUNGSI LOGIKA (VIEWS) ---

def index(request):
    total_aset = 0
    jumlah_kritis = 0
    
    # Hitung Aset & Cek Stok Kritis Realtime dari DATA_BARANG
    for barang in DATA_BARANG:
        total_aset += barang['stok'] * barang['harga_modal']
        # KONSISTENSI: Pastikan di sini juga pakai <= 5
        if barang['stok'] <= 5: 
            jumlah_kritis += 1

    total_saldo = 0
    for trans in DATA_KEUANGAN:
        if trans['jenis'] == 'Masuk':
            total_saldo += trans['jumlah']
        else:
            total_saldo -= trans['jumlah']

    transaksi_terakhir = DATA_KEUANGAN[-5:] 
    transaksi_terakhir.reverse() 

    context = {
        'total_aset': f"{total_aset:,}".replace(',', '.'),
        'total_saldo': f"{total_saldo:,}".replace(',', '.'),
        'jumlah_kritis': jumlah_kritis,
        'jumlah_barang': len(DATA_BARANG),
        'transaksi_list': transaksi_terakhir,
    }
    return render(request, 'home.html', context)

def keuangan(request):
    if request.method == 'POST':
        jenis = request.POST.get('jenis')
        jumlah = int(request.POST.get('jumlah'))
        keterangan = request.POST.get('keterangan')
        tanggal = request.POST.get('tanggal')

        item_baru = {
            'id': len(DATA_KEUANGAN) + 1,
            'jenis': jenis,
            'jumlah': jumlah,
            'keterangan': keterangan,
            'tanggal': tanggal
        }
        DATA_KEUANGAN.append(item_baru)
        messages.success(request, 'Transaksi berhasil dicatat!')
        return redirect('keuangan')

    total_saldo = 0
    for trans in DATA_KEUANGAN:
        if trans['jenis'] == 'Masuk':
            total_saldo += trans['jumlah']
        else:
            total_saldo -= trans['jumlah']

    context = {
        'transaksi_list': DATA_KEUANGAN,
        'total_saldo': f"{total_saldo:,}".replace(',', '.')
    }
    return render(request, 'keuangan.html', context)

def gallery(request):
    # PENTING: Kirim DATA_BARANG agar gallery dinamis mengikuti perubahan stok
    context = {'barang_list': DATA_BARANG}
    return render(request, 'gallery.html', context)

def contact(request):
    context = {'supplier_list': DATA_SUPPLIER}
    return render(request, 'contact.html', context)

def about(request):
    return render(request, 'about.html')

def form_input(request):
    if request.method == 'POST':
        action_type = request.POST.get('action_type')

        # --- UPDATE STOK (JUAL/RESTOCK) ---
        if action_type == 'update_stok':
            try:
                barang_id = int(request.POST.get('barang_id'))
                jenis_update = request.POST.get('jenis_update')
                jumlah = int(request.POST.get('jumlah_update'))

                # Cari barang di List (Source of Truth)
                target_barang = next((item for item in DATA_BARANG if item['id'] == barang_id), None)

                if target_barang:
                    if jenis_update == 'keluar': # Penjualan
                        if target_barang['stok'] >= jumlah:
                            target_barang['stok'] -= jumlah
                            
                            # Catat Keuangan Otomatis
                            total_uang = target_barang['harga_jual'] * jumlah
                            transaksi_baru = {
                                'id': len(DATA_KEUANGAN) + 1,
                                'jenis': 'Masuk',
                                'jumlah': total_uang,
                                'keterangan': f"Penjualan {target_barang['nama']} ({jumlah} pcs)",
                                'tanggal': str(date.today())
                            }
                            DATA_KEUANGAN.append(transaksi_baru)
                            messages.success(request, f"Berhasil menjual {jumlah} {target_barang['nama']}. Stok sisa: {target_barang['stok']}")
                            
                            # UPDATE: Redirect ke Gallery setelah sukses Jual
                            return redirect('gallery') 
                        else:
                            messages.error(request, f"Gagal! Stok {target_barang['nama']} tidak cukup. Sisa: {target_barang['stok']}")
                    
                    elif jenis_update == 'masuk': # Restock
                        target_barang['stok'] += jumlah
                        
                        # Catat Pengeluaran Modal
                        total_modal = target_barang['harga_modal'] * jumlah
                        transaksi_baru = {
                            'id': len(DATA_KEUANGAN) + 1,
                            'jenis': 'Keluar',
                            'jumlah': total_modal,
                            'keterangan': f"Restock {target_barang['nama']} ({jumlah} pcs)",
                            'tanggal': str(date.today())
                        }
                        DATA_KEUANGAN.append(transaksi_baru)
                        messages.success(request, f"Berhasil Restock {jumlah} {target_barang['nama']}. Stok sekarang: {target_barang['stok']}")
                        
                        # UPDATE: Redirect ke Gallery setelah sukses Restock
                        return redirect('gallery')
                else:
                    messages.error(request, "Barang tidak ditemukan.")
            except (ValueError, TypeError):
                messages.error(request, "Input tidak valid.")
            
            # Jika error, tetap di form agar user bisa perbaiki
            return redirect('form_input')

        # --- TAMBAH BARANG BARU ---
        elif action_type == 'tambah_baru':
            nama = request.POST.get('nama_barang')
            harga_modal = int(request.POST.get('harga_modal'))
            harga_jual = int(request.POST.get('harga_jual'))
            stok = int(request.POST.get('stok_awal'))
            kategori = request.POST.get('kategori')
            
            if stok < 0:
                messages.error(request, 'Stok tidak boleh negatif!')
                return redirect('form_input') # Error tetap di form
            else:
                item_baru = {
                    'id': len(DATA_BARANG) + 1,
                    'nama': nama,
                    'harga_modal': harga_modal,
                    'harga_jual': harga_jual,
                    'stok': stok,
                    'kategori': kategori,
                    'img': 'img/default_product.jpg'
                }
                DATA_BARANG.append(item_baru)
                messages.success(request, f'Barang baru "{nama}" berhasil disimpan!')
                
                # UPDATE: Redirect ke Gallery setelah sukses Tambah Barang Baru
                return redirect('gallery')

        # --- HAPUS BARANG ---
        elif action_type == 'hapus_barang':
            try:
                barang_id = int(request.POST.get('barang_id'))
                target_barang = next((item for item in DATA_BARANG if item['id'] == barang_id), None)
                if target_barang:
                    nama_hapus = target_barang['nama']
                    DATA_BARANG.remove(target_barang)
                    messages.success(request, f'Barang "{nama_hapus}" berhasil dihapus permanen.')
                else:
                    messages.error(request, "Barang tidak ditemukan.")
            except (ValueError, TypeError):
                messages.error(request, "Terjadi kesalahan sistem.")
            return redirect('form_input')

    # Kirim data terbaru ke form agar dropdown update stok selalu fresh
    context = {'barang_list': DATA_BARANG}
    return render(request, 'form.html', context)

def login_view(request):
    if request.method == 'POST':
        user = request.POST.get('username')
        pw = request.POST.get('password')
        if user == 'admin' and pw == '12345':
            request.session['user_id'] = 1 
            request.session['username'] = user
            messages.success(request, f'Selamat datang, {user}!')
            return redirect('index')
        else:
            messages.error(request, 'Username atau password salah!')
    return render(request, 'login.html')

def logout_view(request):
    request.session.flush()
    return redirect('login')