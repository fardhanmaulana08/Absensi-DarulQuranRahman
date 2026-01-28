# Sistem Absensi Santri
Aplikasi Absensi untuk Asrama Yatim dan Dhuafa Darul Qur'an Rahman

## Fitur
- Dashboard dengan statistik absensi real-time
- Manajemen data santri (CRUD)
- Pencatatan absensi harian dengan 4 status: Hadir, Izin, Sakit, Alpha
- Laporan bulanan per santri
- Interface responsive dengan Bootstrap 5

## Struktur Project
```
absen-app/
├── app.py              # Backend utama (routing, logic)
├── db.py               # Database models & config
├── requirements.txt    # Dependencies
├── templates/          # Frontend templates
│   ├── base.html       # Base layout
│   ├── index.html      # Dashboard
│   ├── santri.html     # Daftar santri
│   ├── santri_form.html# Form tambah/edit santri
│   ├── absensi.html    # Halaman absensi
│   └── laporan.html    # Laporan bulanan
└── README.md
```

## Instalasi

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database MySQL
```sql
CREATE DATABASE absensi_db;
```

### 3. Konfigurasi Database
Edit file `app.py` baris 8:
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://username:password@localhost/absensi_db'
```
Ganti `username` dan `password` dengan kredensial MySQL lu.

### 4. Jalankan Aplikasi
```bash
python app.py
```

Buka browser: `http://127.0.0.1:5000`

## Penggunaan

### 1. Tambah Data Santri
- Klik menu "Data Santri"
- Klik tombol "Tambah Santri"
- Isi form (Nama, NIS, Kelas)
- Simpan

### 2. Catat Absensi
- Klik menu "Absensi"
- Pilih tanggal (default: hari ini)
- Pilih nama santri
- Pilih status (Hadir/Izin/Sakit/Alpha)
- Tambah keterangan jika perlu
- Simpan

### 3. Lihat Laporan
- Klik menu "Laporan"
- Pilih bulan yang ingin dilihat
- Klik "Cetak Laporan" untuk print

## Update & Customisasi

### Ganti Warna Tema
Edit `templates/base.html` bagian CSS atau ganti class Bootstrap:
- `bg-primary` → `bg-success`, `bg-info`, dll
- Tambah custom CSS di tag `<style>`

### Tambah Field Baru
1. Edit model di `db.py`
2. Tambahkan kolom di form template
3. Update logic di `app.py`

### Ganti Secret Key (PENTING!)
Edit `app.py` baris 7:
```python
app.config['SECRET_KEY'] = 'ganti-dengan-key-acak-lu'
```

## Troubleshooting

### Error koneksi database
- Pastikan MySQL service jalan
- Cek username/password di config
- Pastikan database sudah dibuat

### Port 5000 sudah dipakai
Edit `app.py` baris terakhir:
```python
app.run(debug=True, port=5001)
```

## Tech Stack
- Backend: Python Flask
- Database: MySQL
- Frontend: Bootstrap 5, Bootstrap Icons
- ORM: SQLAlchemy

## Developer
Fardhan Maulana Yunandar
IT Developer - Asrama Yatim dan Dhuafa Darul Qur'an Rahman

---
Dibuat dengan ❤️ untuk kemudahan manajemen asrama
