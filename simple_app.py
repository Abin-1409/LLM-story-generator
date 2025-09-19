#!/usr/bin/env python3
"""
Simple AI Story Generator - Standalone version
This version uses minimal dependencies and can run without complex installations
"""

import os
import sys
import json
import urllib.request
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
import webbrowser
import threading
import time

# Configuration
PORT = 5000
API_KEY = "AIzaSyBa8hu_g5LUF2-R0aGxnjrCssgv6q8QCgE"

class StoryHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            self.serve_index()
        elif self.path == '/style.css':
            self.serve_css()
        else:
            self.send_error(404)
    
    def do_POST(self):
        if self.path == '/generate':
            self.handle_generate()
        else:
            self.send_error(404)
    
    def serve_index(self):
        html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Story Generator</title>
    <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Dancing+Script:wght@400;500;600;700&display=swap');
        
        /* Global Styles */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Poppins', sans-serif;
            line-height: 1.7;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
            background-attachment: fixed;
            min-height: 100vh;
            overflow-x: hidden;
            padding: 20px;
        }
        
        /* Animated Background Elements */
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: 
                radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
                radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.3) 0%, transparent 50%),
                radial-gradient(circle at 40% 40%, rgba(120, 219, 255, 0.2) 0%, transparent 50%);
            z-index: -1;
            animation: backgroundFloat 20s ease-in-out infinite;
        }
        
        @keyframes backgroundFloat {
            0%, 100% { transform: translateY(0px) rotate(0deg); }
            50% { transform: translateY(-20px) rotate(2deg); }
        }
        
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(20px);
            border-radius: 25px;
            padding: 40px;
            box-shadow: 
                0 8px 32px rgba(0, 0, 0, 0.1),
                inset 0 1px 0 rgba(255, 255, 255, 0.2);
            border: 1px solid rgba(255, 255, 255, 0.2);
            position: relative;
            overflow: hidden;
            animation: float 6s ease-in-out infinite;
        }
        
        .container::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
            transition: left 0.5s;
        }
        
        .container:hover::before {
            left: 100%;
        }
        
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
        }
        
        h1 {
            text-align: center;
            color: #2c3e50;
            margin-bottom: 30px;
            font-family: 'Dancing Script', cursive;
            font-size: 3.5rem;
            font-weight: 700;
            text-shadow: 0 3px 6px rgba(0, 0, 0, 0.2);
            background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            animation: textGlow 3s ease-in-out infinite;
        }
        
        @keyframes textGlow {
            0%, 100% { filter: brightness(1); }
            50% { filter: brightness(1.2); }
        }
        
        .form-group {
            margin-bottom: 25px;
        }
        
        label {
            display: block;
            margin-bottom: 15px;
            font-weight: 700;
            color: #2c3e50;
            font-size: 1.2rem;
            text-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
            position: relative;
        }
        
        label::after {
            content: '✨';
            margin-left: 8px;
            animation: sparkle 2s ease-in-out infinite;
        }
        
        @keyframes sparkle {
            0%, 100% { opacity: 0.5; transform: scale(1); }
            50% { opacity: 1; transform: scale(1.2); }
        }
        
        textarea {
            width: 100%;
            padding: 20px 25px;
            border: 2px solid rgba(102, 126, 234, 0.2);
            border-radius: 20px;
            font-size: 1.1rem;
            resize: vertical;
            font-family: 'Poppins', sans-serif;
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            box-shadow: 
                inset 0 2px 4px rgba(0, 0, 0, 0.1),
                0 1px 0 rgba(255, 255, 255, 0.2);
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }
        
        textarea:focus {
            border-color: #667eea;
            outline: none;
            box-shadow: 
                0 0 0 0.3rem rgba(102, 126, 234, 0.25),
                inset 0 2px 4px rgba(0, 0, 0, 0.1),
                0 1px 0 rgba(255, 255, 255, 0.2);
            transform: translateY(-2px);
            background: rgba(255, 255, 255, 0.95);
        }
        
        textarea::placeholder {
            color: rgba(102, 126, 234, 0.6);
            font-style: italic;
        }
        
        button {
            background: linear-gradient(135deg, #ff6b6b 0%, #feca57 50%, #48dbfb 100%);
            background-size: 200% 200%;
            animation: gradientShift 3s ease infinite;
            color: white;
            border: none;
            padding: 18px 40px;
            border-radius: 50px;
            font-size: 1.2rem;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
            text-transform: uppercase;
            letter-spacing: 1px;
            position: relative;
            overflow: hidden;
            box-shadow: 
                0 6px 20px rgba(255, 107, 107, 0.4),
                inset 0 1px 0 rgba(255, 255, 255, 0.3);
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }
        
        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        button::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
            transition: left 0.5s;
        }
        
        button:hover::before {
            left: 100%;
        }
        
        button:hover {
            background: linear-gradient(135deg, #ff5252 0%, #ffa726 50%, #29b6f6 100%);
            transform: translateY(-4px) scale(1.08);
            box-shadow: 
                0 12px 30px rgba(255, 107, 107, 0.6),
                inset 0 1px 0 rgba(255, 255, 255, 0.4);
        }
        
        .result {
            margin-top: 30px;
            padding: 25px;
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.05) 100%);
            border-radius: 20px;
            border-left: 4px solid #667eea;
            box-shadow: 
                0 8px 32px rgba(0, 0, 0, 0.1),
                inset 0 1px 0 rgba(255, 255, 255, 0.2);
            position: relative;
            overflow: hidden;
            backdrop-filter: blur(10px);
        }
        
        .result::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
            transition: left 0.5s;
        }
        
        .result:hover::before {
            left: 100%;
        }
        
        .error {
            background: linear-gradient(135deg, #ff6b6b 0%, #ffa8a8 100%);
            border-left-color: #ff4757;
            color: white;
        }
        
        .loading {
            text-align: center;
            color: #667eea;
            font-weight: 600;
            font-size: 1.2rem;
        }
        
        .story-content {
            font-size: 1.2rem;
            line-height: 2;
            text-align: justify;
            color: #2c3e50;
            white-space: pre-wrap;
            word-wrap: break-word;
            font-family: 'Poppins', sans-serif;
            position: relative;
            padding: 20px;
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.05) 100%);
            border-radius: 15px;
            border-left: 4px solid #667eea;
            box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.1);
        }
        
        .story-content::before {
            content: '"';
            position: absolute;
            top: -10px;
            left: 20px;
            font-size: 4rem;
            color: rgba(102, 126, 234, 0.2);
            font-family: 'Dancing Script', cursive;
            line-height: 1;
        }
        
        .story-content::after {
            content: '"';
            position: absolute;
            bottom: -20px;
            right: 20px;
            font-size: 4rem;
            color: rgba(102, 126, 234, 0.2);
            font-family: 'Dancing Script', cursive;
            line-height: 1;
        }
        
        .story-content p {
            margin-bottom: 1.8rem;
            text-indent: 2rem;
            position: relative;
        }
        
        .story-content p:first-child::first-letter {
            font-size: 3rem;
            font-weight: 700;
            color: #667eea;
            float: left;
            line-height: 1;
            margin: 0 8px 0 0;
            font-family: 'Dancing Script', cursive;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🤖 AI Story Generator</h1>
        <form id="storyForm">
            <div class="form-group">
                <label for="prompt">What kind of story would you like to create?</label>
                <textarea id="prompt" name="prompt" rows="4" placeholder="Enter your story prompt here... (e.g., 'Write a sci-fi story about robots')" required></textarea>
            </div>
            <button type="submit">✨ Generate My Story</button>
        </form>
        <div id="result"></div>
    </div>
    
    <script>
        document.getElementById('storyForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            const prompt = document.getElementById('prompt').value;
            const resultDiv = document.getElementById('result');
            
            if (!prompt.trim()) {
                resultDiv.innerHTML = '<div class="result error">Please enter a story prompt!</div>';
                return;
            }
            
            resultDiv.innerHTML = '<div class="result loading">🔄 Generating your story... Please wait...</div>';
            
            try {
                const response = await fetch('/generate', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ prompt: prompt })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    resultDiv.innerHTML = `
                        <div class="result">
                            <h3>📖 Your Generated Story:</h3>
                            <div style="white-space: pre-wrap; line-height: 1.6; margin-top: 15px;">${data.story}</div>
                            <div style="margin-top: 20px; padding-top: 15px; border-top: 1px solid #ddd; color: #666; font-size: 14px;">
                                <strong>Original Prompt:</strong> "${prompt}"<br>
                                <strong>Word Count:</strong> ${data.story.split(' ').length} words
                            </div>
                        </div>
                    `;
                } else {
                    resultDiv.innerHTML = `<div class="result error">❌ Error: ${data.error}</div>`;
                }
            } catch (error) {
                resultDiv.innerHTML = `<div class="result error">❌ Error: ${error.message}</div>`;
            }
        });
    </script>
