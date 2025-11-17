from flask import Flask, request, render_template, flash, send_file, redirect, url_for, flash, session, jsonify
import mysql.connector
import pickle
import pandas as pd
from openpyxl import Workbook
from io import BytesIO
from reportlab.lib.pagesizes import landscape, letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecret'

model = pickle.load(open('model.pkl', 'rb'))

# Koneksi database
db_connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="kidney-kkn"
)
db_cursor = db_connection.cursor(dictionary=True)

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = -1
    if request.method == 'POST':
        # Ambil semua fitur dari form
        age = int(request.form.get('age'))
        bp = int(request.form.get('bp'))
        sg = int(request.form.get('sg'))
        al = int(request.form.get('al'))
        su = int(request.form.get('su'))
        rbc = int(request.form.get('rbc'))
        pc = int(request.form.get('pc'))
        pcc = int(request.form.get('pcc'))
        ba = int(request.form.get('ba'))
        bgr = int(request.form.get('bgr'))
        bu = int(request.form.get('bu'))
        sc = int(request.form.get('sc'))
        sod = int(request.form.get('sod'))
        pot = int(request.form.get('pot'))
        hemo = int(request.form.get('hemo'))
        pvc = int(request.form.get('pvc'))
        wbcc = int(request.form.get('wbcc'))
        rbcc = int(request.form.get('rbcc'))
        htn = int(request.form.get('htn'))
        dm = int(request.form.get('dm'))
        cad = int(request.form.get('cad'))
        appet = int(request.form.get('appet'))
        pe = int(request.form.get('pe'))
        ane = int(request.form.get('ane'))

        # Buat dataframe untuk prediksi (harus sesuai urutan fitur yang dipakai model)
        input_features = pd.DataFrame([[ age, bp, sg, al, su, rbc, pc, pcc, ba, bgr, bu, sc, sod, pot, hemo, pvc, wbcc, rbcc, htn, dm, cad, appet, pe, ane]],
                                      columns=['age', 'bp', 'sg', 'al', 'su', 'rbc', 'pc', 'pcc', 'ba',
                                               'bgr', 'bu', 'sc', 'sod', 'pot', 'hemo', 'pcv',
                                               'wbcc', 'rbcc', 'htn', 'dm', 'cad', 'appet', 'pe', 'ane'])

        # Prediksi
        prediction = model.predict(input_features)
        prediction = int(prediction[0])

        # Simpan ke database
        insert_query = """
            INSERT INTO dataset (
               age, bp, sg, al, su, rbc, pc, pcc, ba, bgr, bu, sc, sod, pot,
    hemo, pvc, wbcc, rbcc, htn, dm, cad, appet, pe, ane, class
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        data_tuple = (age, bp, sg, al, su, rbc, pc, pcc, ba,
                      bgr, bu, sc, sod, pot, hemo, pvc, wbcc, rbcc,
                      htn, dm, cad, appet, pe, ane, prediction)

        db_cursor.execute(insert_query, data_tuple)
        db_connection.commit()

    return render_template('index.html', prediction=prediction)




# # admin
# @app.route('/api/register', methods=['POST'])
# def api_register():
#     data = request.get_json()

#     email = data.get('email')
#     password = data.get('password')
#     confirm_password = data.get('confirm_password')

#     # Cek apakah email atau password kosong
#     if not email or not password or not confirm_password:
#         return jsonify({'message': 'Semua kolom harus diisi.', 'status': 'warning'}), 400

#     # Cek apakah password dan konfirmasi password sama
#     if password != confirm_password:
#         return jsonify({'message': 'Password dan konfirmasi password tidak cocok.', 'status': 'warning'}), 400

#     # Cek apakah email sudah terdaftar
#     db_cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
#     user = db_cursor.fetchone()

#     if user:
#         return jsonify({'message': 'Email sudah terdaftar.', 'status': 'warning'}), 400

#     # Hash password dan simpan ke database
#     hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
#     db_cursor.execute("INSERT INTO users (email, password) VALUES (%s, %s)", (email, hashed_password))
#     db_connection.commit()

#     return jsonify({'message': 'Registrasi berhasil! Silakan login.', 'status': 'success'}), 201

@app.route('/login', methods=['GET', 'POST'])
def login():
    # Pengecekan apakah sudah login
    if 'user_id' in session:
        flash('Anda sudah login.', 'info')
        return redirect(url_for('admin'))

    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        # Cek apakah email atau password kosong
        if not email or not password:
            flash('Email dan password harus diisi.', 'warning')
            return redirect(url_for('login'))

        # Cek apakah user ada di database
        db_cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = db_cursor.fetchone()

        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            return redirect(url_for('admin'))
        else:
            flash('Login gagal. Periksa email dan password Anda.', 'danger')
            return redirect(url_for('login'))

    return render_template('login.html')

@app.route('/logout')
def logout():
    # Hapus sesi user_id
    session.pop('user_id', None)
    flash('Anda telah logout.', 'info')
    return redirect(url_for('login'))

@app.route('/admin')
def admin():
    # Pengecekan apakah sudah login
    if 'user_id' not in session:
        flash('Anda harus login terlebih dahulu.', 'danger')
        return redirect(url_for('login'))

    # Ambil nama pengguna yang sedang login
    db_cursor.execute("SELECT email FROM users WHERE id = %s", (session['user_id'],))
    user = db_cursor.fetchone()
    if user:
        nama_pengguna = user['email']  # Sesuaikan dengan kolom yang sesuai

        # Mengambil data dari tabel predictions dan users
        select_query = """
            SELECT * FROM dataset
        """
        db_cursor.execute(select_query)
        predictions = db_cursor.fetchall()

        total_predictions = len(predictions)
        total_no = sum(1 for prediction in predictions if prediction['class'] == 0)
        total_yes = sum(1 for prediction in predictions if prediction['class'] == 1)

        return render_template('admin.html', nama_pengguna=nama_pengguna, predictions=predictions,total_predictions=total_predictions,
                               total_no=total_no, total_yes=total_yes)
    else:
        flash('Data pengguna tidak ditemukan.', 'danger')
        return redirect(url_for('login'))

@app.route('/report', methods=['GET'])
def report():
    # Ambil semua data CKD dari database
    select_query = "SELECT * FROM dataset"
    db_cursor.execute(select_query)
    data = db_cursor.fetchall()

    # Buat file Excel
    wb = Workbook()
    ws = wb.active
    ws.title = "Data CKD"

    # Header Excel sesuai dataset CKD
    ws.append([
        'Age', 'BP', 'SG', 'AL', 'SU', 'RBC', 'PC', 'PCC', 'BA',
        'BGR', 'BU', 'SC', 'SOD', 'POT', 'HEMO', 'PVC',
        'WBCC', 'RBCC', 'HTN', 'DM', 'CAD', 'APPET', 'PE', 'ANE',
        'CLASS'
    ])

    # Loop data dan masukkan ke Excel
    for row in data:
        ws.append([
            row['age'],
            row['bp'],
            row['sg'],
            row['al'],
            row['su'],
            row['rbc'],
            row['pc'],
            row['pcc'],
            row['ba'],
            row['bgr'],
            row['bu'],
            row['sc'],
            row['sod'],
            row['pot'],
            row['hemo'],
            row['pvc'],
            row['wbcc'],
            row['rbcc'],
            row['htn'],
            row['dm'],
            row['cad'],
            row['appet'],
            row['pe'],
            row['ane'],
            'Normal' if row['class'] == 0 else 'CKD'
        ])

    # Simpan ke buffer memory
    buffer = BytesIO()
    wb.save(buffer)
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name='ckd_dataset_report.xlsx',
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )


if __name__ == '__main__':
    app.run(debug=True)
