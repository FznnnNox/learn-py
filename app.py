from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    nama = request.form['nama']
    kota = request.form['kota']
    gabung = f"{nama} {kota}"
    return render_template('result.html', gabung=gabung)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
