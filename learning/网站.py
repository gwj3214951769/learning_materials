from flask import Flask

app = Flask(__name__)

@app.route('/index')
def index():
    import json
    info = {"code": 1000, "message": "成功", "num": [11, 22, 33]}
    return json.dumps(info, ensure_ascii=False)



if __name__ == '__main__':
    app.run()