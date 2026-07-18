import os
from datetime import datetime, timedelta
from flask import Flask, render_template_string, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'chitra_jewellers_ultra_luxury_2026_key'

# Database Configuration (Saved locally inside the project architecture)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///chitra_jewellers.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


# ==================== DATABASE MODELS ====================
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)


class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text, nullable=True)
    category = db.Column(db.String(50), nullable=False)
    image_url = db.Column(db.Text, nullable=True)


class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    items_summary = db.Column(db.Text, nullable=False)
    total_price = db.Column(db.Float, nullable=False)
    customer_name = db.Column(db.String(150), nullable=True)
    phone_number = db.Column(db.String(20), nullable=True)
    shipping_address = db.Column(db.Text, nullable=True)
    payment_method = db.Column(db.String(50), nullable=True)
    status = db.Column(db.String(50), default='Pending Verification',
                       nullable=False)  # Track workflow phases: 'Pending Verification', 'Cancelled', or 'Auto-Confirmed'
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


# Reinitialize Database with secure admin parameters & curated luxury media
with app.app_context():
    db.drop_all()
    db.create_all()

    admin_email = 'sudhir.kumar389@gmail.com'
    if not User.query.filter_by(username=admin_email).first():
        admin_user = User(
            username=admin_email,
            password=generate_password_hash('chitra@2008'),
            is_admin=True
        )
        db.session.add(admin_user)

        sample1 = Item(
            name="Gold Kundan Necklace Set",
            price=125000.00,
            description="Exquisite Kundan gold necklace with matching earrings, perfect for weddings and grand heritage occasions.",
            category="Gold",
            image_url="https://images.unsplash.com/photo-1599643478518-a784e5dc4c8f?auto=format&fit=crop&w=600&q=80"
        )
        sample2 = Item(
            name="Diamond Mangalsutra",
            price=85000.00,
            description="Elegant diamond-studded mangalsutra in 22K gold. A timeless piece that blends heritage tradition with modern grace.",
            category="Diamond",
            image_url="https://images.unsplash.com/photo-1605100804763-247f67b3557e?auto=format&fit=crop&w=600&q=80"
        )
        sample3 = Item(
            name="Gold Jhumka Earrings",
            price=38000.00,
            description="Traditional gold jhumka earrings with intricate filigree work. Lightweight and perfectly proportioned for modern luxury.",
            category="Gold",
            image_url="https://images.unsplash.com/photo-1635767798638-3e25273a8236?auto=format&fit=crop&w=600&q=80"
        )
        db.session.add_all([sample1, sample2, sample3])
        db.session.commit()

