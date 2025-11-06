from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Replace with your OpenWeatherMap key
API_KEY = "88c6a13195ad6d988c0af56b81c7f070"


@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    error_message = None

    if request.method == "POST":
        city = request.form["city"]
        try:
            current_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"

            current_res = requests.get(current_url).json()

            # ✅ Check if API returned an error
            if current_res.get("cod") != 200:
                error_message = current_res.get(
                    "message", "City not found or invalid API key.")
            else:
                weather_data = {
                    "city": current_res.get("name", "Unknown"),
                    "temperature": current_res["main"]["temp"],
                    "description": current_res["weather"][0]["description"],
                    "icon": current_res["weather"][0]["icon"],
                }

                forecast_res = requests.get(forecast_url).json()
                weather_data["forecast"] = [
                    {
                        "dt_txt": item["dt_txt"],
                        "temp": item["main"]["temp"],
                        "description": item["weather"][0]["description"]
                    }
                    for item in forecast_res["list"][:5]
                ]
        except Exception as e:
            error_message = str(e)

    return render_template("index.html", weather=weather_data, error=error_message)


if __name__ == "__main__":
    app.run(debug=True)
