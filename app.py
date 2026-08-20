from flask import Flask, render_template

# Initialize the Flask application
app = Flask(__name__)

# Route for the Home page
@app.route("/")
def home():
    # Example dynamic data passed to the front-end template
    user_info = {"username": "Developer", "role": "Administrator"}
    tech_stack = ["Flask", "Python", "Jinja2", "HTML/CSS"]
    
    return render_template("index.html", user=user_info, tools=tech_stack)

# Run the app locally if this script is executed directly
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
