from flask import Flask, request, session, Response, render_template_string
from flask_session import Session
from caesar import rotate_string

app = Flask(__name__)

# --- Konfigurasi Sesi ---
app.config["SECRET_KEY"] = "gantilah-ini-dengan-string-rahasia-yang-sangat-panjang-dan-acak"
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)
# --- Akhir Konfigurasi Sesi ---

# --- Template HTML ---
login_form = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jio Secure Text Shifter - Login</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: #333; min-height: 100vh; display: flex; justify-content: center; align-items: center; padding: 20px; }
        .container { background-color: #fff; border-radius: 10px; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2); width: 100%; max-width: 400px; padding: 30px; }
        h1 { text-align: center; color: #4a5568; margin-bottom: 20px; font-size: 1.8em; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; color: #4a5568; }
        input[type="text"], input[type="password"] { width: 100%; padding: 10px; border: 2px solid #e2e8f0; border-radius: 5px; font-size: 1em; transition: border-color 0.3s ease; }
        input[type="text"]:focus, input[type="password"]:focus { outline: none; border-color: #667eea; }
        input[type="submit"] { width: 100%; padding: 12px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: none; border-radius: 5px; font-size: 1.1em; font-weight: bold; cursor: pointer; transition: opacity 0.3s ease; }
        input[type="submit"]:hover { opacity: 0.9; }
        .error-message { color: #e53e3e; background-color: #fed7d7; padding: 10px; border-radius: 5px; margin-top: 10px; text-align: center; border: 1px solid #fc8181; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Login to Jio Secure Text Shifter</h1>
        <form method="post">
            <div class="form-group">
                <label for="username">Username:</label>
                <input type="text" id="username" name="username" required>
            </div>
            <div class="form-group">
                <label for="password">Password:</label>
                <input type="password" id="password" name="password" required>
            </div>
            <input type="submit" value="Login">
        </form>
        <p style="text-align: center; margin-top: 15px;"><a href="/" style="color: #667eea;">Back to Home</a></p>
    </div>
</body>
</html>
'''

main_form = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jio Secure Text Shifter</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: #333; min-height: 100vh; display: flex; justify-content: center; align-items: center; padding: 20px; }
        .container { background-color: #fff; border-radius: 10px; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2); width: 100%; max-width: 500px; padding: 30px; }
        h1 { text-align: center; color: #4a5568; margin-bottom: 20px; font-size: 1.8em; }
        .user-info { text-align: center; margin-bottom: 10px; color: #718096; font-style: italic; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; color: #4a5568; }
        input[type="text"], input[type="checkbox"] { padding: 10px; border: 2px solid #e2e8f0; border-radius: 5px; font-size: 1em; transition: border-color 0.3s ease; }
        input[type="text"] { width: calc(100% - 120px); }
        input[type="checkbox"] { margin-right: 5px; }
        textarea { width: 100%; height: 150px; padding: 10px; border: 2px solid #e2e8f0; border-radius: 5px; font-family: inherit; font-size: 1em; resize: vertical; transition: border-color 0.3s ease; }
        textarea:focus, input[type="text"]:focus { outline: none; border-color: #667eea; }
        .button-group { display: flex; gap: 10px; }
        .button-group input[type="submit"], .button-group a { flex: 1; }
        input[type="submit"] { padding: 12px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: none; border-radius: 5px; font-size: 1.1em; font-weight: bold; cursor: pointer; transition: opacity 0.3s ease; }
        input[type="submit"]:hover { opacity: 0.9; }
        a { display: block; text-align: center; padding: 12px; background: linear-gradient(135deg, #a0aec0 0%, #718096 100%); color: white; border-radius: 5px; text-decoration: none; font-size: 1.1em; font-weight: bold; transition: opacity 0.3s ease; }
        a:hover { opacity: 0.9; }
        .error-message { color: #e53e3e; background-color: #fed7d7; padding: 10px; border-radius: 5px; margin-top: 10px; text-align: center; border: 1px solid #fc8181; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Jio Secure Text Shifter</h1>
        <div class="user-info">Logged in as: {{ username }}</div>
        <form method="post">
            <div class="form-group">
                <label for="rot">Rotate by:</label>
                <input type="text" id="rot" name="rot" value="{{ rot }}" placeholder="e.g., 3 or -3">
                <input type="checkbox" id="decrypt" name="decrypt"> <label for="decrypt" style="display: inline;">Decrypt?</label>
            </div>
            <div class="form-group">
                <label for="text">Enter your text:</label>
                <textarea id="text" name="text" placeholder="Type or paste your message here...">{{ text }}</textarea>
            </div>
            <div class="button-group">
                <input type="submit" value="Encrypt / Decrypt">
                <a href="/export?text={{ text }}">Download Result</a>
            </div>
        </form>
        {% if error %}
            <div class="error-message">{{ error }}</div>
        {% endif %}
        <p style="text-align: center; margin-top: 15px;"><a href="/logout" style="color: #e53e3e;">Logout</a></p>
    </div>
</body>
</html>
'''
# --- Akhir Template HTML ---

# --- Route untuk Login ---
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # Simulasi login sederhana: hanya cek username tidak kosong
        if username and len(username.strip()) > 0:
            session["user"] = username
            return redirect("/") # Alihkan ke halaman utama setelah login
        else:
            return render_template_string(login_form) + '<div class="error-message">Username is required.</div>'

    return render_template_string(login_form)

# --- Route untuk Logout ---
@app.route("/logout")
def logout():
    session.pop("user", None)
    return "Logged out. <a href='/'>Back to Home</a> | <a href='/login'>Login Again</a>"

# --- Route Utama (Index) ---
@app.route("/", methods=["GET", "POST"])
def index():
    # Cek apakah pengguna sudah login
    if "user" not in session:
        # Jika belum login, arahkan ke halaman login
        return redirect("/login")

    username = session["user"]
    original_text = ""
    rot_value = "0" # Default nilai rotasi
    error_html = ""

    # Proses form jika metode adalah POST
    if request.method == 'POST':
        try:
            rot_input = request.form.get('rot', '0')
            rot_value = rot_input
            original_text = request.form.get('text', '')
            decrypt_flag = request.form.get('decrypt', False) # Cek checkbox

            rot = int(rot_input)
            if decrypt_flag:
                rot = -rot

            processed_text = rotate_string(original_text, rot)

            # Logging
            with open("log.txt", "a", encoding="utf-8") as log_file:
                log_file.write(f"User: {username}, Original: '{original_text}', Rot: {rot_input}, Decrypted: {bool(decrypt_flag)}, Result: '{processed_text}'\n")

            # Gunakan hasil sebagai teks untuk ditampilkan
            original_text = processed_text

        except ValueError:
            error_html = "Invalid rotation value! Please enter a number."

    # Render template dengan data yang benar
    return render_template_string(main_form, text=original_text, rot=rot_value, error=error_html, username=username)

# --- Route untuk Ekspor ---
@app.route("/export")
def export():
    if "user" not in session:
        return "Access denied. Please login first. <a href='/login'>Login</a>", 403

    text_to_export = request.args.get('text', '')
    if not text_to_export:
        return "No text to export.", 400

    return Response(
        text_to_export,
        mimetype="text/plain",
        headers={"Content-disposition": "attachment; filename=encrypted_result.txt"}
    )

# --- Import redirect untuk alihkan halaman ---
from flask import redirect

# --- Route untuk Halaman Awal (Sebelum Login) ---
@app.route("/home")
def home():
    if "user" in session:
        return redirect("/")
    return render_template_string(login_form)

if __name__ == "__main__":
    app.run(debug=True)