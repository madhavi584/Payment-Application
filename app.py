from flask import Flask,render_template,request,redirect,session
import sqlite3
import qrcode
from reportlab.pdfgen import canvas

app = Flask(__name__)
app.secret_key="secret"

def connect_db():
    return sqlite3.connect("database.db")

def generate_qr(amount):

    upi_link=f"upi://pay?pa=test@upi&pn=PaymentApp&am={amount}"

    img=qrcode.make(upi_link)

    path="static/qr.png"

    img.save(path)

    return path


@app.route("/")
def home():
    return redirect("/login")


@app.route("/register",methods=["GET","POST"])
def register():

    if request.method=="POST":

        username=request.form["username"]
        password=request.form["password"]

        conn=connect_db()

        conn.execute("INSERT INTO users VALUES (?,?)",(username,password))

        conn.commit()

        conn.close()

        return redirect("/login")

    return render_template("register.html")


@app.route("/login",methods=["GET","POST"])
def login():

    if request.method=="POST":

        username=request.form["username"]
        password=request.form["password"]

        conn=connect_db()

        user=conn.execute("SELECT * FROM users WHERE username=? AND password=?",(username,password)).fetchone()

        conn.close()

        if user:

            session["user"]=username

            return redirect("/dashboard")

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/payment",methods=["GET","POST"])
def payment():

    if request.method=="POST":

        amount=request.form["amount"]

        method=request.form["method"]

        qr=generate_qr(amount)

        conn=connect_db()

        conn.execute("INSERT INTO payments VALUES (?,?,?)",(session["user"],amount,method))

        conn.commit()

        conn.close()

        return render_template("success.html",amount=amount,qr=qr)

    return render_template("payment.html")


@app.route("/history")
def history():

    conn=connect_db()

    data=conn.execute("SELECT * FROM payments WHERE user=?",(session["user"],)).fetchall()

    conn.close()

    return render_template("history.html",data=data)


@app.route("/receipt")
def receipt():

    file="static/receipt.pdf"

    c=canvas.Canvas(file)

    c.drawString(200,750,"Payment Receipt")

    c.drawString(200,700,"Payment Successful")

    c.drawString(200,650,"Thank You")

    c.save()

    return redirect("/static/receipt.pdf")


app.run(debug=True)