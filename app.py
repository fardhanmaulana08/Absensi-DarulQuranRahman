from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from db import db, init_db, Santri, Absensi
from datetime import datetime, date
from sqlalchemy import func
from sqlalchemy import extract

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ganti-dengan-secret-key-lu'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///absensi.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

init_db(app)

# Dashboard
@app.route('/')
def index():
    total_santri = Santri.query.count()
    today = date.today()
    absen_hari_ini = Absensi.query.filter_by(tanggal=today).count()
    
    # Statistik status hari ini
    stats = db.session.query(
        Absensi.status, 
        func.count(Absensi.id)
    ).filter_by(tanggal=today).group_by(Absensi.status).all()
    
    stats_dict = {s[0]: s[1] for s in stats}
    
    return render_template('index.html', 
                         total_santri=total_santri,
                         absen_hari_ini=absen_hari_ini,
                         stats=stats_dict,
                         today=today)

# Data Santri
@app.route('/santri')
def santri_list():
    santri = Santri.query.order_by(Santri.nama).all()
    return render_template('santri.html', santri=santri)

@app.route('/santri/add', methods=['GET', 'POST'])
def santri_add():
    if request.method == 'POST':
        nama = request.form['nama']
        nis = request.form['nis']
        kelas = request.form['kelas']
        
        # Cek NIS duplikat
        existing = Santri.query.filter_by(nis=nis).first()
        if existing:
            flash('NIS sudah terdaftar!', 'danger')
            return redirect(url_for('santri_add'))
        
        santri = Santri(nama=nama, nis=nis, kelas=kelas)
        db.session.add(santri)
        db.session.commit()
        flash('Santri berhasil ditambahkan!', 'success')
        return redirect(url_for('santri_list'))
    
    return render_template('santri_form.html', action='add')

@app.route('/santri/edit/<int:id>', methods=['GET', 'POST'])
def santri_edit(id):
    santri = Santri.query.get_or_404(id)
    
    if request.method == 'POST':
        santri.nama = request.form['nama']
        santri.nis = request.form['nis']
        santri.kelas = request.form['kelas']
        db.session.commit()
        flash('Data santri berhasil diupdate!', 'success')
        return redirect(url_for('santri_list'))
    
    return render_template('santri_form.html', action='edit', santri=santri)

@app.route('/santri/delete/<int:id>')
def santri_delete(id):
    santri = Santri.query.get_or_404(id)
    db.session.delete(santri)
    db.session.commit()
    flash('Santri berhasil dihapus!', 'success')
    return redirect(url_for('santri_list'))

# Absensi
@app.route('/absensi')
def absensi_list():
    tanggal = request.args.get('tanggal', date.today().strftime('%Y-%m-%d'))
    tanggal_obj = datetime.strptime(tanggal, '%Y-%m-%d').date()
    
    absensi = Absensi.query.filter_by(tanggal=tanggal_obj).order_by(Absensi.waktu.desc()).all()
    santri = Santri.query.order_by(Santri.nama).all()
    
    return render_template('absensi.html', 
                         absensi=absensi, 
                         santri=santri,
                         tanggal=tanggal)

@app.route('/absensi/add', methods=['POST'])
def absensi_add():
    santri_id = request.form['santri_id']
    status = request.form['status']
    keterangan = request.form.get('keterangan', '')
    tanggal = request.form.get('tanggal', date.today().strftime('%Y-%m-%d'))
    
    tanggal_obj = datetime.strptime(tanggal, '%Y-%m-%d').date()
    
    # Cek duplikat absen di hari yang sama
    existing = Absensi.query.filter_by(
        santri_id=santri_id, 
        tanggal=tanggal_obj
    ).first()
    
    if existing:
        flash('Santri sudah absen hari ini!', 'warning')
    else:
        absensi = Absensi(
            santri_id=santri_id,
            tanggal=tanggal_obj,
            waktu=datetime.now().time(),
            status=status,
            keterangan=keterangan
        )
        db.session.add(absensi)
        db.session.commit()
        flash('Absensi berhasil dicatat!', 'success')
    
    return redirect(url_for('absensi_list', tanggal=tanggal))

@app.route('/absensi/delete/<int:id>')
def absensi_delete(id):
    absensi = Absensi.query.get_or_404(id)
    tanggal = absensi.tanggal.strftime('%Y-%m-%d')
    db.session.delete(absensi)
    db.session.commit()
    flash('Absensi berhasil dihapus!', 'success')
    return redirect(url_for('absensi_list', tanggal=tanggal))


# Laporan
@app.route('/laporan')
def laporan():
    bulan_input = request.args.get('bulan', date.today().strftime('%Y-%m'))

    # Parse bulan (contoh: "2026-01" -> tahun=2026, bln=1)
    try:
        tahun, bln = map(int, bulan_input.split('-'))
    except ValueError:
        tahun, bln = date.today().year, date.today().month

    # Ambil semua santri
    santri = Santri.query.order_by(Santri.nama).all()

    laporan_data = []
    for s in santri:
        # Fungsi pembantu untuk menghitung status (agar kode lebih bersih)
        def count_status(status_name):
            return Absensi.query.filter(
                Absensi.santri_id == s.id,
                extract('year', Absensi.tanggal) == tahun,
                extract('month', Absensi.tanggal) == bln,
                Absensi.status == status_name
            ).count()

        hadir = count_status('Hadir')
        izin = count_status('Izin')
        sakit = count_status('Sakit')
        alpha = count_status('Alpha')

        laporan_data.append({
            'santri': s,
            'hadir': hadir,
            'izin': izin,
            'sakit': sakit,
            'alpha': alpha,
            'total': hadir + izin + sakit + alpha
        })

    return render_template('laporan.html',
                           laporan=laporan_data,
                           bulan=bulan_input)

if __name__ == '__main__':
    app.run(debug=True)
