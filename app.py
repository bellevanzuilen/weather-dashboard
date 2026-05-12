from flask import Flask, request, render_template
from weather import get_weather

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/weather")
def weather():
    data = []
    cities = [
        request.args.get("city1"),
        request.args.get("city2"),
        request.args.get("city3")
    ]
    cities = [c for c in cities if c]
    for city in cities:
        result = get_weather(city)
    if result:
        data.append(result)

    return render_template("index.html", data=data, searched=True)

if __name__ == "__main__":
    app.run(debug=True)