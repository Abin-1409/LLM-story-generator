# AI Story Generator

A creative web application that generates stories using Google Gemini AI. Built with Flask and Bootstrap for a modern, responsive user experience.

## Features

- 🤖 **AI-Powered Story Generation**: Uses Google Gemini API to create creative stories
- 🎨 **Modern UI**: Beautiful, responsive design with Bootstrap
- 📱 **Mobile Friendly**: Works perfectly on all devices
- ⚡ **Fast & Lightweight**: Quick story generation with minimal dependencies
- 🔒 **Secure**: API key management with environment variables
- 📊 **Story Analytics**: Word count, reading time, and paragraph statistics
- 📋 **Copy & Print**: Easy story sharing and printing options

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **AI**: Google Gemini API
- **Styling**: Custom CSS with gradients and animations
- **Icons**: Font Awesome

## Prerequisites

- Python 3.7 or higher
- Google Gemini API key (free tier available)

## Installation & Setup

### 1. Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd ai-story-generator

# Or simply download and extract the project files
```

### 2. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the project root directory:

```env
# Google Gemini API key (get it from https://makersuite.google.com/app/apikey)
GEMINI_API_KEY=your_actual_api_key_here

# Flask configuration
FLASK_ENV=development
FLASK_DEBUG=True
```

**To get your Gemini API key:**
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key and paste it in your `.env` file

### 5. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Project Structure

```
ai-story-generator/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables (create this)
├── README.md             # This file
├── templates/            # HTML templates
│   ├── index.html        # Home page
│   └── result.html       # Story results page
└── static/              # Static files
    └── style.css         # Custom CSS styles
```

## Usage

1. **Open the Application**: Navigate to `http://localhost:5000` in your browser
2. **Enter a Prompt**: Type your story idea in the text area (e.g., "Write a sci-fi story about robots")
3. **Generate Story**: Click the "Generate My Story" button
4. **View Results**: Read your AI-generated story on the results page
5. **Share or Print**: Use the copy/print buttons to save or share your story

## Example Prompts

- "Write a sci-fi story about robots gaining consciousness"
- "A mystery in a haunted Victorian mansion"
- "An adventure story about space exploration"
- "A romance story set in a small Italian village"
- "A fantasy tale about dragons and magic"
- "A detective story with an unexpected twist"

## API Configuration

The application uses Google's Gemini Pro model for story generation. The API call includes:

- **Model**: `gemini-pro`
- **Enhanced Prompting**: Automatically enhances user prompts for better results
- **Error Handling**: Graceful handling of API failures and rate limits
- **Content Length**: Generates 300-500 word stories

## Customization

### Styling
- Modify `static/style.css` to change colors, fonts, and layout
- The app uses Bootstrap 5 classes for responsive design
- Custom gradients and animations are defined in the CSS file

### Story Generation
- Edit the `generate_story()` function in `app.py` to modify prompt engineering
- Adjust story length by changing the word count in the enhanced prompt
- Add different story genres or styles

### Flask Configuration
- Modify `app.py` to add new routes or functionality
- Change the secret key for production deployment
- Add database integration for story storage

## Troubleshooting

### Common Issues

1. **API Key Error**
   - Ensure your `.env` file exists and contains the correct API key
   - Verify the API key is valid and has proper permissions

2. **Module Not Found**
   - Make sure you've installed all dependencies: `pip install -r requirements.txt`
   - Check that your virtual environment is activated

3. **Port Already in Use**
   - Change the port in `app.py`: `app.run(port=5001)`
   - Or kill the process using port 5000

4. **Story Generation Fails**
   - Check your internet connection
   - Verify your Gemini API key has sufficient quota
   - Try with a simpler prompt

### Debug Mode

The application runs in debug mode by default. To disable:

```python
app.run(debug=False)
```

## Production Deployment

For production deployment:

1. Set `FLASK_ENV=production` in your `.env` file
2. Use a production WSGI server like Gunicorn
3. Set up proper environment variable management
4. Configure HTTPS and security headers
5. Use a reverse proxy like Nginx

## Contributing

Feel free to contribute to this project by:

1. Forking the repository
2. Creating a feature branch
3. Making your changes
4. Submitting a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Review the Flask and Gemini API documentation
3. Create an issue in the project repository

---

**Happy Storytelling! 📚✨**
