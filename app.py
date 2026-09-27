from flask import Flask, request, jsonify, send_from_directory
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
AGENT = ROOT / 'agent.py'

app = Flask(__name__, static_folder=str(ROOT), template_folder=str(ROOT))


def query_agent(question: str) -> str:
    # call the local agent script and return its output
    try:
        completed = subprocess.run([sys.executable, str(AGENT), question], capture_output=True, text=True, check=True)
        return completed.stdout.strip()
    except subprocess.CalledProcessError as e:
        return f"Agent error: {e.stderr.strip() or e}\n"


@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json(force=True)
    q = data.get('question', '')
    if not q:
        return jsonify({'error': 'empty question'}), 400
    resp = query_agent(q)
    return jsonify({'answer': resp})


@app.route('/')
def index():
    return send_from_directory(str(ROOT), 'index.html')


@app.route('/<path:path>')
def static_proxy(path):
    return send_from_directory(str(ROOT), path)


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
