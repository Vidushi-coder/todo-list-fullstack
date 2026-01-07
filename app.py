from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///site.db'
db=SQLAlchemy(app)

class Task(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    title=db.Column(db.String(100), nullable=False)
    
    def __repr__(self):
        return f"Task('{self.id}','{self.title}')"

@app.route("/", methods=['GET'])
def home():
    tasks=Task.query.all()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=['POST'])
def add_task():
    task_title=request.form.get("task")
    new_task=Task(title=task_title)
    db.session.add(new_task)
    db.session.commit()
    return redirect(url_for("home"))

@app.route("/delete/<int:id>", methods=['POST'])
def delete_task(id):
    task=Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for("home"))
    
if __name__ == '__main__':
    app.run(debug=True)