# ==================== HIGH-END ULTRA-PREMIUM STYLES ====================
HEADER_PART = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CHITRA JEWELLERS | High Jewelry Vault</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=Montserrat:wght@200;300;400;500;600&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-main: #0B0B0C;
            --bg-card: #121214;
            --bg-input: #18181C;
            --gold-primary: #D4AF37;
            --gold-glow: rgba(212, 175, 55, 0.15);
            --text-light: #F3F3F4;
            --text-muted: #A0A0A5;
            --border-color: #26262B;
        }

        body { 
            background-color: var(--bg-main); 
            font-family: 'Montserrat', sans-serif; 
            color: var(--text-light); 
            padding-bottom: 110px; 
            letter-spacing: 0.5px;
        }

        h1, h2, h3, h4, .navbar-brand, .brand-title { 
            font-family: 'Cinzel', serif; 
            font-weight: 600; 
            color: var(--text-light);
            letter-spacing: 2px;
        }

        .navbar { 
            background-color: rgba(11, 11, 12, 0.95) !important; 
            border-bottom: 1px solid var(--border-color); 
            padding: 22px 0; 
            backdrop-filter: blur(10px);
        }
        .navbar-brand { 
            font-size: 1.6rem; 
            letter-spacing: 4px; 
            color: var(--gold-primary) !important;
            text-shadow: 0 0 10px var(--gold-glow);
        }
        .nav-link { 
            color: var(--text-light) !important; 
            font-size: 0.8rem; 
            letter-spacing: 2px; 
            font-weight: 500; 
            text-transform: uppercase; 
            transition: color 0.3s;
        }
        .nav-link:hover { color: var(--gold-primary) !important; }

        .luxury-hero { 
            background: linear-gradient(135deg, #121214 0%, #1A1A1E 100%); 
            border: 1px solid var(--border-color); 
            padding: 50px; 
            margin-bottom: 50px; 
            display: flex; 
            justify-content: space-between; 
            align-items: center; 
            border-left: 3px solid var(--gold-primary);
        }
        .brand-title { font-size: 2.6rem; margin: 0; color: var(--text-light); }
        .brand-subtitle { font-size: 0.8rem; color: var(--gold-primary); letter-spacing: 3px; text-transform: uppercase; margin-top: 8px; font-weight: 400; }

        .btn-luxury-call { 
            border: 1px solid var(--gold-primary); 
            background-color: transparent; 
            color: var(--gold-primary); 
            padding: 12px 28px; 
            text-transform: uppercase; 
            font-size: 0.75rem; 
            letter-spacing: 2px; 
            font-weight: 600; 
            text-decoration: none; 
            transition: all 0.4s ease; 
        }
        .btn-luxury-call:hover { 
            background-color: var(--gold-primary); 
            color: #000000; 
            box-shadow: 0 0 15px var(--gold-glow);
        }

        .jewelry-card { 
            background: var(--bg-card); 
            border: 1px solid var(--border-color); 
            overflow: hidden; 
            transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1); 
            height: 100%; 
            display: flex; 
            flex-direction: column; 
        }
        .jewelry-card:hover { 
            transform: translateY(-5px); 
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.6), 0 0 1px var(--gold-primary); 
            border-color: #3E3E46; 
        }

        .jewelry-img-container { 
            width: 100%; 
            height: 340px; 
            background-color: #0F0F11; 
            overflow: hidden; 
            position: relative; 
            border-bottom: 1px solid var(--border-color); 
        }
        .jewelry-img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.8s ease; filter: brightness(0.9); }
        .jewelry-card:hover .jewelry-img { transform: scale(1.04); filter: brightness(1); }

        .jewelry-body { padding: 30px; flex-grow: 1; display: flex; flex-direction: column; justify-content: space-between; }
        .item-category { font-size: 0.7rem; text-transform: uppercase; letter-spacing: 2px; color: var(--gold-primary); font-weight: 600; margin-bottom: 12px; display: block; }
        .item-title { font-family: 'Cinzel', serif; font-size: 1.4rem; color: var(--text-light); margin-bottom: 14px; line-height: 1.3; font-weight: 500; }
        .item-desc { font-size: 0.85rem; color: var(--text-muted); font-weight: 300; line-height: 1.6; margin-bottom: 25px; }
        .item-price { font-family: 'Cinzel', serif; font-size: 1.6rem; font-weight: 600; color: var(--text-light); margin-bottom: 25px; }

        .btn-buy-now { 
            background-color: var(--gold-primary); 
            color: #000000; 
            border: none; 
            padding: 14px; 
            text-transform: uppercase; 
            font-size: 0.75rem; 
            letter-spacing: 2px; 
            font-weight: 600; 
            width: 100%; 
            transition: all 0.3s; 
            display: block; 
            text-align: center; 
            text-decoration: none; 
            border-radius: 0; 
        }
        .btn-buy-now:hover { background-color: #FFF; color: #000; box-shadow: 0 0 20px rgba(255,255,255,0.1); }

        .btn-add-cart { 
            background-color: transparent; 
            color: var(--text-light); 
            border: 1px solid var(--border-color); 
            padding: 12px; 
            text-transform: uppercase; 
            font-size: 0.75rem; 
            letter-spacing: 2px; 
            font-weight: 500; 
            width: 100%; 
            transition: all 0.3s; 
            margin-top: 10px; 
            border-radius: 0; 
        }
        .btn-add-cart:hover { border-color: var(--text-light); background: rgba(255,255,255,0.03); }

        .login-box { background: var(--bg-card); border: 1px solid var(--border-color); padding: 50px; box-shadow: 0 20px 50px rgba(0,0,0,0.5); }
        .form-control, .form-select { 
            border: 1px solid var(--border-color); 
            padding: 14px; 
            border-radius: 0px; 
            font-size: 0.88rem; 
            background-color: var(--bg-input); 
            color: var(--text-light);
        }
        .form-control:focus, .form-select:focus { 
            border-color: var(--gold-primary); 
            box-shadow: none; 
            background-color: var(--bg-input); 
            color: var(--text-light);
        }
        .form-control::placeholder { color: #55555A; }

        .admin-font-override {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
        }
        .admin-dashboard-card { 
            background: var(--bg-card); 
            border: 1px solid var(--border-color); 
            padding: 30px; 
            margin-bottom: 30px; 
            border-top: 2px solid var(--border-color);
        }
        .admin-dashboard-card:hover { border-top-color: var(--gold-primary); }
        .admin-stat-heading { 
            font-size: 0.7rem; 
            text-transform: uppercase; 
            letter-spacing: 1.5px; 
            color: var(--text-muted); 
            font-weight: 600; 
            margin-bottom: 8px; 
        }
        .admin-stat-value { font-size: 2rem; font-weight: 700; color: var(--text-light); }

        .table-premium { border-collapse: collapse; width: 100%; background: var(--bg-card); }
        .table-premium th { 
            font-size: 0.7rem; 
            text-transform: uppercase; 
            letter-spacing: 1px; 
            color: var(--text-light); 
            font-weight: 600; 
            padding: 18px 16px; 
            border-bottom: 2px solid var(--border-color); 
            background-color: #16161A; 
        }
        .table-premium td { 
            padding: 18px 16px; 
            font-size: 0.85rem; 
            color: #C9C9CE; 
            border-bottom: 1px solid var(--border-color); 
            vertical-align: middle; 
        }
        .table-premium tr:hover { background-color: rgba(255,255,255,0.02); }

        .payment-option-card { border: 1px solid var(--border-color); padding: 20px; margin-bottom: 15px; cursor: pointer; transition: all 0.3s; background: var(--bg-card); }
        .payment-option-card:hover { border-color: var(--gold-primary); }
        .form-check-input:checked { background-color: var(--gold-primary); border-color: var(--gold-primary); }

        .footer-banner { 
            background-color: #070708; 
            color: var(--text-muted); 
            padding: 22px; 
            text-align: center; 
            font-size: 0.8rem; 
            letter-spacing: 1px; 
            border-top: 1px solid var(--border-color); 
        }
        .footer-banner a { color: var(--gold-primary); text-decoration: none; font-weight: 500; }
        .cart-badge { background-color: var(--gold-primary); color: #000000; font-size: 0.65rem; font-weight: 700; padding: 4px 7px; margin-left: 5px; }
        .alert { background-color: #1A1305; border: 1px solid var(--gold-primary); color: var(--text-light); font-weight: 500; letter-spacing: 0.3px; }
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg sticky-top">
        <div class="container">
            <a class="navbar-brand" href="/">CHITRA JEWELLERS</a>
            <div class="navbar-nav ms-auto align-items-center">
                {% if session.get('user_id') %}
                    <span class="nav-link text-muted me-3" style="text-transform:none;">Client Profile: <strong class="text-white">{{ session.get('username') }}</strong></span>
                    {% if session.get('is_admin') %}
                        <a class="nav-link fw-bold me-3" href="{{ url_for('admin_panel') }}" style="color: var(--gold-primary) !important;">⚜ SYSTEM DASHBOARD</a>
                    {% else %}
                        <a class="nav-link me-3 fw-bold" href="{{ url_for('view_orders') }}" style="color: var(--gold-primary) !important;">📜 MY ORDERS</a>
                        <a class="nav-link me-3 fw-bold" href="{{ url_for('view_cart') }}">
                            🛒 BAG 
                            <span class="badge rounded-pill cart-badge">{{ session.get('cart', [])|length }}</span>
                        </a>
                        <a class="nav-link me-3" href="{{ url_for('shop') }}">Collection</a>
                    {% endif %}
                    <a class="btn btn-sm btn-outline-light px-3 rounded-0 tracking-widest" style="font-size:0.7rem; letter-spacing:1px; border-color: var(--border-color);" href="{{ url_for('logout') }}">LOGOUT</a>
                {% else %}
                    <a class="nav-link fw-bold" href="{{ url_for('login') }}">SIGN IN</a>
                {% endif %}
            </div>
        </div>
    </nav>

    <div class="container mt-5" style="min-height: 75vh;">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-warning rounded-0 p-3 shadow-sm shadow mb-4">{{ message }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}
"""

FOOTER_PART = """
    </div>

    <div class="footer-banner fixed-bottom">
        EXQUISITE ARCHIVE DESIGNS &bull; DIAL MANAGEMENT ARCHIVE: <strong>SUDHIR KUMAR VERMA</strong> &nbsp;|&nbsp; HOTLINE: <a href="tel:9236114354">+91 9236114354</a> &nbsp;|&nbsp; © 2026 CHITRA JEWELLERS.
    </div>
</body>
</html>
"""

# ==================== ARCHITECTURAL GUI COMPONENTS ====================
LOGIN_BODY = """
<div class="row justify-content-center align-items-center" style="min-height: 55vh;">
    <div class="col-md-5">
        <div class="login-box">
            <h2 class="text-center mb-2">AUTHENTICATION</h2>
            <p class="text-center text-muted small mb-4" style="letter-spacing:2px; text-transform:uppercase; font-size:0.65rem; color: var(--gold-primary) !important;">Private Collection Vault Entry</p>
            <form method="POST">
                <div class="mb-3">
                    <label class="form-label small fw-bold text-uppercase" style="font-size:0.65rem; letter-spacing:1px; color:#BBB;">Email Address Identifier</label>
                    <input type="text" name="username" class="form-control" placeholder="name@domain.com" required>
                </div>
                <div class="mb-4">
                    <label class="form-label small fw-bold text-uppercase" style="font-size:0.65rem; letter-spacing:1px; color:#BBB;">Vault Password</label>
                    <input type="password" name="password" class="form-control" placeholder="••••••••" required>
                </div>
                <button type="submit" class="btn btn-buy-now">AUTHENTICATE SYSTEM</button>
            </form>
            <hr class="my-4" style="border-color: var(--border-color);">
            <p class="text-center mb-0 small text-muted">New client record? <a href="{{ url_for('register') }}" style="color: var(--gold-primary); font-weight: 500; text-decoration: none;">Register secure profile</a></p>
        </div>
    </div>
</div>
"""

REGISTER_BODY = """
<div class="row justify-content-center align-items-center" style="min-height: 55vh;">
    <div class="col-md-5">
        <div class="login-box">
            <h2 class="text-center mb-2">REGISTRATION</h2>
            <p class="text-center text-muted small mb-4" style="letter-spacing:2px; text-transform:uppercase; font-size:0.65rem; color: var(--gold-primary) !important;">Create Client Dossier Profile</p>
            <form method="POST">
                <div class="mb-3">
                    <label class="form-label small fw-bold text-uppercase" style="font-size:0.65rem; letter-spacing:1px; color:#BBB;">Assign Username Email</label>
                    <input type="text" name="username" class="form-control" placeholder="name@domain.com" required>
                </div>
                <div class="mb-4">
                    <label class="form-label small fw-bold text-uppercase" style="font-size:0.65rem; letter-spacing:1px; color:#BBB;">Configure Safe Password</label>
                    <input type="password" name="password" class="form-control" placeholder="••••••••" required>
                </div>
                <button type="submit" class="btn btn-buy-now">GENERATE ACCESS PORTAL</button>
            </form>
            <hr class="my-4" style="border-color: var(--border-color);">
            <p class="text-center mb-0 small text-muted">Already registered? <a href="{{ url_for('login') }}" style="color: var(--gold-primary); font-weight: 500; text-decoration: none;">Sign in here</a></p>
        </div>
    </div>
</div>
"""

SHOP_BODY = """
<div class="luxury-hero shadow-sm">
    <div>
        <h1 class="brand-title">Chitra Jewellers</h1>
        <p class="brand-subtitle">Since generations &bull; Curated Masterpieces Portfolio</p>
    </div>
    <a href="tel:9236114354" class="btn-luxury-call">📞 Call Sudhir Kumar Verma</a>
</div>

<div class="row">
    {% for item in items %}
    <div class="col-md-4 mb-5">
        <div class="jewelry-card">
            <div class="jewelry-img-container">
                {% if item.image_url %}
                    <img src="{{ item.image_url }}" class="jewelry-img" alt="{{ item.name }}">
                {% else %}
                    <img src="https://images.unsplash.com/photo-1617038260897-41a1f14a8ca0?auto=format&fit=crop&w=600&q=80" class="jewelry-img" alt="Placeholder">
                {% endif %}
            </div>
            <div class="jewelry-body">
                <div>
                    <span class="item-category">{{ item.category }}</span>
                    <h4 class="item-title">{{ item.name }}</h4>
                    <p class="item-desc">{{ item.description }}</p>
                </div>
                <div>
                    <h5 class="item-price" style="color: var(--gold-primary);">₹{{ "{:,.2f}".format(item.price) }}</h5>

                    <a href="{{ url_for('instant_checkout_form', item_id=item.id) }}" class="btn btn-buy-now">Acquire Specimen</a>

                    <form action="{{ url_for('add_to_cart', item_id=item.id) }}" method="POST">
                        <button type="submit" class="btn btn-add-cart">Add to Cart Bag</button>
                    </form>
                </div>
            </div>
        </div>
    </div>
    {% endfor %}
</div>
"""

CART_BODY = """
<h2 class="mb-4 text-uppercase" style="font-weight: 600; font-size:1.5rem; letter-spacing:2px;">Your Selection Portfolio</h2>
<div class="row">
    <div class="col-md-8">
        {% if cart_items %}
            <div class="card p-4 bg-transparent border-0 mb-3">
                {% for item in cart_items %}
                <div class="d-flex justify-content-between align-items-center border-bottom pb-4 mb-4" style="border-color: var(--border-color) !important;">
                    <div class="d-flex align-items-center">
                        <img src="{{ item.image_url }}" style="width:80px; height:80px; object-fit:cover; border:1px solid var(--border-color); margin-right:25px;">
                        <div>
                            <h5 class="mb-1 fw-bold" style="font-family:'Cinzel',serif; font-size:1.2rem;">{{ item.name }}</h5>
                            <span class="small text-uppercase" style="font-size:0.65rem; letter-spacing:1px; color: var(--gold-primary);">{{ item.category }}</span>
                        </div>
                    </div>
                    <div class="text-end">
                        <p class="mb-1 fw-bold text-white">₹{{ "{:,.2f}".format(item.price) }}</p>
                        <a href="{{ url_for('remove_from_cart', item_index=loop.index0) }}" class="text-danger text-uppercase small" style="text-decoration:none; font-size:0.65rem; font-weight:600; letter-spacing:1px;">Purge</a>
                    </div>
                </div>
                {% endfor %}
            </div>
        {% else %}
            <div class="card text-center p-5 rounded-0" style="background: var(--bg-card); border: 1px solid var(--border-color);">
                <p class="text-muted my-3">Your shopping bag allocation portfolio is completely empty.</p>
                <a href="{{ url_for('shop') }}" class="btn btn-buy-now mx-auto rounded-0" style="max-width: 240px;">Return to Archive Vault</a>
            </div>
        {% endif %}
    </div>

    {% if cart_items %}
    <div class="col-md-4">
        <div class="card p-4 rounded-0" style="background: var(--bg-card); border: 1px solid var(--border-color);">
            <h4 class="fw-bold mb-3" style="font-size:1.2rem; font-family:'Cinzel', serif; color: var(--gold-primary);">Acquisition Summary</h4>
            <div class="d-flex justify-content-between mb-2 small text-muted">
                <span>Total Asset Count:</span>
                <strong class="text-white">{{ cart_items|length }}</strong>
            </div>
            <div class="d-flex justify-content-between border-top pt-3 mb-4" style="border-top: 1px solid var(--border-color) !important;">
                <span class="fw-bold">Total Valuation:</span>
                <strong class="h4 m-0" style="font-family:'Cinzel',serif; font-weight:700; color: var(--text-light);">₹{{ "{:,.2f}".format(total_price) }}</strong>
            </div>
            <a href="{{ url_for('checkout_details_form') }}" class="btn btn-buy-now py-3 text-center d-block">PROCEED TO CHECKOUT</a>
        </div>
    </div>
    {% endif %}
</div>
"""

CHECKOUT_FORM_BODY = """
<div class="row justify-content-center">
    <div class="col-md-7">
        <div class="card p-5 rounded-0" style="background: var(--bg-card); border: 1px solid var(--border-color);">
            <h2 class="mb-2 text-center" style="font-family:'Cinzel', serif; font-size: 1.8rem;">Secure Transit Destination</h2>
            <p class="text-center text-muted small mb-4 text-uppercase" style="letter-spacing: 2px; font-size: 0.65rem; color: var(--gold-primary) !important;">Step 1 of 2: Vault Delivery Coordinates</p>

            <form method="POST" action="{{ url_for('process_checkout_details') }}">
                <input type="hidden" name="instant_item_id" value="{{ instant_item_id or '' }}">

                <div class="mb-3">
                    <label class="form-label small fw-bold text-uppercase" style="font-size:0.65rem; letter-spacing:1px; color:#BBB;">Client Consignee Name</label>
                    <input type="text" name="customer_name" class="form-control" placeholder="Enter formal legal name" required>
                </div>

                <div class="mb-3">
                    <label class="form-label small fw-bold text-uppercase" style="font-size:0.65rem; letter-spacing:1px; color:#BBB;">Secure Phone Vault Line</label>
                    <input type="tel" name="phone_number" class="form-control" placeholder="e.g. +91 XXXXX XXXXX" required>
                </div>

                <div class="mb-4">
                    <label class="form-label small fw-bold text-uppercase" style="font-size:0.65rem; letter-spacing:1px; color:#BBB;">Complete Secure Physical Address Drop location</label>
                    <textarea name="shipping_address" class="form-control" rows="4" placeholder="House/Apartment structure details, Street, Locality, City, State, Pincode" required></textarea>
                </div>

                <button type="submit" class="btn btn-buy-now py-3">PROCEED TO SECURE CLEARANCE DESK</button>
            </form>
        </div>
    </div>
</div>
"""

PAYMENT_PAGE_BODY = """
<div class="row justify-content-center">
    <div class="col-md-6">
        <div class="card p-5 rounded-0" style="background: var(--bg-card); border: 1px solid var(--border-color);">
            <h2 class="mb-2 text-center" style="font-family:'Cinzel', serif; font-size: 1.8rem;">Valuation Settlement</h2>
            <p class="text-center text-muted small mb-4 text-uppercase" style="letter-spacing: 2px; font-size:0.65rem; color: var(--gold-primary) !important;">Step 2 of 2: Finalize Vault Settlement</p>

            <div class="p-3 text-center mb-4" style="background-color: var(--bg-input); border: 1px solid var(--border-color);">
                <span class="small text-muted text-uppercase d-block mb-1" style="font-size:0.6rem; letter-spacing:1px;">Total Valuation Incurred</span>
                <span class="h3 fw-bold" style="font-family:'Cinzel', serif; color: var(--gold-primary);">₹{{ "{:,.2f}".format(total_price) }}</span>
            </div>

            <form method="POST" action="{{ url_for('process_payment_final') }}">
                <div class="payment-option-card d-flex align-items-start">
                    <input class="form-check-input me-3 mt-1" type="radio" name="payment_method" id="pay_upi" value="UPI" checked>
                    <div>
                        <label class="form-check-label fw-bold d-block" for="pay_upi" style="font-size:0.9rem; color:var(--text-light);">⚡ Instant UPI Settlement Verified</label>
                        <small class="text-muted" style="font-size:0.75rem;">Confirm this configuration after you complete your transaction wireless payment execution transfer.</small>
                    </div>
                </div>

                <div class="payment-option-card d-flex align-items-start">
                    <input class="form-check-input me-3 mt-1" type="radio" name="payment_method" id="pay_cod" value="Cash On Delivery">
                    <div>
                        <label class="form-check-label fw-bold d-block" for="pay_cod" style="font-size:0.9rem; color:var(--text-light);">📦 Insured Cash on Delivery (COD)</label>
                        <small class="text-muted" style="font-size:0.75rem;">Clear balances directly to our courier executive team during shipment transit distribution.</small>
                    </div>
                </div>

                <button type="submit" class="btn btn-buy-now py-3 mt-3 w-100">AUTHENTICATE & COMPLETE DISPATCH</button>
            </form>
        </div>
    </div>
</div>
"""

CUSTOMER_ORDERS_BODY = """
<h2 class="mb-4 text-uppercase" style="font-weight: 600; font-size:1.5rem; letter-spacing:2px;">Your Tracking Registry</h2>
<div class="card p-4 rounded-0 bg-transparent border-0">
    <div class="table-responsive border" style="border-color: var(--border-color) !important;">
        <table class="table table-premium m-0">
            <thead>
                <tr>
                    <th>Order Specimen</th>
                    <th>Date & Time Initialized</th>
                    <th>Payment Route</th>
                    <th>Valuation Amount</th>
                    <th>Status Phase</th>
                    <th class="text-center">Action Vault</th>
                </tr>
            </thead>
            <tbody>
                {% for data in orders_data %}
                <tr>
                    <td><strong class="text-white">{{ data.order.items_summary }}</strong></td>
                    <td class="text-muted small">{{ data.order.created_at.strftime('%Y-%m-%d %H:%M:%S UTC') }}</td>
                    <td><span class="badge bg-dark border text-uppercase" style="font-size:0.6rem; border-color:var(--border-color)!important;">{{ data.order.payment_method }}</span></td>
                    <td style="color:var(--gold-primary); font-weight:600;">₹{{ "{:,.2f}".format(data.order.total_price) }}</td>
                    <td>
                        {% if data.order.status == 'Cancelled' %}
                        <span class="text-danger small fw-bold">🛑 CANCELLED</span>
                        {% elif data.is_eligible %}
                        <span class="text-warning small fw-bold">⏳ PENDING VERIFICATION</span>
                        {% else %}
                        <span class="text-success small fw-bold">🔒 AUTO-CONFIRMED</span>
                        {% endif %}
                    </td>
                    <td class="text-center">
                        {% if data.order.status == 'Cancelled' %}
                        <span class="text-muted small" style="font-size:0.65rem;">TERMINATED</span>
                        {% elif data.is_eligible %}
                        <a href="{{ url_for('cancel_order', order_id=data.order.id) }}" class="btn btn-sm btn-outline-danger rounded-0 fw-bold" style="font-size:0.65rem; padding: 4px 12px;" onclick="return confirm('Are you sure you want to terminate this luxury allocation order?');">CANCEL ORDER</a>
                        {% else %}
                        <span class="text-muted small" style="font-size:0.65rem;">CANCELLATION LOCKED</span>
                        {% endif %}
                    </td>
                </tr>
                {% else %}
                <tr>
                    <td colspan="6" class="text-center text-muted py-5">You haven't initialized any statement orders yet.</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
"""

ADMIN_BODY = """
<div class="admin-font-override">
    <div class="row mb-2">
        <div class="col-12">
            <h2 class="mb-1 text-uppercase" style="font-family:'Inter',sans-serif !important; font-weight:700; letter-spacing:0.5px; font-size:1.6rem;">System Administration Dashboard</h2>
            <p class="text-muted small mb-4" style="font-weight:400; letter-spacing:0.3px;">Real-time management vault, inventory configuration ledger and financial flows.</p>
        </div>
    </div>

    <div class="row">
        <div class="col-md-4">
            <div class="admin-dashboard-card">
                <div class="admin-stat-heading">Vault Inventory Assets</div>
                <div class="admin-stat-value">{{ items|length }} Items</div>
            </div>
        </div>
        <div class="col-md-4">
            <div class="admin-dashboard-card">
                <div class="admin-stat-heading">Transmitted Purchases Log</div>
                <div class="admin-stat-value">{{ orders|length }} Orders</div>
            </div>
        </div>
        <div class="col-md-4">
            <div class="admin-dashboard-card">
                <div class="admin-stat-heading">Gross Valuation Flow</div>
                <div class="admin-stat-value" style="color:var(--gold-primary);">₹{{ "{:,.2f}".format(total_revenue) }}</div>
            </div>
        </div>
    </div>

    <div class="row mt-3">
        <div class="col-md-4 mb-4">
            <div class="card p-4 border-0 bg-white text-dark rounded-0 shadow">
                <h4 class="mb-3 fw-bold text-uppercase" style="font-family:'Inter',sans-serif !important; font-size:0.95rem; letter-spacing:0.5px; color:#111; border-bottom:1px solid #EEE; padding-bottom:10px;">Commit New Specimen</h4>
                <form method="POST" action="{{ url_for('admin_add_item') }}">
                    <div class="mb-3">
                        <label class="form-label small fw-bold" style="color:#444; font-size:0.75rem;">Specimen Product Title</label>
                        <input type="text" name="name" class="form-control bg-light text-dark border" style="padding:10px; font-size:0.85rem;" placeholder="e.g. Heritage Gold Ring" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label small fw-bold" style="color:#444; font-size:0.75rem;">Image Web Address URL</label>
                        <input type="text" name="image_url" class="form-control bg-light text-dark border" style="padding:10px; font-size:0.85rem;" placeholder="https://images.unsplash.com/photo-...">
                    </div>
                    <div class="mb-3">
                        <label class="form-label small fw-bold" style="color:#444; font-size:0.75rem;">Valuation Price (₹)</label>
                        <input type="number" step="0.01" name="price" class="form-control bg-light text-dark border" style="padding:10px; font-size:0.85rem;" placeholder="0.00" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label small fw-bold" style="color:#444; font-size:0.75rem;">Classification Category</label>
                        <select name="category" class="form-select bg-light text-dark border" style="padding:10px; font-size:0.85rem;">
                            <option value="Gold">Gold</option>
                            <option value="Diamond">Diamond</option>
                            <option value="Silver">Silver</option>
                            <option value="Platinum">Platinum</option>
                        </select>
                    </div>
                    <div class="mb-4">
                        <label class="form-label small fw-bold" style="color:#444; font-size:0.75rem;">Artisan Descriptive Text</label>
                        <textarea name="description" class="form-control bg-light text-dark border" style="padding:10px; font-size:0.85rem;" rows="3" placeholder="Enter product specifications..."></textarea>
                    </div>
                    <button type="submit" class="btn btn-dark w-100 rounded-0 py-2 text-uppercase fw-bold" style="font-size:0.75rem; letter-spacing:1px;">COMMIT TO ARCHIVE</button>
                </form>
            </div>
        </div>

        <div class="col-md-8">
            <div class="card border-0 bg-transparent mb-5 rounded-0">
                <h4 class="fw-bold mb-3 text-uppercase" style="font-family:'Inter',sans-serif !important; font-size:0.95rem; letter-spacing:1px; color:var(--gold-primary);">Live System Orders Ledger</h4>
                <div class="table-responsive border" style="border-color: var(--border-color) !important;">
                    <table class="table table-premium m-0">
                        <thead>
                            <tr>
                                <th>Manifest ID</th>
                                <th>Client Profile & Coordinates</th>
                                <th>Purchased Summary</th>
                                <th>Status Phase</th>
                                <th>Valuation</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for order in orders %}
                            <tr>
                                <td><strong class="text-white">#{{ order.id }}</strong></td>
                                <td>
                                    <strong style="color:var(--text-light); font-size:0.9rem;">{{ order.customer_name or 'N/A' }}</strong><br>
                                    <span class="text-muted text-small d-block mt-1" style="font-size:0.75rem;">📱 Phone: {{ order.phone_number or 'N/A' }}</span>
                                    <small class="text-secondary d-block mt-1" style="font-size:0.75rem; line-height:1.4; color:#888 !important;">📍 Address: {{ order.shipping_address or 'N/A' }}</small>
                                </td>
                                <td><span style="font-size:0.85rem; color:#C9C9CE;">{{ order.items_summary }}</span></td>
                                <td>
                                    {% if order.status == 'Cancelled' %}
                                    <span class="badge rounded-0 px-2 py-1 text-uppercase bg-danger text-white" style="font-size:0.6rem; letter-spacing:0.5px;">🛑 CANCELLED</span>
                                    {% else %}
                                    <span class="badge border rounded-0 px-2 py-1 text-uppercase text-light bg-dark" style="font-size:0.6rem; letter-spacing:0.5px; border-color:var(--border-color) !important;">
                                        {{ order.status }}
                                    </span>
                                    {% endif %}
                                </td>
                                <td class="fw-bold" style="color: var(--gold-primary);">₹{{ "{:,.2f}".format(order.total_price) }}</td>
                            </tr>
                            {% else %}
                            <tr>
                                <td colspan="5" class="text-center text-muted py-5">No active client orders registered in the registry log database.</td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>

            <div class="card border-0 bg-transparent rounded-0">
                <h4 class="fw-bold mb-3 text-uppercase" style="font-family:'Inter',sans-serif !important; font-size:0.95rem; letter-spacing:1px; color:var(--gold-primary);">Archived Showroom Stock Inventory</h4>
                <div class="table-responsive border" style="border-color: var(--border-color) !important;">
                    <table class="table table-premium m-0">
                        <thead>
                            <tr>
                                <th>Preview</th>
                                <th>Specimen Title Name</th>
                                <th>Category</th>
                                <th>Price Tag</th>
                                <th class="text-center">Action Vault</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for item in items %}
                            <tr>
                                <td><img src="{{ item.image_url }}" style="width:45px; height:45px; object-fit:cover; border:1px solid var(--border-color);"></td>
                                <td><strong class="text-white">{{ item.name }}</strong></td>
                                <td><span class="text-uppercase small" style="font-size:0.7rem; color:var(--gold-primary);">{{ item.category }}</span></td>
                                <td class="fw-bold text-light">₹{{ "{:,.2f}".format(item.price) }}</td>
                                <td class="text-center">
                                    <a href="{{ url_for('admin_delete_item', item_id=item.id) }}" class="btn btn-sm btn-outline-danger rounded-0" style="font-size:0.65rem; padding: 4px 12px; font-weight:600; letter-spacing:0.5px;">PURGE</a>
                                </td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</div>
"""


def render_page(body_content, **kwargs):
    full_html = HEADER_PART + body_content + FOOTER_PART
    return render_template_string(full_html, **kwargs)


# ==================== CONTROLLER ROUTING LOGIC ====================

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('admin_panel')) if session.get('is_admin') else redirect(url_for('shop'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['is_admin'] = user.is_admin
            session['cart'] = []
            flash('Authenticated successfully. System online.', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid entry parameters.', 'error')

    return render_page(LOGIN_BODY)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        if User.query.filter_by(username=username).first():
            flash('Target email identifier already allocated.', 'error')
        else:
            hashed_pw = generate_password_hash(password)
            new_user = User(username=username, password=hashed_pw, is_admin=False)
            db.session.add(new_user)
            db.session.commit()
            flash('Client dossier built. Account ready.', 'success')
            return redirect(url_for('login'))

    return render_page(REGISTER_BODY)


@app.route('/shop')
def shop():
    if 'user_id' not in session or session.get('is_admin'):
        return redirect(url_for('login'))
    items = Item.query.all()
    return render_page(SHOP_BODY, items=items)


@app.route('/cart/add/<int:item_id>', methods=['POST'])
def add_to_cart(item_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    cart_list = list(session.get('cart', []))
    cart_list.append(item_id)
    session['cart'] = cart_list

    flash('Item securely packed into selection bag portfolio.', 'success')
    return redirect(url_for('shop'))


@app.route('/cart')
def view_cart():
    if 'user_id' not in session or session.get('is_admin'):
        return redirect(url_for('login'))

    cart_ids = session.get('cart', [])
    cart_items = []
    total_price = 0.0

    for i in cart_ids:
        item = db.session.get(Item, i)
        if item:
            cart_items.append(item)
            total_price += item.price

    return render_page(CART_BODY, cart_items=cart_items, total_price=total_price)


@app.route('/cart/remove/<int:item_index>')
def remove_from_cart(item_index):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    cart_list = list(session.get('cart', []))
    if 0 <= item_index < len(cart_list):
        cart_list.pop(item_index)
        session['cart'] = cart_list
        flash('Item removed from active selection.', 'success')

    return redirect(url_for('view_cart'))


# ==================== ACTIVE USER TRACKING ENGINE ROUTES ====================

@app.route('/my-orders')
def view_orders():
    if 'user_id' not in session or session.get('is_admin'):
        return redirect(url_for('login'))

    user_orders = Order.query.filter_by(user_id=session['user_id']).order_by(Order.created_at.desc()).all()

    orders_data = []
    for order in user_orders:
        # Check if the order was placed less than 24 hours ago
        time_difference = datetime.utcnow() - order.created_at
        is_eligible = time_difference < timedelta(hours=24)
        orders_data.append({
            'order': order,
            'is_eligible': is_eligible
        })

    return render_page(CUSTOMER_ORDERS_BODY, orders_data=orders_data)


@app.route('/order/cancel/<int:order_id>')
def cancel_order(order_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    order = db.session.get(Order, order_id)
    if order and order.user_id == session['user_id']:
        # Security lock verification check
        time_difference = datetime.utcnow() - order.created_at
        if time_difference < timedelta(hours=24):
            # Soft cancel: mark status instead of deleting from db
            order.status = 'Cancelled'
            db.session.commit()
            flash('Your order has been cancelled successfully.', 'success')
        else:
            flash('Cancellation failed: Order has automatically locked and confirmed after the 24-hour window.',
                  'error')
    else:
        flash('Order statement context target missing.', 'error')

    return redirect(url_for('view_orders'))


# ==================== ADVANCED CHECKOUT STEPS ====================

@app.route('/checkout/details')
def checkout_details_form():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_page(CHECKOUT_FORM_BODY, instant_item_id=None)


@app.route('/checkout/instant/<int:item_id>')
def instant_checkout_form(item_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_page(CHECKOUT_FORM_BODY, instant_item_id=item_id)


@app.route('/checkout/process-details', methods=['POST'])
def process_checkout_details():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    session['checkout_name'] = request.form['customer_name']
    session['checkout_phone'] = request.form['phone_number']
    session['checkout_address'] = request.form['shipping_address']

    instant_id = request.form.get('instant_item_id')
    if instant_id:
        session['checkout_instant_id'] = instant_id
        item = db.session.get(Item, int(instant_id))
        total = item.price if item else 0.0
    else:
        session['checkout_instant_id'] = None
        cart_ids = session.get('cart', [])
        total = sum([db.session.get(Item, i).price for i in cart_ids if db.session.get(Item, i)])

    return render_page(PAYMENT_PAGE_BODY, total_price=total)


@app.route('/checkout/process-payment', methods=['POST'])
def process_payment_final():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    payment_method = request.form.get('payment_method')
    instant_id = session.get('checkout_instant_id')

    if instant_id:
        item = db.session.get(Item, int(instant_id))
        if not item:
            flash('Error validating chosen artifact catalog record.', 'error')
            return redirect(url_for('shop'))
        summary_text = item.name
        total = item.price
    else:
        cart_ids = session.get('cart', [])
        if not cart_ids:
            flash('Your cart portfolio log contains zero assets.', 'error')
            return redirect(url_for('shop'))
        names = []
        total = 0.0
        for i in cart_ids:
            item = db.session.get(Item, i)
            if item:
                names.append(item.name)
                total += item.price
        summary_text = ", ".join(names)

    new_order = Order(
        user_id=session['user_id'],
        items_summary=summary_text,
        total_price=total,
        customer_name=session.get('checkout_name'),
        phone_number=session.get('checkout_phone'),
        shipping_address=session.get('checkout_address'),
        payment_method=payment_method,
        status='Pending Verification',
        created_at=datetime.utcnow()
    )

    db.session.add(new_order)
    db.session.commit()

    if not instant_id:
        session['cart'] = []
    session.pop('checkout_name', None)
    session.pop('checkout_phone', None)
    session.pop('checkout_address', None)
    session.pop('checkout_instant_id', None)

    flash('Your order has been placed successfully! The dealer will call you within 24 hours.', 'success')
    return redirect(url_for('view_orders'))


# ==================== MASTER ADMIN VAULT SYSTEMS ====================

@app.route('/admin')
def admin_panel():
    if 'user_id' not in session or not session.get('is_admin'):
        flash('Restricted Administrative Clearance Required.', 'error')
        return redirect(url_for('login'))

    items = Item.query.all()
    orders = Order.query.all()

    # Only calculate revenue for orders that haven't been cancelled
    total_revenue = sum([o.total_price for o in orders if o.status != 'Cancelled'])

    return render_page(ADMIN_BODY, items=items, orders=orders, total_revenue=total_revenue)


@app.route('/admin/add', methods=['POST'])
def admin_add_item():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    name = request.form['name']
    price = float(request.form['price'])
    category = request.form['category']
    description = request.form['description']
    image_url = request.form['image_url']

    new_item = Item(name=name, price=price, category=category, description=description, image_url=image_url)
    db.session.add(new_item)
    db.session.commit()
    flash('Vault system portfolio item written securely.', 'success')
    return redirect(url_for('admin_panel'))


@app.route('/admin/delete/<int:item_id>')
def admin_delete_item(item_id):
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    item = db.session.get(Item, item_id)
    if item:
        db.session.delete(item)
        db.session.commit()
        flash('Vault item record permanently purged.', 'success')
    return redirect(url_for('admin_panel'))


@app.route('/logout')
def logout():
    session.clear()
    flash('Security environment variables flushed. Session closed.', 'success')
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)
