from Flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def startup():
    return "<h1><center>Welcome MLUitilites projects</center></h1><hr/>"

if __name__ == '__main__':
    app.run(debug=True)
