from flask import Flask, render_template,request #Flask-framework to build web applications
#render_template-to render html files,request-to handle form data
import requests #to contact with other applications and API keys
from dotenv import load_dotenv #cant directly import .env,load first
import os #to acsess environment variables
import mysql.connector #to connect with mysql database

load_dotenv()  #load .env file
api_key=os.getenv("API_KEY")

con = mysql.connector.connect( #connect-to connect with mysql database
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_DATABASE")
)
cursor=con.cursor()  #decorators-functions that modify other functions
#cursor-mediator between python and mysql(python understands mysql commands&vice versa)
url="https://api.api-ninjas.com/v1/quotes"
headers={"X-Api-Key":api_key}
def get_quote():
    response=requests.get(url,headers=headers)
    data=response.json()
    print(data)
    if isinstance(data, list) and len(data) > 0:
        quote_value = data[0]['quote']
        author_value = data[0]['author']
        category_value = data[0]['category']
        return quote_value, author_value, category_value
    else:
        return "No quote found"
requests.post(url, headers=headers)
app=Flask(__name__) #tells interpreter where to look for files object name is same as filename(app.py)
app.config['SECRET_KEY']=os.getenv('SECRET_KEY') #used to protect forms from attacks
@app.route('/')
def home():
    quote, author, category = get_quote()
    return render_template('ai_quote.html', quote1=quote, author1=author, category1=category)


@app.route('/registration',methods=['GET','POST'])#to send variables to mysql(methods-get/post)
def registration():
    if request.method == 'POST':
        username = request.form['username'] #html to python accessing
        email = request.form['email']
        password = request.form['password']
        cursor.execute("INSERT INTO registration (username, email, password) VALUES (%s, %s, %s)", (username, email, password))
        con.commit() #to save all previous changes in database
        return "values stored"
    return render_template('registration.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        cursor.execute(
            "SELECT * FROM registration WHERE username=%s AND password=%s",
            (username, password)
        )

        user = cursor.fetchone()  # fetch one matching record

        if user:
            return "Login successful"
        else:
            return "Invalid username or password"

    return render_template('login.html')


@app.route('/about')
def about():
    return "About Page"
@app.route('/index')
def index():
    return render_template('index.html')
app.run(debug=True)
