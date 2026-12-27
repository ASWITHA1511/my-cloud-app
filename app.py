from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """<!doctype html>
<title>My Cloud App</title>
<h1>Welcome to My Cloud App</h1>
<form method="post">
  <input name="name" placeholder="Enter your name" required>
  <button>Submit</button>
</form>
{% if name %}<h2>Hello, {{ name }}!</h2>{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    name = request.form.get("name", "").strip()
    return render_template_string(PAGE, name=name)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
