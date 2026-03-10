from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/query", methods=["POST"])
def query():
    data = request.get_json() or {}
    q = data.get("query", "")
    return jsonify({"query": q, "answer": "test response"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
