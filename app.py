from flask import Flask, request, redirect, render_template
import random, string

app = Flask(__name__)


url_mapping = {}

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/shorten', methods=['POST'])
def shorten_url():
    original_url = request.form['url']
    short_code = generate_short_code()
    url_mapping[short_code] = original_url
    return render_template('index.html', short_url=request.host_url + short_code)

@app.route('/<short_code>')
def redirect_to_url(short_code):
    original_url = url_mapping.get(short_code)
    if original_url:
        return redirect(original_url)
    return "Invalid Short URL!", 404

if __name__ == '__main__':
    app.run(debug=True)
