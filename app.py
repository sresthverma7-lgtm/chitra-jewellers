import os
from flask import Flask, render_template_string, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'chitra_jewellers_secret_key_12345'

# Database Configuration (Saved locally as chitra_jewellers.db)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///chitra_jewellers.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


# ==================== DATABASE MODELS ====================
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)


class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text, nullable=True)
    category = db.Column(db.String(50), nullable=False)


class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    item_name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)


# Initialize Database with Default Admin and Sample Data
with app.app_context():
    db.create_all()
    if not User.query.filter_by(username='sudhir_admin').first():
        admin_user = User(
            username='sudhir_admin',
            password=generate_password_hash('chitra2026'),
            is_admin=True
        )
        db.session.add(admin_user)

        sample_item1 = Item(name="22k Gold Bridal Necklace", price=1250.00,
                            description="Exquisite handcrafted traditional gold necklace.", category="Gold")
        sample_item2 = Item(name="Solitaire Diamond Ring", price=2100.00,
                            description="1 Carat brilliant cut diamond set in platinum.", category="Diamond")
        db.session.add_all([sample_item1, sample_item2])
        db.session.commit()

# ==================== LAYOUT CONFIGURATION ====================
HEADER_PART = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Chitra Jewellers</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
    <style>
        body { background-color: #fcf8f2; font-family: 'Georgia', serif; padding-bottom: 60px; }
        .navbar { background-color: #2c1a04 !important; }
        .navbar-brand, .nav-link { color: #d4af37 !important; }
        .btn-gold { background-color: #d4af37; color: white; border: none; }
        .btn-gold:hover { background-color: #aa8c2c; color: white; }
        .card { border: 1px solid #d4af37; }
        .footer-banner { background-color: #2c1a04; color: #d4af37; padding: 10px; text-align: center; font-size: 0.9rem; }
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark mb-4">
        <div class="container">
            <a class="navbar-brand font-weight-bold" href="#">✨ Chitra Jewellers</a>
            <div class="navbar-nav ms-auto">
                {% if session.get('user_id') %}
                    <span class="nav-link text-white me-3">Welcome, {{ session.get('username') }}</span>
                    {% if session.get('is_admin') %}
                        <a class="nav-link text-warning" href="{{ url_for('admin_panel') }}">Admin Panel</a>
                    {% else %}
                        <a class="nav-link" href="{{ url_for('shop') }}">Shop</a>
                    {% endif %}
                    <a class="nav-link btn btn-sm btn-outline-danger text-white px-2 ms-2" href="{{ url_for('logout') }}">Logout</a>
                {% else %}
                    <a class="nav-link" href="{{ url_for('login') }}">Login</a>
                {% endif %}
            </div>
        </div>
    </nav>

    <div class="container bg-white p-4 rounded shadow-sm mb-5" style="min-height: 70vh;">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-{{ 'danger' if category == 'error' else 'success' }}">{{ message }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}
"""

FOOTER_PART = """
    </div>

    <div class="footer-banner fixed-bottom">
        Dealer: <strong>Sudhir Kumar Verma</strong> | © 2026 Chitra Jewellers. All Rights Reserved.
    </div>
</body>
</html>
"""

# ==================== PAGE VIEWS ====================
LOGIN_BODY = """
<div class="row justify-content-center align-items-center" style="min-height: 50vh;">
    <div class="col-md-5">
        <div class="card p-4 shadow">
            <h3 class="text-center mb-4" style="color: #2c1a04;">Customer & Admin Login</h3>
            <form method="POST">
                <div class="mb-3">
                    <label class="form-label">Username</label>
                    <input type="text" name="username" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input type="password" name="password" class="form-control" required>
                </div>
                <button type="submit" class="btn btn-gold w-100">Login</button>
            </form>
            <hr>
            <p class="text-center mb-0">New customer? <a href="{{ url_for('register') }}" style="color: #aa8c2c;">Create an account here</a></p>
            <div class="mt-3 text-center text-muted small">
                <strong>Demo Admin Login:</strong> username: <code>sudhir_admin</code> | password: <code>chitra2026</code>
            </div>
        </div>
    </div>
</div>
"""

REGISTER_BODY = """
<div class="row justify-content-center align-items-center" style="min-height: 50vh;">
    <div class="col-md-5">
        <div class="card p-4 shadow">
            <h3 class="text-center mb-4" style="color: #2c1a04;">Register Customer Account</h3>
            <form method="POST">
                <div class="mb-3">
                    <label class="form-label">Choose Username</label>
                    <input type="text" name="username" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input type="password" name="password" class="form-control" required>
                </div>
                <button type="submit" class="btn btn-gold w-100">Sign Up</button>
            </form>
            <hr>
            <p class="text-center mb-0">Already have an account? <a href="{{ url_for('login') }}" style="color: #aa8c2c;">Login here</a></p>
        </div>
    </div>
</div>
"""

SHOP_BODY = """
<div class="d-flex justify-content-between align-items-center mb-4">
    <h2 style="color: #2c1a04;">Our Exclusive Collection</h2>
</div>
<div class="row">
    {% for item in items %}
    <div class="col-md-4 mb-4">
        <div class="card h-100 shadow-sm">
            <div class="card-body d-flex flex-column">
                <span class="badge bg-secondary align-self-start mb-2">{{ item.category }}</span>
                <h5 class="card-title">{{ item.name }}</h5>
                <p class="card-text text-muted flex-grow-1">{{ item.description }}</p>
                <h6 class="text-success mb-3">${{ "%.2f"|format(item.price) }}</h6>
                <form action="{{ url_for('purchase_item', item_id=item.id) }}" method="POST">
                    <button type="submit" class="btn btn-gold w-100">Instant Purchase</button>
                </form>
            </div>
        </div>
    </div>
    {% else %}
    <div class="col-12 text-center py-5">
        <p class="text-muted">No jewelry items available right now. Check back soon!</p>
    </div>
    {% endfor %}
</div>
"""

ADMIN_BODY = """
<div class="row">
    <div class="col-md-4 mb-4">
        <div class="card p-3 shadow-sm bg-light">
            <h4 class="mb-3" style="color: #2c1a04;">Add New Jewellery</h4>
            <form method="POST" action="{{ url_for('admin_add_item') }}">
                <div class="mb-2">
                    <label class="form-label small">Item Name</label>
                    <input type="text" name="name" class="form-control form-control-sm" required>
                </div>
                <div class="mb-2">
                    <label class="form-label small">Price ($)</label>
                    <input type="number" step="0.01" name="price" class="form-control form-control-sm" required>
                </div>
                <div class="mb-2">
                    <label class="form-label small">Category</label>
                    <select name="category" class="form-select form-select-sm">
                        <option value="Gold">Gold</option>
                        <option value="Diamond">Diamond</option>
                        <option value="Silver">Silver</option>
                        <option value="Platinum">Platinum</option>
                    </select>
                </div>
                <div class="mb-3">
                    <label class="form-label small">Description</label>
                    <textarea name="description" class="form-control form-control-sm" rows="2"></textarea>
                </div>
                <button type="submit" class="btn btn-gold btn-sm w-100">Save Item</button>
            </form>
        </div>
    </div>

    <div class="col-md-8">
        <h3 style="color: #2c1a04;">Sudhir Kumar Verma's Management Dashboard</h3>

        <h5 class="mt-4 text-secondary">Current Catalog</h5>
        <table class="table table-bordered bg-white shadow-sm">
            <thead class="table-dark">
                <tr>
                    <th>Name</th>
                    <th>Category</th>
                    <th>Price</th>
                    <th>Action</th>
                </tr>
            </thead>
            <tbody>
                {% for item in items %}
                <tr>
                    <td>{{ item.name }}</td>
                    <td>{{ item.category }}</td>
                    <td>${{ "%.2f"|format(item.price) }}</td>
                    <td>
                        <a href="{{ url_for('admin_delete_item', item_id=item.id) }}" class="btn btn-sm btn-danger">Remove</a>
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>

        <h5 class="mt-4 text-secondary">Customer Purchase History</h5>
        <table class="table table-striped bg-white shadow-sm">
            <thead class="table-secondary">
                <tr>
                    <th>Order ID</th>
                    <th>Customer ID</th>
                    <th>Item Purchased</th>
                    <th>Amount Paid</th>
                </tr>
            </thead>
            <tbody>
                {% for order in orders %}
                <tr>
                    <td>#{{ order.id }}</td>
                    <td>User ID: {{ order.user_id }}</td>
                    <td>{{ order.item_name }}</td>
                    <td class="text-success">${{ "%.2f"|format(order.price) }}</td>
                </tr>
                {% else %}
                <tr>
                    <td colspan="4" class="text-center text-muted">No sales recorded yet.</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
"""


def render_page(body_content, **kwargs):
    full_html = HEADER_PART + body_content + FOOTER_PART
    return render_template_string(full_html, **kwargs)


# ==================== CONTROLLERS & ROUTING ====================

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('admin_panel')) if session.get('is_admin') else redirect(url_for('shop'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['is_admin'] = user.is_admin
            flash('Successfully logged in!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password.', 'error')

    return render_page(LOGIN_BODY)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'error')
        else:
            hashed_pw = generate_password_hash(password)
            new_user = User(username=username, password=hashed_pw, is_admin=False)
            db.session.add(new_user)
            db.session.commit()
            flash('Account created successfully! Please login.', 'success')
            return redirect(url_for('login'))

    return render_page(REGISTER_BODY)


@app.route('/shop')
def shop():
    if 'user_id' not in session or session.get('is_admin'):
        return redirect(url_for('login'))
    items = Item.query.all()
    return render_page(SHOP_BODY, items=items)


@app.route('/purchase/<int:item_id>', methods=['POST'])
def purchase_item(item_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    item = db.session.get(Item, item_id)
    if item:
        new_order = Order(user_id=session['user_id'], item_name=item.name, price=item.price)
        db.session.add(new_order)
        db.session.commit()
        flash(f'Successfully purchased {item.name}! Thank you.', 'success')
    return redirect(url_for('shop'))


@app.route('/admin')
def admin_panel():
    if 'user_id' not in session or not session.get('is_admin'):
        flash('Access denied: Admins only.', 'error')
        return redirect(url_for('login'))
    items = Item.query.all()
    orders = Order.query.all()
    return render_page(ADMIN_BODY, items=items, orders=orders)


@app.route('/admin/add', methods=['POST'])
def admin_add_item():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))
    name = request.form['name']
    price = float(request.form['price'])
    category = request.form['category']
    description = request.form['description']

    new_item = Item(name=name, price=price, category=category, description=description)
    db.session.add(new_item)
    db.session.commit()
    flash('New item added to catalog.', 'success')
    return redirect(url_for('admin_panel'))


@app.route('/admin/delete/<int:item_id>')
def admin_delete_item(item_id):
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))
    item = db.session.get(Item, item_id)
    if item:
        db.session.delete(item)
        db.session.commit()
        flash('Item removed from catalog.', 'success')
    return redirect(url_for('admin_panel'))


@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out cleanly.', 'success')
    return redirect(url_for('login'))


if __name__ == '__main__':
    print("Starting Chitra Jewellers Server...")
    print("Open http://127.0.0.1:5000/ in your web browser.")
    app.run(debug=True)