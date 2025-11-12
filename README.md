# 🐍 Flask Blog Project (Adding Styling) - Day 59

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-2.3.2-blue)](https://flask.palletsprojects.com/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/yourusername/flask-blog/graphs/commit-activity)

This is a fully functional blog website built with Flask, featuring dynamic content loading, responsive design, and clean templating.

## 📋 Table of Contents
- [Project Overview](#-project-overview)
- [Features](#-features)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Running the Application](#running-the-application)
- [Project Structure](#-project-structure)
- [Templates](#-templates)
- [Static Files](#-static-files)
- [Contributing](#-contributing)

## 🎯 Project Overview

This Flask-based blog application serves as a personal blogging platform with the following key components:
- Dynamic blog post rendering
- Responsive design for all devices
- Clean and modern UI with Bootstrap
- Easy content management through JSON
- Multiple pages including Home, About, and Contact

## ✨ Features

- **Dynamic Content Loading**: Blog posts are loaded from a JSON file
- **Responsive Design**: Works on mobile, tablet, and desktop
- **Clean Templating**: Uses Jinja2 templating engine for HTML
- **Modern UI**: Built with Bootstrap for a professional look
- **Easy to Customize**: Simple structure for adding new features

## 🛠 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/flask-blog.git
   cd flask-blog
   ```

2. **Set up a virtual environment (recommended)**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Start the Flask development server:
```bash
  python main.py
```

The application will be available at `http://127.0.0.1:5001`

## 📁 Project Structure

```
.
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
├── static/              # Static files (CSS, JS, images)
│   ├── assets/          # Images and favicon
│   ├── css/             # Stylesheets
│   └── js/              # JavaScript files
├── templates/           # HTML templates
│   ├── about.html       # About page
│   ├── contact.html     # Contact page
│   ├── footer.html      # Footer template
│   ├── header.html      # Header template
│   ├── index.html       # Home page
│   └── post.html        # Individual blog post page
└── static/blog-data.txt # Blog posts data (JSON)
```

## 🎨 Templates

The application uses the following templates:
- `base.html`: Base template with common structure
- `index.html`: Home page showing all blog posts
- `post.html`: Individual blog post view
- `about.html`: About page
- `contact.html`: Contact page
- `header.html`: Header component
- `footer.html`: Footer component

## 🖼️ Static Files

- **CSS**: Custom styles in `static/css/styles.css`
- **JavaScript**: Custom scripts in `static/js/scripts.js`
- **Images**: Stored in `static/assets/img/`
- **Favicon**: `static/assets/favicon.ico`

## 🤝 Contributing

Contributions are welcome! Here's how you can contribute:

1. Fork the repository
2. Create a new branch (git checkout -b feature/amazing-feature)
3. Commit your changes (git commit -m 'Add some amazing feature')
4. Push to the branch (git push origin feature/amazing-feature)
5. Open a Pull Request

---

<div align="center">
  Made with ❤️ and ☕ by <b>Krish</b>
</div>