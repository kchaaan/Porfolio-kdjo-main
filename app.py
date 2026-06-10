from flask import Flask, render_template, request, jsonify
from flask_mail import Mail, Message
from openai import OpenAI
import os

app = Flask(__name__)

# Email Configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('EMAIL_USER')

mail = Mail(app)

# OpenAI client - set your API key in environment variable OPENAI_API_KEY
def get_openai_client():
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return None
    return OpenAI(api_key=api_key)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/skills')
def skills():
    return render_template('skills.html')

@app.route('/ai-advisor')
def ai_advisor():
    return render_template('ai-advisor.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/api/skill-recommendation', methods=['POST'])
def skill_recommendation():
    client = get_openai_client()
    if not client:
        return jsonify({"result": "AI service unavailable. Please set your OPENAI_API_KEY environment variable."})
    
    data = request.get_json()
    goal = data.get('goal', '')
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a career advisor for tech professionals. Provide structured skill recommendations."},
                {"role": "user", "content": f"I want to become a {goal}. Give me: 1) Recommended Skills (list 5), 2) Learning Roadmap (3 phases), 3) Technologies to Learn (list 5). Format clearly with headers."}
            ],
            max_tokens=500
        )
        return jsonify({"result": response.choices[0].message.content})
    except Exception as e:
        return jsonify({"result": f"AI service unavailable. Please set your OpenAI API key. Error: {str(e)}"})

@app.route('/api/resume-analyzer', methods=['POST'])
def resume_analyzer():
    client = get_openai_client()
    if not client:
        return jsonify({"result": "AI service unavailable. Please set your OPENAI_API_KEY environment variable."})
    
    resume_text = request.form.get('resume_text', '')
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional resume reviewer for IT and software development roles."},
                {"role": "user", "content": f"Analyze this resume and provide: 1) Key Strengths, 2) Missing Skills, 3) Improvement Tips. Resume: {resume_text}"}
            ],
            max_tokens=500
        )
        return jsonify({"result": response.choices[0].message.content})
    except Exception as e:
        return jsonify({"result": f"AI service unavailable. Please set your OpenAI API key. Error: {str(e)}"})

@app.route('/api/project-ideas', methods=['POST'])
def project_ideas():
    client = get_openai_client()
    if not client:
        return jsonify({"result": "AI service unavailable. Please set your OPENAI_API_KEY environment variable."})
    
    data = request.get_json()
    level = data.get('level', 'beginner')
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a creative software project idea generator for IT students."},
                {"role": "user", "content": f"Generate 3 {level} level project ideas for IT students. For each: Project Name, Description (2 sentences), Technologies Needed. Make them practical and impressive."}
            ],
            max_tokens=500
        )
        return jsonify({"result": response.choices[0].message.content})
    except Exception as e:
        return jsonify({"result": f"AI service unavailable. Please set your OpenAI API key. Error: {str(e)}"})

@app.route('/api/contact', methods=['POST'])
def contact_form():
    data = request.get_json()
    name = data.get('name', '')
    email = data.get('email', '')
    message = data.get('message', '')
    
    try:
        # Send email to your inbox
        msg = Message(
            subject=f'New Contact Form Message from {name}',
            recipients=[os.environ.get('EMAIL_USER')],
            body=f"""Hello,

You have a new message from your portfolio contact form:

Name: {name}
Email: {email}
Message:
{message}

Best regards,
Your Portfolio Contact Form"""
        )
        mail.send(msg)
        print(f"Email sent successfully from {email}")
        return jsonify({"success": True, "message": "Thank you! Your message has been sent to my email."})
    except Exception as e:
        print(f"Error sending email: {str(e)}")
        return jsonify({"success": False, "message": f"Error sending message: {str(e)}"})

if __name__ == '__main__':
    app.run(debug=True)
