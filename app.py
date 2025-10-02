from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('Main_page.html')

@app.route('/Login_page')
def second_page():
    return render_template('Login_page.html')

@app.route('/<username>')
def user(username):
    return f"Hello, {username}!"

@app.route('/data', methods=['GET', 'POST'])
def test_data():
    print(request.args)
    print(request.args.get('a'),request.args.get('b'))
    # print(request.header)
    # print(request.header.get('User-Agent'))
    # print(request.data)
    # print(request.cookies)
    # print(request.cookies.get('token'))
    print(request.form)
    print(request.form.get('email'),request.form.get('password'))
    return 'success'

if __name__ == '__main__':
    app.run(debug=True)