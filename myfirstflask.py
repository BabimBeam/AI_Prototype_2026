from flask import Flask,  flash, redirect, request, render_template, make_response, url_for
import json
import sys 

app = Flask(__name__)


@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! Chayada"

@app.route("/aiprototype")  #บอกว่าเรียกใช้ web ไหน
def helloKKU():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""

if __name__ == "__main__":   # run code 
    app.run(host='0.0.0.0',debug=True,port=5001) #host='0.0.0.0' = run on internet ,port=5001