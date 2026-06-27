from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "super_secret_key_for_hospital" # સેસન સિક્યોરિટી માટે

# ડેટાબેઝ અને ટેબલ ઓટોમેટિક બનાવવા માટેનું નવું ફંક્શન
def init_db():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    
    # ૧. ડૉક્ટર્સ ટેબલ
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS doctors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            specialization TEXT NOT NULL
        )
    ''')
    
    # ૨. દર્દીઓ ટેબલ
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            disease TEXT NOT NULL
        )
    ''')
    
    # ૩. એપોઇન્ટમેન્ટ્સ ટેબલ
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doctor_id INTEGER,
            patient_name TEXT NOT NULL,
            date TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

# એપ્લિકેશન ચાલુ થાય એટલે તરત જ ટેબલ બની જશે
init_db()

# લોગીન ચેક કરવા માટેનું પેજ
@app.route('/')
def home():
    if 'logged_in' in session:
        return redirect('/dashboard')
    return render_template('login.html')

# લોગિન પ્રોસેસ સબમિટ કરવા માટે
@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    if username == 'admin' and password == 'admin123':
        session['logged_in'] = True
        session['username'] = username
        return redirect('/dashboard')
    else:
        return render_template('login.html', error="ખોટો યુઝરનેમ અથવા પાસવર્ડ!")

# ડેશબોર્ડ પેજ માટેની રાઉટ
@app.route('/dashboard')
def dashboard():
    if not session.get('logged_in'):
        return redirect('/')
        
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    # ૧. ડેટાબેઝમાંથી ડૉક્ટર્સની સંખ્યા ગણવી
    cursor.execute("SELECT COUNT(*) FROM doctors")
    total_doctors = cursor.fetchone()[0]
        
    # ૨. ડેટાબેઝમાંથી દર્દીઓની સંખ્યા ગણવી
    cursor.execute("SELECT COUNT(*) FROM patients")
    total_patients = cursor.fetchone()[0]

    # ૩. ડેટાબેઝમાંથી એપોઇન્ટમેન્ટ્સની સંખ્યા ગણવી
    cursor.execute("SELECT COUNT(*) FROM appointments")
    total_appointments = cursor.fetchone()[0]
    
    conn.close()
    
    # HTML માં આપણે જે નામ રાખ્યા છે (doctors_count, appointments_count, patients_count) તે જ અહીંથી મોકલીએ છીએ
    return render_template('dashboard.html', 
                           doctors_count=total_doctors,
                           patients_count=total_patients,
                           appointments_count=total_appointments)

# નવો ડૉક્ટર ઉમેરવા માટે
@app.route('/save-doctor', methods=['POST']) # HTML ના ફોર્મમાં /save-doctor રાખ્યું છે એટલે અહીં પણ તે જ કર્યું
def save_doctor():
    if not session.get('logged_in'):
        return redirect('/')
        
    doc_name = request.form.get('doctor_name')
    spec = request.form.get('specialization')
    
    if doc_name and spec:
        conn = sqlite3.connect("hospital.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO doctors (name, specialization) VALUES (?, ?)", (doc_name, spec))
        conn.commit()
        conn.close()
    
    return redirect('/doctors')


# ૬. નવો દર્દી સેવ કરવા માટેનો રાઉટ
@app.route('/save-patient', methods=['POST'])
def save_patient():
    if not session.get('logged_in'):
        return redirect('/')
        
    pat_name = request.form.get('patient_name')
    disease = request.form.get('disease')
    
    if pat_name and disease:
        conn = sqlite3.connect("hospital.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO patients (name, disease) VALUES (?, ?)", (pat_name, disease))
        conn.commit()
        conn.close()
        
    return redirect('/dashboard')

# લોગઆઉટ
@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    session.pop('username', None)
    return redirect('/')

# patients mate
# ૭. દર્દીઓનું અલગ પેજ જોવા માટેનો રાઉટ
@app.route('/patients')
def patients_page():
    if not session.get('logged_in'):
        return redirect('/')
        
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    
    # ડેટાબેઝમાંથી બધા દર્દીઓનો ડેટા લાવવો
    cursor.execute("SELECT * FROM patients")
    patients_list = cursor.fetchall()
    conn.close()
    
    return render_template('patients.html', patients=patients_list)
# end for patints link click

# ૮. ડૉક્ટર્સનું અલગ પેજ અને લિસ્ટ જોવા માટેનો રાઉટ
@app.route('/doctors')
def doctors_page():
    if not session.get('logged_in'):
        return redirect('/')
        
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    
    # ડેટાબેઝમાંથી બધા ડૉક્ટર્સનો ડેટા લાવવો
    cursor.execute("SELECT * FROM doctors")
    doctors_list = cursor.fetchall()
    conn.close()
    
    return render_template('doctors.html', doctors=doctors_list)

if __name__ == '__main__':
    app.run(debug=True)