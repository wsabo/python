import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import matplotlib.pyplot as plt
import io
import base64

from extensions import db, migrate
from models import User, Post

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.secret_key = 'secret123'

db.init_app(app)
migrate.init_app(app, db)

with app.app_context():
    db.create_all()

# ---------- Главная ----------
@app.route('/')
def index():
    return render_template(
        'index.html',
        user_count=User.query.count(),
        post_count=Post.query.count()
    )

# ---------- Дашборд ----------
@app.route("/dashboard")
def home():
    return render_template("dashboard.html")

# ---------- Регистрация ----------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        user = User(
            name=request.form['name'],
            email=request.form['email'],
            password=generate_password_hash(request.form['password'])
        )
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('login'))

    return render_template('register.html')

# ---------- Логин ----------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(email=request.form['email']).first()

        if user and check_password_hash(user.password, request.form['password']):
            session['user_id'] = user.id
            session['user_name'] = user.name
            return redirect(url_for('profile'))

        flash('Ошибка входа')

    return render_template('login.html')

# ---------- Профиль ----------
@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if not session.get('user_id'):
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])

    if request.method == 'POST':
        post = Post(
            title=request.form['title'],
            content=request.form['content'],
            user_id=user.id
        )
        db.session.add(post)
        db.session.commit()

    return render_template('profile.html', user=user)

# ---------- Пользователи ----------
@app.route('/users')
def users():
    return render_template('users.html', users=User.query.all())

# ---------- Посты ----------
@app.route('/posts')
def posts():
    return render_template('posts.html', posts=Post.query.all())

# ---------- График ----------
@app.route('/chart')
def chart():
    # Генерация графика
    fig, ax = plt.subplots()
    ax.bar(['Пользователи', 'Посты'], [User.query.count(), Post.query.count()])
    ax.set_title('Статистика сайта')
    ax.set_ylabel('Количество')

    buf = io.BytesIO()
    fig.savefig(buf, format='png')
    buf.seek(0)
    image_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')
    buf.close()
    plt.close(fig)  # Закрываем фигуру, чтобы избежать утечек памяти

    return render_template('chart.html', image=image_base64)

# ---------- Мой график (Kibana) ----------
@app.route('/my-chart')
def my_chart():
    return render_template('my_chart.html')

# ---------- Выход ----------
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)

if __name__ == '__main__':
    app.run(debug=True)