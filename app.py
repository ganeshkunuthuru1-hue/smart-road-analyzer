from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

def analyze_road(image_name: str):
    # Mock analysis logic (replace with ML model later)
    score = random.randint(40, 100)
    condition = "Good" if score > 75 else "Moderate" if score > 55 else "Poor"
    return {"score": score, "condition": condition}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    image = data.get("image", "road.jpg")
    result = analyze_road(image)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
