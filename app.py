from flask import Flask, jsonify

app = Flask(__name__)

@app.get('/jobs')
def jobs():
    return jsonify([
        {"title": "SRE Intern"},
        {"title": "DevOps Junior"},
        {"title": "Cloud Support Engineer"},
        {"title": "Linux System Administrator"},
        {"title": "Network Operations Intern"}
    ])

if __name__ == "__main__":
    app.run(port=5000)
