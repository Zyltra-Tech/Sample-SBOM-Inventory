# app.py
from flask import Flask, jsonify
from marshmallow import Schema, fields

app = Flask(__name__)

class UserSchema(Schema):
    name = fields.Str(required=True)
    email = fields.Email(required=True)

@app.route("/")
def index():
    schema = UserSchema()
    return jsonify({"service": "pipenv-sample", "status": "active"})

if __name__ == "__main__":
    app.run()
