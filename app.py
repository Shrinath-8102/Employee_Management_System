import os
import pymysql
from dotenv import load_dotenv
from flask import Flask, request, redirect, url_for, render_template_string, abort

load_dotenv()
app = Flask(__name__)

def get_db():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )

def init_db():
    with get_db() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    email VARCHAR(150) UNIQUE NOT NULL,
                    department VARCHAR(100) NOT NULL,
                    salary DECIMAL(12,2) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

PAGE = """
<html><head><title>Employees</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Sora:wght@600;700;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}
body{margin:0;padding:48px 16px;color:#f8fafc;font-family:'Plus Jakarta Sans',sans-serif;background:#070b14;overflow-x:hidden}
body:before,body:after{content:"";position:fixed;border-radius:50%;filter:blur(90px);z-index:-1;animation:float 9s ease-in-out infinite alternate}
body:before{width:420px;height:420px;background:#6d28d9;opacity:.45;top:-140px;left:-100px}
body:after{width:380px;height:380px;background:#0891b2;opacity:.4;bottom:-150px;right:-80px;animation-delay:2s}
@keyframes float{to{transform:translate(50px,35px) scale(1.12)}}
.wrap{max-width:1050px;margin:auto;animation:up .7s cubic-bezier(.2,.8,.2,1)}
@keyframes up{from{opacity:0;transform:translateY(28px)}to{opacity:1}}
.tag{display:block;width:max-content;margin:auto;padding:7px 14px;border:1px solid rgba(255,255,255,.18);border-radius:99px;background:rgba(255,255,255,.07);font-size:12px;font-weight:700;letter-spacing:2px;color:#a5f3fc}
h1{font-family:'Sora',sans-serif;font-size:clamp(36px,6vw,58px);line-height:1.05;text-align:center;margin:18px 0 10px;letter-spacing:-2px}
h1 span{background:linear-gradient(90deg,#22d3ee,#a78bfa,#f472b6);-webkit-background-clip:text;color:transparent}
.sub{text-align:center;color:#94a3b8;font-size:17px;margin-bottom:34px}
.card{background:rgba(255,255,255,.065);backdrop-filter:blur(18px);border:1px solid rgba(255,255,255,.13);border-radius:24px;padding:26px;box-shadow:0 24px 60px rgba(0,0,0,.4);margin-bottom:22px}
form.add{display:grid;grid-template-columns:repeat(auto-fit,minmax(175px,1fr));gap:13px}
input{width:100%;padding:15px 16px;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:rgba(2,6,23,.55);color:#fff;font:600 15px 'Plus Jakarta Sans';outline:none;transition:.25s}
input::placeholder{color:#64748b}
input:focus{border-color:#22d3ee;box-shadow:0 0 0 4px rgba(34,211,238,.16);transform:translateY(-1px)}
button{padding:15px 20px;border:0;border-radius:14px;background:linear-gradient(90deg,#06b6d4,#8b5cf6);color:#fff;font:800 15px 'Plus Jakarta Sans';cursor:pointer;transition:.25s}
button:hover{transform:translateY(-2px);box-shadow:0 14px 30px rgba(139,92,246,.45)}
.tbl{overflow-x:auto;padding:10px 26px}
table{width:100%;border-collapse:collapse;min-width:760px}
th,td{padding:17px 12px;text-align:left;border-bottom:1px solid rgba(255,255,255,.08)}
th{color:#7dd3fc;font-size:11px;letter-spacing:1.6px;text-transform:uppercase}
tbody tr{animation:row .55s both;transition:.2s}
tbody tr:hover{background:rgba(255,255,255,.055)}
@keyframes row{from{opacity:0;transform:translateX(-14px)}to{opacity:1}}
.person{display:flex;align-items:center;gap:12px;font-weight:800}
.avatar{width:40px;height:40px;display:grid;place-items:center;border-radius:13px;background:linear-gradient(135deg,#06b6d4,#8b5cf6);font-family:'Sora'}
.muted{color:#94a3b8}
.badge{background:rgba(34,211,238,.13);color:#67e8f9;padding:7px 12px;border-radius:99px;font-size:13px;font-weight:700}
.sal{color:#4ade80;font-weight:800}
.del{background:rgba(239,68,68,.14);color:#fca5a5;padding:10px 16px}
.del:hover{background:#dc2626;color:#fff;box-shadow:0 10px 24px rgba(220,38,38,.35)}
.empty{text-align:center;color:#94a3b8;padding:34px}
</style></head><body><div class="wrap">
<span class="tag">TEAM DIRECTORY</span>
<h1>Employee<br><span>Management</span></h1>
<p class="sub">Add, view and manage your team beautifully.</p>
<div class="card"><form class="add" method="post" action="/add">
<input name="name" placeholder="Full name" required>
<input name="email" type="email" placeholder="Email address" required>
<input name="department" placeholder="Department" required>
<input name="salary" type="number" step="0.01" min="0" placeholder="Salary" required>
<button type="submit">+ Add Employee</button>
</form></div>
<div class="card tbl"><table>
<tr><th>ID</th><th>Employee</th><th>Email</th><th>Department</th><th>Salary</th><th>Action</th></tr>
{% for e in employees %}
<tr><td class="muted">#{{e.id}}</td>
<td><div class="person"><span class="avatar">{{e.name[0]|upper}}</span>{{e.name}}</div></td>
<td class="muted">{{e.email}}</td>
<td><span class="badge">{{e.department}}</span></td>
<td class="sal">₹{{e.salary}}</td>
<td><form method="post" action="/delete/{{e.id}}">
<button class="del" type="submit">Delete</button></form></td></tr>
{% else %}
<tr><td class="empty" colspan="6">No employees yet. Add your first employee above.</td></tr>
{% endfor %}
</table></div></div></body></html>
"""

@app.route("/")
def index():
    with get_db() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM employees ORDER BY id DESC")
            employees = cur.fetchall()
    return render_template_string(PAGE, employees=employees)

@app.route("/add", methods=["POST"])
def add():
    try:
        with get_db() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO employees (name,email,department,salary) VALUES (%s,%s,%s,%s)",
                    (request.form["name"], request.form["email"],
                     request.form["department"], request.form["salary"]),
                )
    except pymysql.err.IntegrityError:
        abort(400, "Ha email aadhich ahe")
    return redirect(url_for("index"))

@app.route("/delete/<int:emp_id>", methods=["POST"])
def delete(emp_id):
    with get_db() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM employees WHERE id=%s", (emp_id,))
    return redirect(url_for("index"))

@app.route("/health")
def health():
    with get_db() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1")
    return {"status": "ok", "database": "connected"}

init_db()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
