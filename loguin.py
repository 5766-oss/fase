import sqlite3
import hashlib

db = sqlite3.connect("users.db")
db.execute("CREATE TABLE IF NOT EXISTS users (user TEXT, password TEXT)")
db.commit()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register():
    user = input("Utilizador: ")
    password = input("Password: ")

    if user == "" or password == "":
        print("Erro")
        return

    password = hash_password(password)

    db.execute(
        "INSERT INTO users VALUES (?, ?)",
        (user, password)
    )
    db.commit()
    print("Registo feito")

def login():
    user = input("Utilizador: ")
    password = input("Password: ")

    password = hash_password(password)

    result = db.execute(
        "SELECT password FROM users WHERE user = ?",
        (user,)
    ).fetchone()

    if result and result[0] == password:
        print("Login correto")
    else:
        print("Erro")

while True:
    print("1 - Registar")
    print("2 - Login")
    print("3 - Sair")
    op = input("> ")

    if op == "1":
        register()
    elif op == "2":
        login()
    elif op == "3":
        break