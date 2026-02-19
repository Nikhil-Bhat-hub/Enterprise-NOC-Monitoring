import bcrypt
from database import connect

def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())

def verify_password(password, hashed):
    return bcrypt.checkpw(password.encode(), hashed)

def register_user(username, password, role):
    conn = connect()
    c = conn.cursor()
    try:
        hashed = hash_password(password)
        c.execute("INSERT INTO users (username,password,role) VALUES (?,?,?)",
                  (username, hashed, role))
        conn.commit()
    except:
        pass
    conn.close()

def login_user(username, password):
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT password, role FROM users WHERE username=?", (username,))
    result = c.fetchone()
    conn.close()

    if result:
        stored_password, role = result
        if verify_password(password, stored_password):
            return True, role

    return False, None
