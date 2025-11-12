from flask import Flask, render_template
import json
from datetime import datetime

with open("static/blog-data.txt", encoding="utf-8") as data_file:
    posts = json.load(data_file)

app = Flask(__name__)


@app.context_processor
def inject_year():
    return {'year': datetime.now().year}


@app.route('/')
def get_all_posts():
    return render_template("index.html", all_posts=posts)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/post/<int:index>")
def show_post(index):
    requested_post = None
    for blog_post in posts:
        if blog_post["id"] == index:
            requested_post = blog_post
    return render_template("post.html", post=requested_post)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
