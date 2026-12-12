from flask import Flask, render_template, request, jsonify
import random
app = Flask(__name__)
def generate_content(topic):
    topic = topic.lower()
    if "fitness" in topic:
        caption = "🔥 No excuses! Your fitness journey starts TODAY! 💪"
    elif "food" in topic:
        caption = "🍕 Craving food? You deserve the best! 😋"
    elif "business" in topic:
        caption = "💼 Your business empire starts with ONE step! 🚀"
    else:
        caption = f"✨ {topic} is trending! This is your moment! 🔥"
    hashtags = "#viral #trending #fyp #explore #motivation #success"
    ideas = [f"Top 5 {topic} mistakes", f"How I started {topic}", f"3 {topic} secrets"]
    return {"caption": caption, "hashtags": hashtags, "ideas": ideas}
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/generate', methods=['POST'])
def gen():
    data = request.json
    return jsonify(generate_content(data.get('topic','Fitness')))
if __name__ == '__main__':
    app.run(debug=True)
