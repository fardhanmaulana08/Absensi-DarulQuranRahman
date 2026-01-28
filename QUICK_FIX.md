# QUICK FIX - Error MySQL Connection

## Masalah
Error: "Can't connect to MySQL server on 'localhost'"

## Solusi yang Udah Diterapkan
Gua udah ganti database dari MySQL ke SQLite, jadi:
- ✅ GAK PERLU install MySQL
- ✅ GAK PERLU setup database manual
- ✅ Database otomatis dibuat pas pertama kali run

## Cara Jalankan (SIMPLE!)

1. **Install ulang dependencies** (karena gua udah hapus PyMySQL):
   ```bash
   pip install -r requirements.txt
   ```

2. **Langsung jalankan**:
   ```bash
   python app.py
   ```

3. **Buka browser**:
   ```
   http://127.0.0.1:5000
   ```

File database `absensi.db` akan otomatis dibuat di folder project lu.

## Kalau Mau Tetap Pakai MySQL

Kalau lu tetep mau pakai MySQL, pastikan:

1. **Install MySQL Server** (XAMPP/MySQL Workbench)

2. **Start MySQL Service**:
   - XAMPP: Klik tombol "Start" di Apache & MySQL
   - Services: Cari "MySQL" dan start service-nya

3. **Buat Database**:
   ```sql
   CREATE DATABASE absensi_db;
   ```

4. **Edit app.py baris 8**:
   ```python
   # Ganti dari:
   app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///absensi.db'
   
   # Jadi:
   app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/absensi_db'
   # Note: Ganti 'root' dengan username MySQL lu, dan tambah password setelah ':'
   ```

5. **Install ulang dengan PyMySQL**:
   ```bash
   pip install PyMySQL cryptography
   ```

## Keuntungan SQLite vs MySQL

**SQLite** (sekarang):
- ✅ Zero setup, langsung jalan
- ✅ Gak perlu service eksternal
- ✅ Cukup buat aplikasi kecil-menengah
- ✅ File database portable (tinggal copy paste)

**MySQL** (optional):
- ✅ Lebih powerful buat data besar
- ✅ Multi-user concurrent access lebih baik
- ❌ Perlu install & maintain service
- ❌ Perlu setup username/password

Buat absensi asrama, SQLite udah lebih dari cukup!

---
Sekarang coba jalankan lagi dengan: `python app.py`
