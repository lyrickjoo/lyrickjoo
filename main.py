from flask import Flask, request
from caesar import rotate_string

app = Flask(__name__)

form = '''
<!doctype html>
<html>
<head><title>Jio Secure Text Shifter</title></head>
<body>
<form method="post">
    <label>Rotate by: <input type="text" name="rot" value="0"></label>
    <textarea name="text">{0}</textarea>
    <input type="submit">
</form>
</body>
</html>
'''

@app.route("/")
def index():
    return form.format("")

@app.route("/", methods=['POST'])
def encrypt():
    try:
        rot = int(request.form['rot'])
        text = request.form['text']
        encrypted = rotate_string(text, rot)
        return form.format(encrypted)
    except ValueError:
        return form.format("Invalid rotation value! Please enter a number.")

if __name__ == "__Jio Secure Text Shifter__":
    app.run(debug=True)