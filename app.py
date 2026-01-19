from flask import Flask, request, jsonify, render_template
from logic import generate_plan

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Handle financial plan generation
@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()

    print("🔍 Received request:")
    print(data)

    try:
        # Extract fields
        age = data.get("age")
        work_type = data.get("work_type")
        currency = data.get("currency")
        income = data.get("income")
        risk = data.get("risk")
        goals = data.get("goals", [])

        # Generate plan
        plan = generate_plan(age, work_type, currency, income, risk, goals)

        print("✅ Plan generated successfully.")
        return jsonify({"plan": plan})

    except Exception as e:
        print("❌ Error during plan generation:", str(e))
        return jsonify({
            "plan": "<p style='color:red;'>Server error: Could not generate plan.</p>"
        }), 500


if __name__ == "__main__":
    print("🚀 Personalized Financial Planner running at http://127.0.0.1:5000")
    app.run(debug=True)
