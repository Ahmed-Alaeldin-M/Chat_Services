from BackEnd.Chat_backend.main_chat import Chat
from flask import Flask, jsonify, request
from flask_cors import CORS, cross_origin
from imports import *
from Models import User
from .SignUp import CreateUser,FindUser
app = Flask(__name__)
CORS(app)


user_chats = {}
@app.route('/SignUp',methods=['post'])
def signup():
    data = request.get_json()
    print(f"Data {data}")
    user = User(**data)
    try:
        res = CreateUser(user.Name,user.Email,user.Password,user.Balance)
        return jsonify(res),200
    except Exception as e:
        print(f"Error {e}")
        return jsonify({"success": False, "ID": None, "Message": f"Something went wrong {e}"}), 500
@app.route('/SignIn',methods=['post'])
def signin():
    data = request.get_json()
    print(f"Data {data}")
    email = data.get("Email")
    password = data.get("Password")
    if not email or not password:
        return jsonify({"success": False, "ID": None, "Message": f"Plase send the Email and the password"}), 500
    try:
        res = FindUser(email,password)
        return jsonify(res),200
    except Exception as e:
        print(f"Error {e}")
        return jsonify({"success": False, "ID": None, "Message": f"Something went wrong {e}"}), 500
@app.route('/ChatAPI', methods=['POST'])
@cross_origin(origin='*')
def mainEndpoint():
    try:
        data = request.get_json()
        print("📩 Incoming request:", data)

        userid = data.get('userid',None)
        usermsg = data.get('msg')
        first = data.get('firstmessage', False)

        if not userid:
            return jsonify({"success": False, "error": "Missing userid"}), 400
        if not usermsg:
            return jsonify({"success": False, "error": "Missing msg"}), 400

        # initialize chat if first message OR no session exists
        if first or userid not in user_chats:
            user_chats[userid] = Chat(userid)
            print(f"✨ New chat session started for {userid}")

        # get the right chat instance
        chat = user_chats[userid]

        # process message
        response = chat.ChatBot(usermsg)

        result = {"success": True, "reply": response}
        print("📤 Response:", result)
        return jsonify(result), 200
    except Exception as e:
        print(f"Error {e}")
        return jsonify({"success": False, "reply": f"Something went wrong {e}"}), 500



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
