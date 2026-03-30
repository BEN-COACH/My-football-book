from flask import Flask, render_template, abort
import os

app = Flask(__name__)
CHAPTER_DIR = "chapters"

@app.route('/')
def index():
    # This finds your chapters and title
    chapters = [f.replace('.txt', '') for f in os.listdir(CHAPTER_DIR) if f.endswith('.txt')]
    chapters.sort()
    return render_template('index.html', chapters=chapters)

@app.route('/chapter/<name>')
def read_chapter(name):
    path = os.path.join(CHAPTER_DIR, f"{name}.txt")
    if not os.path.exists(path):
        abort(404)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    return render_template('reader.html', title=name, content=content)
@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
