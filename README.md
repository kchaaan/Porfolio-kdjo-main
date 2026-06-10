# KD & JO Portfolio Hub

A modern, dark purple cyber-tech Flask portfolio website for **Khristian Dera** and **James Obra**.

## Features
- Dark purple glassmorphism cyber-tech design
- Animated hero with Typed.js typing effect
- Dual developer profile cards
- About page with timeline
- Animated skill progress bars + circular indicators
- Project showcase cards
- AI Career Assistant (Skill Recommendation, Resume Analyzer, Project Idea Generator)
- Contact form
- Fully responsive (mobile, tablet, desktop)
- Particle background, AOS scroll animations, glow effects

## Setup & Installation

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your OpenAI API key
```bash
# Windows
set OPENAI_API_KEY=your-api-key-here

# Mac/Linux
export OPENAI_API_KEY=your-api-key-here
```

> If you don't have an OpenAI API key, the AI page will still load but AI features will return an error message. All other pages work without it.

### 3. Run the app
```bash
python app.py
```

Open your browser at: **http://127.0.0.1:5000**

## Project Structure
```
portfolio/
├── app.py                  # Flask backend
├── requirements.txt
├── templates/
│   ├── base.html           # Base layout (navbar, footer)
│   ├── index.html          # Home page
│   ├── about.html          # About page
│   ├── skills.html         # Skills page
│   ├── projects.html       # Projects page
│   ├── ai.html             # AI Assistant page
│   └── contact.html        # Contact page
└── static/
    ├── css/style.css       # Main stylesheet
    ├── js/script.js        # Main JavaScript
    └── images/             # Add your images here
```

## Deployment

### Render / Railway
1. Push to GitHub
2. Connect repo to Render or Railway
3. Set `OPENAI_API_KEY` as an environment variable

### PythonAnywhere
1. Upload files
2. Set up a new web app with Flask
3. Point WSGI to `app.py`

## Tech Stack
- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Tailwind CSS, JavaScript
- **Libraries**: AOS, Font Awesome, Typed.js
- **AI**: OpenAI API (gpt-3.5-turbo)