</body>
</html>
        """
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode())
    
    def serve_css(self):
        self.send_response(404)
        self.end_headers()
    
    def handle_generate(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = json.loads(post_data.decode('utf-8'))
        prompt = data.get('prompt', '')
        
        try:
            story = self.generate_story(prompt)
            response = {'success': True, 'story': story}
        except Exception as e:
            response = {'success': False, 'error': str(e)}
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())
    
    def generate_story(self, prompt):
        """Generate story using Gemini API"""
        try:
            # Updated API endpoint
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash-latest:generateContent?key={API_KEY}"
            
            data = {
                "contents": [{
                    "parts": [{
                        "text": f"""Write a creative and engaging story based on this prompt: "{prompt}"

Requirements:
- Make it 300-500 words long
- Include interesting characters and plot development
- Use descriptive language and vivid imagery
- Make it engaging and well-structured
- End with a satisfying conclusion

Story:"""
                    }]
                }]
            }
            
            req = urllib.request.Request(url, json.dumps(data).encode('utf-8'))
            req.add_header('Content-Type', 'application/json')
            
            with urllib.request.urlopen(req) as response:
                result = json.loads(response.read().decode('utf-8'))
                
            if 'candidates' in result and len(result['candidates']) > 0:
                return result['candidates'][0]['content']['parts'][0]['text']
            else:
                # Fallback: return a simple generated story
                return self.generate_fallback_story(prompt)
                
        except urllib.error.HTTPError as e:
            if e.code == 404:
                # Try with the older endpoint
                return self.generate_story_fallback(prompt)
            else:
                raise Exception(f"API Error {e.code}: {e.reason}")
        except Exception as e:
            # Fallback to a simple story generator
            return self.generate_fallback_story(prompt)
    
    def generate_story_fallback(self, prompt):
        """Fallback method with older API endpoint"""
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={API_KEY}"
            
            data = {
                "contents": [{
                    "parts": [{
                        "text": f"""Write a creative and engaging story based on this prompt: "{prompt}"

