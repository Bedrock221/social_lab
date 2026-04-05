from flask import Flask, request, render_template_string
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # This allows the "attack" link to talk to this site

# This stores the posts in memory
feed = ["Welcome to the Feed!"]

@app.route('/')
def index():
    return render_template_string('''
        <h1>Victim Social Feed</h1>
        <div style="border:1px solid black; padding:10px;">
            {% for post in feed %} <p><b>User:</b> {{ post }}</p> {% endfor %}
        </div>
        <form action="/post" method="POST">
            <input name="content" placeholder="Write a post...">
            <button type="submit">Post</button>
        </form>
    ''', feed=feed)

@app.route('/post', methods=['POST'])
def post_status():
    content = request.form.get('content')
    if content:
        feed.append(content)
    return "Post Successful! <a href='/'>Go Back</a>"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
