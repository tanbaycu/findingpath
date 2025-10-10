from flask import Flask, request, redirect, url_for, render_template
from user_agents import parse as parse_ua


app = Flask(__name__, template_folder="templates")


def _should_use_mobile_template(user_agent_string: str) -> bool:
    user_agent = parse_ua(user_agent_string or "")
    return bool(user_agent.is_mobile or user_agent.is_tablet)


@app.route("/")
def root():
   
    use_mobile = _should_use_mobile_template(request.headers.get("User-Agent", ""))
    target_endpoint = "mobile_html" if use_mobile else "index_html"
    return redirect(url_for(target_endpoint), code=302)


@app.route("/index.html")
def index_html():
    
    return render_template("index.html")


@app.route("/mobile.html")
def mobile_html():
    
    return render_template("mobile.html")



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)


