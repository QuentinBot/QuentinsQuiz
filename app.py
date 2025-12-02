"""Small entrypoint to run the geogame Flask app."""
from geogame import create_app


app = create_app()


if __name__ == "__main__":
    # host='0.0.0.0' so phones on same Wi-Fi can join via your IP
    app.run(debug=True, host="0.0.0.0", port=5000)
