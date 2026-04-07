from flask import Flask, request, url_for, render_template
import uuid

app = Flask(__name__)

# Хранилище для заметок
pastes = {}

@app.route('/', methods=['GET', 'POST'])
def index():
    paste_url = None
    if request.method == 'POST':
        content = request.form['content']
        # Генерируем короткий ID
        paste_id = str(uuid.uuid4())[:8]
        pastes[paste_id] = content
        # Формируем URL относительно текущего хоста
        paste_url = url_for('view_paste', paste_id=paste_id, _external=True)
    return render_template('index.html', paste_url=paste_url)

@app.route('/<paste_id>')
def view_paste(paste_id):
    content = pastes.get(paste_id)
    if content is None:
        return "Запись не найдена", 404
    return render_template('view.html', content=content, paste_id=paste_id)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
