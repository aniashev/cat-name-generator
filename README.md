# 🐱 Purr-fect Name Generator

An AI-powered creative cat name generator using Azure OpenAI GPT-4. Get unique, personalized names for your feline friends based on their characteristics!

## ✨ Features

- 🎨 Beautiful, cat-themed interface with playful animations
- 🤖 AI-powered name generation using Azure OpenAI GPT-4
- 📋 Easy-to-use form for cat characteristics (sex, color, age, personality)
- 🎯 Specialized prompts for creative and fitting cat names
- 📱 Responsive design for all devices
- 🎉 Celebration effects and confetti on results
- 🖨️ Print/save functionality for generated names

## 🚀 Installation and Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the application

```bash
python run.py
```

### 3. Open your browser

Navigate to: http://localhost:8000

## 🔧 Configuration

Azure OpenAI settings are located in `config.py`:

- **API Key**: `705f1724a21541b2a73bccc46e7a8f01`
- **Endpoint**: `https://salomatic-openai-westus.openai.azure.com/`
- **Deployment**: `gpt-4.1`
- **API Version**: `2025-02-01-preview`

## 📁 Project Structure

```
vibe_code_proj/
├── main.py              # Main FastAPI web application
├── config.py            # Azure OpenAI configuration
├── openai_client.py     # Azure OpenAI client
├── run.py               # Launch script
├── requirements.txt     # Python dependencies
├── templates/
│   ├── index.html       # Cat characteristics form
│   └── name_result.html # Generated names display
└── static/              # Static files (created automatically)
```

## 🎯 How to Use

1. **Open** http://localhost:8000 in your browser
2. **Fill out** your cat's characteristics:
   - Sex (Male/Female)
   - Color/Pattern (e.g., "Black and white", "Orange tabby")
   - Age (Kitten, Young, Adult, Senior)
   - Personality trait (e.g., "Playful", "Mischievous", "Gentle")
3. **Click** "Generate Purr-fect Names!"
4. **Get** 3 unique, creative names with explanations
5. **Generate more** names or save/print your favorites

## 🎨 AI Prompt Engineering

The app uses a specialized prompt that:
- Considers all cat characteristics together
- Generates 3 unique name options
- Provides explanations for each name choice
- Focuses on creativity and personality matching
- Ensures names are memorable and fitting

## 🛠️ Technologies

- **Backend**: FastAPI, Python 3.8+
- **AI**: Azure OpenAI GPT-4
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Styling**: CSS Grid, Flexbox, Gradients, Animations
- **Icons**: Font Awesome 6

## 📋 Requirements

- Python 3.8 or higher
- Active Azure OpenAI subscription
- Modern web browser

## 🎪 Special Features

- **Animated UI**: Bouncing cats, floating elements, hover effects
- **Confetti Celebration**: Animated confetti when names are generated
- **Responsive Design**: Works perfectly on mobile and desktop
- **Cat-themed Colors**: Warm, playful color palette
- **Interactive Forms**: Smooth animations and feedback

## 🔒 Security

- API keys stored in configuration files
- Form validation and sanitization
- Error handling and user feedback

Enjoy creating purr-fect names for your feline friends! 🐾✨ 