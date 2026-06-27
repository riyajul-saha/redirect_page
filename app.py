from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

# Serve static files (logo, favicon) from the project root
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))


@app.route('/')
def redirect_page():
    return render_template('redirect.html')


@app.route('/favicon.ico')
def favicon():
    return send_from_directory(PROJECT_ROOT, 'favicon.ico', mimetype='image/x-icon')


@app.route('/logo.png')
def logo():
    return send_from_directory(PROJECT_ROOT, 'logo.png', mimetype='image/png')


# Catch all other routes and redirect them to the main page
@app.route('/<path:path>')
def catch_all(path):
    return render_template('redirect.html')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
