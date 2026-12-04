from API_calls import device_info
from dotenv import load_dotenv
from os import getenv
from flask import Flask

app = Flask(__name__, template_folder='templates')

load_dotenv()

new_device = device_info.Device(
                    dev_id = getenv('DEV_ID'),
                    address = getenv('ADDRESS'),
                    local_key = getenv('LOCAL_KEY'),
                    version = 3.5,
                )


@app.route("/")
def hello_world():
    return f"<p>{new_device}</p>"


if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
