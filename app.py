from flask import Flask, render_template, request, jsonify
from logic import generate_viral_hooks

app = Flask(__name__)

# Route 1: Render the UI (The Page)
@app.route('/')
def index():
    return render_template('index.html')

# Route 2: The API Endpoint (The Logic)
@app.route('/api/generate', methods=['POST'])
def generate():
    data = request.json
    topic = data.get('topic')
    tone = data.get('tone')
    print(f"Received topic: {topic}, tone: {tone}")
    
    if not topic:
        return jsonify({"error": "Topic is required"}), 400
        
    # Call the AI Logic
    hooks = generate_viral_hooks(topic, tone)
    
    # Return JSON instead of HTML
    return jsonify(hooks)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)