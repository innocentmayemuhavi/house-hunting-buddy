from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    """
    This function renders the index.html template when a user navigates to the root URL.
    """
    return render_template('index.html')

if __name__ == '__main__':
    import os
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
