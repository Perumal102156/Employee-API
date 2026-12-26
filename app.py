from flask import Flask, jsonify

app = Flask(__name__)

employees = [
    {"id": 1, "name": "Arun", "role": "Linux Admin"},
    {"id": 2, "name": "Priya", "role": "DevOps Engineer"}
]

@app.route("/")
def home():
    return jsonify({
        "application": "Employee API",
        "status": "Running"
    })

@app.route("/employees")
def get_employees():
    return jsonify(employees)

@app.route("/health")
def health():
    return jsonify({"status": "Healthy"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)