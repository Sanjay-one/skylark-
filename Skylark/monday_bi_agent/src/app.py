from flask import Flask, request, jsonify
try:
    from .monday_client import MondayClient
    from .agent import BITextAgent
except ImportError:
    from monday_client import MondayClient
    from agent import BITextAgent
import os
import sys
import traceback

app = Flask(__name__)
print(f"App created: {app}", file=sys.stderr)

# initialize monday client if token available
monday_client = None
agent = None

def init_agent():
    global agent, monday_client
    try:
        monday_client = MondayClient()
    except Exception as e:
        print(f"Warning: could not create Monday client ({e}); using CSV fallback", file=sys.stderr)
        monday_client = None
    
    try:
        agent = BITextAgent(monday_client)
        print("Agent initialized successfully", file=sys.stderr)
    except Exception as e:
        print(f"ERROR initializing agent: {e}", file=sys.stderr)
        traceback.print_exc()
        raise

# Initialize agent when module is imported
init_agent()

print("Defining routes...", file=sys.stderr)

@app.route("/query", methods=["POST"])
def query():
    print("Query route called", file=sys.stderr)
    try:
        data = request.get_json() or {}
        q = data.get("query", "")
        if not q:
            return jsonify({"error": "query field required"}), 400
        answer = agent.answer(q)
        return jsonify({"query": q, "answer": answer})
    except Exception as e:
        return jsonify({"error": str(e), "traceback": traceback.format_exc()}), 500

@app.route("/", methods=["GET"])
def index():
    print("Index route called!", file=sys.stderr, flush=True)
    return jsonify({"status": "Monday.com BI Agent is running", "endpoint": "/query (POST)"})

print(f"Routes registered: {len(app.url_map._rules)}", file=sys.stderr)
for rule in app.url_map._rules:
    print(f"Route: {rule}", file=sys.stderr)

if __name__ == "__main__":
    print("Starting server from app.py...", file=sys.stderr, flush=True)
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True, use_reloader=False)