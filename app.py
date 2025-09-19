"""
AI Story Generator - Flask Application
A simple web app that generates creative stories using Google Gemini API
"""

import os
import google.generativeai as genai
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Configure Gemini API
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in environment variables")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-pro')

def generate_story(prompt):
    """
    Generate a creative story using Google Gemini API
    
    Args:
        prompt (str): User's story prompt/topic
        
    Returns:
        str: Generated story text
    """
    try:
        # Create a more detailed prompt for better story generation
        enhanced_prompt = f"""
        Write a creative and engaging story based on this prompt: "{prompt}"
        
        Requirements:
        - Make it 300-500 words long
        - Include interesting characters and plot development
        - Use descriptive language and vivid imagery
        - Make it engaging and well-structured
        - End with a satisfying conclusion
        
        Story:
        """
        
        # Generate content using Gemini
        response = model.generate_content(enhanced_prompt)
        return response.text
        
    except Exception as e:
        print(f"Error generating story: {str(e)}")
        raise Exception("Failed to generate story. Please try again.")

@app.route('/')
def index():
    """
    Home page - displays the story generator form
    """
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    """
    Handle story generation request
    """
    try:
        # Get user input from form
        user_prompt = request.form.get('story_prompt', '').strip()
        
        # Validate input
        if not user_prompt:
            flash('Please enter a story prompt!', 'error')
            return redirect(url_for('index'))
        
        if len(user_prompt) < 3:
            flash('Please enter a more detailed prompt (at least 3 characters).', 'error')
            return redirect(url_for('index'))
        
        # Generate story
        generated_story = generate_story(user_prompt)
        
        # Pass data to result template
        return render_template('result.html', 
                             original_prompt=user_prompt,
                             generated_story=generated_story)
        
    except Exception as e:
        flash(f'Error generating story: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/new')
def new_story():
    """
    Redirect to home page for generating a new story
    """
    return redirect(url_for('index'))

@app.errorhandler(404)
def not_found(error):
    """
    Handle 404 errors
    """
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """
    Handle 500 errors
    """
    flash('An internal error occurred. Please try again.', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Run the Flask app
    print("Starting AI Story Generator...")
    print("Make sure you have set your GEMINI_API_KEY in the .env file")
    app.run(debug=True, host='0.0.0.0', port=5000)
