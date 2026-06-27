# Gram Tarakki Foundation — Domain Redirect Page

A professional, animated redirect page built with **Python Flask** to inform visitors that **Gram Tarakki Foundation** has moved from `gtfoundations.in` to `gramtarakkifoundation.org`.

---

## ✨ Features

- **Beautiful Animated UI** — Floating background shapes, leaf decorations, and smooth entrance animations
- **Brand Consistent** — Uses the official Gram Tarakki Foundation color palette
- **Auto-Redirect** — Automatically redirects visitors to the new domain after 15 seconds
- **Progress Bar** — Visual countdown progress indicator
- **Responsive Design** — Fully optimized for mobile, tablet, and desktop
- **Catch-All Routing** — Any URL path on the old domain shows the redirect page
- **SEO Friendly** — Proper meta tags and semantic HTML

---

## 📂 Project Structure

```
redirect_page/
├── app.py                  # Flask application
├── requirements.txt        # Python dependencies
├── favicon.ico             # Website favicon
├── logo.png                # Foundation logo
├── README.md
├── .gitignore
└── templates/
    └── redirect.html       # Redirect page template
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd redirect_page
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**

   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **Linux/macOS:**
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   ```
   http://localhost:5000
   ```

---

## 🌐 Deployment (Production)

For production deployment, use **Gunicorn** (Linux/macOS):

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

Or with **Waitress** on Windows:

```bash
pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 app:app
```

---

## 🎨 Brand Colors

| Color             | Hex       | Usage               |
|-------------------|-----------|----------------------|
| Earth Green       | `#2C7A4B` | Primary brand color  |
| Warm Terracotta   | `#D9733B` | Accent color         |
| Soft Beige        | `#F6F2EC` | Background           |
| Dark Text         | `#1F2D2E` | Headings             |
| Light Text        | `#5A6C6D` | Body text            |

---

## 📜 License

© 2026 Gram Tarakki Foundation. All rights reserved.
