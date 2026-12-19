from flask import Flask, render_template, request
from html import escape

app = Flask(__name__)

# INTENTIONALLY VULNERABLE — EDUCATIONAL LOCAL DEMO ONLY
# The vulnerability exists here: user input is inserted directly into the HTML response.
# Direct HTML insertion is unsafe because the browser may interpret input as markup or script.
# This demo intentionally shows the risk in a local-only learning environment.


@app.route("/")
def index():
    """Landing page with navigation to the vulnerable and secure demos."""
    name = request.args.get("name", "")
    if name:
        return render_template("vulnerable.html", name=name)
    return render_template("index.html")


@app.route("/vulnerable")
def vulnerable():
    """Vulnerable route: user input is rendered without escaping."""
    name = request.args.get("name", "")
    return render_template("vulnerable.html", name=name)


@app.route("/secure")
def secure():
    """Secured route: user input is escaped before being placed into the page."""
    name = request.args.get("name", "")

    # SECURED VERSION — OUTPUT ENCODING APPLIED
    # html.escape() converts special characters such as <, >, &, and quotes into safe HTML entities.
    # This prevents the browser from interpreting the input as HTML or JavaScript.
    safe_name = escape(name, quote=True)

    return render_template("secure.html", name=safe_name)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