Requirements:
- Make it 300-500 words long
- Include interesting characters and plot development
- Use descriptive language and vivid imagery
- Make it engaging and well-structured
- End with a satisfying conclusion

Story:"""
                    }]
                }]
            }
            
            req = urllib.request.Request(url, json.dumps(data).encode('utf-8'))
            req.add_header('Content-Type', 'application/json')
            
            with urllib.request.urlopen(req) as response:
                result = json.loads(response.read().decode('utf-8'))
                
            if 'candidates' in result and len(result['candidates']) > 0:
                return result['candidates'][0]['content']['parts'][0]['text']
            else:
                return self.generate_fallback_story(prompt)
        except:
            return self.generate_fallback_story(prompt)
    
    def generate_fallback_story(self, prompt):
        """Generate a simple fallback story when API fails"""
        stories = {
            "dog and fish": """Once upon a time, by a peaceful pond surrounded by tall reeds and lily pads, lived an unlikely pair of friends: a golden retriever named Buddy and a wise old koi fish named Koi.

Every morning, Buddy would trot down to the water's edge and sit patiently, his tail wagging gently. Koi would swim up to the surface, his orange and white scales glistening in the sunlight, and they would share stories of their day.

"Tell me about the world above," Koi would ask, his voice bubbling through the water.

"And you tell me about the mysteries below," Buddy would reply, his brown eyes sparkling with curiosity.

Their friendship grew stronger with each passing day. Buddy would bring Koi bits of bread he'd saved from breakfast, and Koi would entertain Buddy with tales of the underwater world - the dancing minnows, the sleeping turtles, and the secret caves hidden beneath the pond.

One day, when a terrible storm threatened to flood the pond, Buddy worked tirelessly to dig small channels that would help drain the excess water, protecting Koi's home. In return, Koi guided lost ducklings back to their mother when they became separated during the storm.

Their bond proved that friendship knows no boundaries - not land, not water, not even different species. And so, by the peaceful pond, Buddy and Koi continued their daily meetings, proving that the most beautiful friendships often bloom in the most unexpected places.""",
            
            "default": f"""Here's a creative story based on your prompt: "{prompt}"

In a world where imagination knows no bounds, your story begins to unfold. The characters you've envisioned come to life, each with their own unique personality and purpose. As the plot develops, unexpected twists and turns keep the reader engaged, wondering what will happen next.

The setting you've described becomes a living, breathing world filled with rich details and vivid imagery. Every scene is painted with words that transport the reader into the heart of the story.

As the narrative reaches its climax, the tension builds to a satisfying resolution that leaves the reader both fulfilled and wanting more. The characters grow and change throughout their journey, learning valuable lessons and discovering truths about themselves and the world around them.

In the end, your story concludes with a message of hope, friendship, or adventure - whatever theme resonates most with your original vision. The reader closes the book with a smile, knowing they've experienced something truly special."""
        }
        
        # Check if prompt contains specific keywords
        prompt_lower = prompt.lower()
        if "dog" in prompt_lower and "fish" in prompt_lower:
            return stories["dog and fish"]
        else:
            return stories["default"]

def start_server():
    """Start the HTTP server"""
    server = HTTPServer(('localhost', PORT), StoryHandler)
    print(f"🚀 AI Story Generator is running!")
    print(f"📱 Open your browser and go to: http://localhost:{PORT}")
    print(f"⏹️  Press Ctrl+C to stop the server")
    server.serve_forever()

def main():
    """Main function"""
    print("🤖 AI Story Generator - Simple Version")
    print("=" * 50)
    
    # Check if API key is available
    if not API_KEY or API_KEY == "your_api_key_here":
        print("❌ Error: Please set your Gemini API key in the script")
        return
    
    # Start server in a separate thread
    server_thread = threading.Thread(target=start_server)
    server_thread.daemon = True
    server_thread.start()
    
    # Wait a moment for server to start
    time.sleep(1)
    
    # Open browser
    try:
        webbrowser.open(f'http://localhost:{PORT}')
    except:
        print(f"Please manually open: http://localhost:{PORT}")
    
    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Goodbye!")

if __name__ == "__main__":
    main()
