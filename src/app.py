from flask import Flask, jsonify
import datetime
import socket


app = Flask(__name__)
@app.route('/api/v1/hostname')
def hostname():
    return jsonify ({
        'hostname': socket.gethostname(),
        'current_datetime' : datetime.datetime.now()
    })

@app.route('/api/v1/details')

def details():
     return {
        "status": "success",
        "message": "Hello, JSON!",
        "data": [1, 2, 3]
    }

@app.route('/api/v1/healthz')

def healthz():
     return jsonify({
        'status': 'up'
    }), 200

if __name__ == '__main__':

    app.run(host="0.0.0.0")
