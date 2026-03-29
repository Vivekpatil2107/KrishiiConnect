# KrishiiConnect

A Django-based e-commerce platform connecting farmers directly with consumers for fresh agricultural products (vegetables, grains, fruits, and more).

## Features

- **Farmer Dashboard**: Upload and manage products
- **Consumer Dashboard**: Browse products and place orders
- **OTP Authentication**: Secure email-based verification
- **Payment Integration**: Razorpay payment gateway
- **Order Management**: Track orders with delivery OTP verification
- **Chatbot Support**: N8N webhook integration
- **Farmer Network**: Follow farmers and view their profiles
- **Product Reviews**: Rate and review purchased items

## Tech Stack

- **Backend**: Django 5.2.10
- **Database**: SQLite3 (development) / PostgreSQL (production)
- **Frontend**: HTML, CSS, JavaScript
- **Payment**: Razorpay
- **Email**: Gmail SMTP
- **Deployment**: Ready for Heroku, Railway, or cloud platforms

## Installation & Setup

### Prerequisites
- Python 3.13+
- pip (Python package manager)
- Virtual environment tool

### Local Development

1. **Clone the repository**
```bash
git clone https://github.com/Vivekpatil2107/KrishiiConnect.git
cd krishiconnect
```

2. **Create and activate virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Create .env file** (copy and fill in your credentials)
```bash
cp .env.example .env
```

Add to `.env`:
```
EMAIL_HOST_PASSWORD=your_gmail_app_password
RAZORPAY_KEY_ID=your_razorpay_key_id
RAZORPAY_KEY_SECRET=your_razorpay_key_secret
RAZORPAY_WEBHOOK_SECRET=your_webhook_secret
```

5. **Run migrations**
```bash
python krishiconnect/manage.py migrate
```

6. **Create superuser (admin)**
```bash
python krishiconnect/manage.py createsuperuser
```

7. **Start development server**
```bash
python krishiconnect/manage.py runserver
```

Access at: `http://localhost:8000`

## Gmail Configuration (for OTP emails)

1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Enable 2-Factor Authentication
3. Generate an **App Password** for Django
4. Add to `.env` as `EMAIL_HOST_PASSWORD`

## Deployment Options

### Option 1: Railway (Recommended - Easiest)
- Supports Python/Django automatically
- Free tier available
- PostgreSQL addon for production database
- Click-to-deploy from GitHub

### Option 2: Heroku
- Heroku Dyno for app server
- Add PostgreSQL addon
- Free tier available
- Deploy via Git push

### Option 3: PythonAnywhere
- Python hosting platform
- Web app configuration via dashboard
- MySQL/PostgreSQL available
- Good for beginners

### Option 4: DigitalOcean / AWS
- Full control
- Requires server setup (Ubuntu/Linux)
- Using Gunicorn + Nginx
- Production-grade reliability

### Option 5: Render
- Modern alternative to Heroku
- Free tier with PostgreSQL
- Auto-deploys on GitHub push

## Production Checklist

- [ ] Set `DEBUG = False` in settings.py
- [ ] Add production domain to `ALLOWED_HOSTS`
- [ ] Use PostgreSQL instead of SQLite
- [ ] Set up environment variables securely
- [ ] Configure static files with WhiteNoise or CDN
- [ ] Set up HTTPS/SSL certificate
- [ ] Configure email with proper domain
- [ ] Set `SECRET_KEY` to secure random value
- [ ] Use Gunicorn/WSGI server (not Django development server)

## Project Structure

```
krishiconnect/
├── account/          # User authentication & OTP
├── farmer/           # Farmer dashboard & product management
├── consumer/         # Consumer dashboard & orders
├── krishiconnect/    # Project settings
├── media/            # Product images & uploads
├── templates/        # HTML templates
├── static/           # CSS, JavaScript, translations
├── manage.py         # Django management
└── db.sqlite3        # Development database
```

## API Endpoints

- `/` - Home page
- `/account/login/` - User login
- `/account/signup/` - User registration
- `/farmer/dashboard/` - Farmer dashboard
- `/consumer/dashboard/` - Consumer dashboard
- `/admin/` - Django admin panel

## Troubleshooting

**Email not sending?**
- Check `.env` file has correct Gmail app password
- Verify Gmail account has 2FA enabled
- Check Django log for SMTP errors

**Static files not loading?**
- Run: `python manage.py collectstatic`
- In production, use WhiteNoise middleware

**Database migrations fail?**
- Delete existing migrations except `0001_initial.py`
- Delete `db.sqlite3`
- Run `python manage.py migrate` again

## License

Private project - Krishi Connect

## Support

For issues or questions, contact the development team.
