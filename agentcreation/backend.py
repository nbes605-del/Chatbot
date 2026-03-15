from flask import Flask, request, jsonify 
from flask_cors import CORS # Essential for frontend connection
from google import genai 
import os 
app = Flask(__name__)
CORS(app) 
Client= genai.Client(api_key="AIzaSyC6ZeGpyeJY2kkNWL7IaQx5RYQudaMSu5Q") @app.route('/chat', methods=['POST']) 
def chat():
    user_message = request.json.get('message') # Send to Gemini
    response = client.models.generate_content( model="gemini-2.0-flash", contents=user_message ) 
    return jsonify({"reply": response.text}) 
    if __name__ == '__main__':
        app.run(port=5000)