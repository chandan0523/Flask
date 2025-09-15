# import os
# from flask import Flask

# app = Flask(__name__)

# @app.route('/')
# def hello_world():
#     return '<h1>Hello from Flask on Replit!</h1><p>Your Jovian website is now running!</p>'

# @app.route('/health')
# def health_check():
#     return {'status': 'healthy', 'message': 'Flask app is running'}

# if __name__ == '__main__':
#     # Configure for Replit environment - use 0.0.0.0 to allow all hosts
#     # Make debug and port configurable via environment variables
#     debug_mode = os.getenv('FLASK_DEBUG') == '1'
#     port = int(os.getenv('PORT', 5000))
#     app.run(host='0.0.0.0', port=port, debug=debug_mode)

from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
