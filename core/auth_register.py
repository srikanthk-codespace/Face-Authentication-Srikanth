import pickle
import hashlib


def register_user(username, password):
    hashed = hashlib.sha256(password.encode()).hexdigest()

    try:
        with open("users.pkl", "rb") as f:
            users = pickle.load(f)
    except:
        users = {}

    users[username] = hashed

    with open("users.pkl", "wb") as f:
        pickle.dump(users, f)
