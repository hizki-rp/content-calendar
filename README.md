# 📅 Content Calendar Generator

A beautiful, full-stack web application that generates AI-powered 7-day content calendars for content creators. Beat creator's block with personalized content ideas across 10+ categories including Fitness, Tech, Cooking, Marketing, and more.

![Tech Stack](https://img.shields.io/badge/React-18.2-blue)
![Tech Stack](https://img.shields.io/badge/Django-5.0-green)
![Tech Stack](https://img.shields.io/badge/TailwindCSS-3.4-purple)

## ✨ Features

- 🎨 **Beautiful UI** - Modern, responsive design with Tailwind CSS and shadcn/ui
- 🚀 **10+ Categories** - Fitness, Tech, Cooking, Marketing, Personal Development, Travel, Photography, Finance, Parenting, Gardening
- 📥 **Free Downloads** - Export your content calendar as PDF or CSV
- ⚡ **Fast & Free** - No signup required, instant generation
- 🎭 **Smooth Animations** - Powered by Framer Motion for delightful UX
- 📱 **Fully Responsive** - Works perfectly on all devices

## 🛠️ Tech Stack

### Frontend
- **React 18** - Modern UI library
- **Vite** - Lightning-fast build tool
- **Tailwind CSS** - Utility-first CSS framework
- **shadcn/ui** - Beautiful, accessible component library
- **Radix UI** - Unstyled, accessible components
- **Framer Motion** - Smooth animations
- **Axios** - HTTP client for API calls
- **Lucide React** - Beautiful icon library

### Backend
- **Django 5.0** - High-level Python web framework
- **Django REST Framework** - Powerful toolkit for building APIs
- **WeasyPrint** - PDF generation from HTML
- **django-cors-headers** - CORS support

### Deployment (Free Options)
- **Frontend**: Vercel, Netlify, or Cloudflare Pages
- **Backend**: Render, Railway, or Fly.io
- **Database**: SQLite (dev) or PostgreSQL (production)

## 📁 Project Structure

```
content-calendar/
├── backend/                # Django backend
│   ├── contentgen/        # Django project settings
│   ├── generator/         # Main app
│   │   ├── content_ideas.py   # Content data
│   │   ├── models.py          # Database models
│   │   ├── views.py           # API endpoints
│   │   ├── urls.py            # URL routing
│   │   └── templates/         # PDF templates
│   ├── requirements.txt   # Python dependencies
│   └── manage.py          # Django management
│
└── frontend/              # React frontend
    ├── src/
    │   ├── components/    # React components
    │   │   ├── ui/        # shadcn/ui components
    │   │   ├── CategorySelector.jsx
    │   │   └── ContentPlan.jsx
    │   ├── lib/           # Utilities
    │   ├── App.jsx        # Main app component
    │   ├── main.jsx       # Entry point
    │   └── index.css      # Global styles
    ├── package.json       # Node dependencies
    └── vite.config.js     # Vite configuration
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.10+** - [Download](https://www.python.org/downloads/)
- **Node.js 18+** - [Download](https://nodejs.org/)
- **pip** - Python package manager
- **npm** or **yarn** - Node package manager

### Backend Setup

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv

   # Activate on Linux/Mac:
   source venv/bin/activate

   # Activate on Windows:
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (optional, for Django admin):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

   The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your API URL
   ```

4. **Start the development server:**
   ```bash
   npm run dev
   ```

   The app will be available at `http://localhost:5173`

## 🌐 API Endpoints

### Health Check
```
GET /api/health/
```
Returns API health status.

### Get Categories
```
GET /api/categories/
```
Returns list of all available content categories.

### Generate Content Plan
```
POST /api/generate/
Content-Type: application/json

{
  "category": "Fitness"
}
```
Returns a 7-day content plan for the specified category.

### Download PDF
```
GET /api/download/pdf/?category=Fitness
```
Downloads the content plan as a PDF file.

### Download CSV
```
GET /api/download/csv/?category=Fitness
```
Downloads the content plan as a CSV file.

## 🚢 Deployment

### Deploy Frontend to Vercel (Free)

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Deploy:**
   ```bash
   cd frontend
   vercel --prod
   ```

3. **Set environment variables in Vercel dashboard:**
   - `VITE_API_URL` - Your backend API URL

### Deploy Backend to Render (Free)

1. **Create a new Web Service on [Render](https://render.com/)**

2. **Connect your GitHub repository**

3. **Configure settings:**
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn contentgen.wsgi:application`
   - **Environment Variables:**
     - `SECRET_KEY` - Your Django secret key
     - `DEBUG` - `False`
     - `ALLOWED_HOSTS` - Your render URL

4. **Deploy!**

### Alternative: Deploy to Railway

1. **Install Railway CLI:**
   ```bash
   npm install -g @railway/cli
   ```

2. **Deploy backend:**
   ```bash
   cd backend
   railway login
   railway init
   railway up
   ```

3. **Deploy frontend:**
   ```bash
   cd frontend
   railway init
   railway up
   ```

## 🎨 Customization

### Add New Categories

Edit `backend/generator/content_ideas.py`:

```python
IDEAS = {
    "Your Category": [
        "Day 1 idea...",
        "Day 2 idea...",
        # ... 7 days total
    ],
    # Add more categories...
}
```

### Customize Styles

Edit `frontend/src/index.css` to change:
- Color scheme (CSS variables)
- Fonts
- Spacing
- Animations

### Add New Components

Use shadcn/ui CLI to add more components:

```bash
cd frontend
npx shadcn-ui@latest add [component-name]
```

## 💳 Monetization (Optional)

The app includes commented-out Stripe integration. To enable paid downloads:

1. **Sign up for [Stripe](https://stripe.com/)**

2. **Create a product** for PDF/CSV downloads

3. **Add Stripe keys to `.env`:**
   ```
   STRIPE_SECRET_KEY=sk_test_...
   STRIPE_PUBLISHABLE_KEY=pk_test_...
   ```

4. **Update frontend** to use Stripe Checkout

5. **Update backend** to verify payments before allowing downloads

## 🐛 Troubleshooting

### Backend Issues

**Error: `weasyprint` installation fails**
- Install system dependencies first:
  ```bash
  # Ubuntu/Debian
  sudo apt-get install python3-dev python3-pip python3-setuptools python3-wheel python3-cffi libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev shared-mime-info

  # macOS
  brew install python3 cairo pango gdk-pixbuf libffi
  ```

**CORS errors**
- Make sure frontend URL is in `CORS_ALLOWED_ORIGINS` in `settings.py`

### Frontend Issues

**`npm install` fails**
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` and `package-lock.json`, then reinstall

**API requests fail**
- Check `.env` has correct `VITE_API_URL`
- Ensure backend is running on the correct port

## 📝 License

MIT License - feel free to use this project for personal or commercial purposes!

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📧 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/content-calendar/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/content-calendar/discussions)

## 🌟 Acknowledgments

- Built with [Django](https://www.djangoproject.com/)
- UI components from [shadcn/ui](https://ui.shadcn.com/)
- Icons from [Lucide](https://lucide.dev/)
- Animations by [Framer Motion](https://www.framer.com/motion/)

---

**Made with ❤️ for content creators**

Start generating content calendars now and never face creator's block again! 🚀
