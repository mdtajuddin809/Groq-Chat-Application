# 🚀 Groq Chat Application

A modern, full-stack web application that uses the **Groq API** to power an intelligent chat interface. Built with **FastAPI** (Python backend) and vanilla **JavaScript** (frontend).

## 📋 Features

- 💬 **Real-time Chat Interface** - Modern, responsive UI with message history
- 🤖 **Multiple LLM Models** - Switch between current Groq production chat models
- 🎛️ **Configurable Parameters** - Adjust temperature for creativity vs. precision
- ⚡ **Fast Responses** - Groq API provides rapid inference
- 🔐 **Secure** - API keys stored in environment variables
- 📱 **Responsive Design** - Works on desktop and mobile devices
- 🎨 **Beautiful UI** - Modern gradient design with smooth animations

## 🛠️ Tech Stack

**Backend:**
- Python 3.8+
- FastAPI
- Uvicorn
- Groq Python SDK

**Frontend:**
- HTML5
- CSS3 (with gradients and animations)
- Vanilla JavaScript
- Responsive Design

## 📦 Project Structure

```
groq-chat-app/
├── main.py                 # FastAPI application
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .env                   # Environment variables (your API key)
├── .gitignore             # Git ignore rules
├── README.md              # This file
└── public/
    ├── index.html         # Chat UI
    ├── styles.css         # Styling
    └── script.js          # Client-side logic
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Groq API Key (from https://console.groq.com)

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd "c:\Users\siraj\Desktop\LLMs Project"
   ```

2. **Create a Python virtual environment (recommended):**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your Groq API Key:**
   - Copy `.env.example` to `.env`
   - Add your Groq API key:
     ```
GROQ_API_KEY=your_groq_api_key_here
     ```

### Running the Application

1. **Start the FastAPI server:**
   ```bash
   python main.py
   ```
   The server will start on `http://localhost:8000`

2. **Open your browser:**
   - Navigate to `http://localhost:8000`
   - Start chatting!

## 📚 API Documentation

### Health Check
```
GET /health
```
Returns server status and Groq API configuration status.

### Chat Endpoint
```
POST /api/chat
Content-Type: application/json

{
  "messages": [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi there!"}
  ],
  "model": "llama-3.3-70b-versatile",
  "max_tokens": 1024,
  "temperature": 0.7
}
```

**Response:**
```json
{
  "response": "Your response here",
  "model": "llama-3.3-70b-versatile",
  "tokens_used": 45
}
```

### Available Models
```
GET /api/models
```

Returns list of available Groq models.

## 🎯 Available Models

- **LLaMA 3.3 70B** (Default) - Strong general-purpose model
- **LLaMA 3.1 8B** - Fast, efficient model
- **GPT OSS 120B** - Larger open-weight model
- **GPT OSS 20B** - Smaller open-weight model

## 🔧 Configuration

Edit the following in `main.py` if needed:

- **Default Model**: Change `DEFAULT_MODEL` in `main.py` to another value from `AVAILABLE_MODELS`
- **Server Host/Port**: Line 151 - Modify `host` and `port`
- **Max Tokens**: Adjust in frontend controls
- **Temperature**: Adjust in frontend controls (0 = deterministic, 2 = creative)

## 🎨 Customizing the UI

The frontend styling is in `public/styles.css`. Key sections:
- `.header` - Top banner
- `.messages` - Chat message area
- `.btn-primary`, `.btn-secondary` - Button styles
- Gradient colors defined in `:root` and specific classes

## 📝 Environment Variables

```env
# Your Groq API Key (required)
GROQ_API_KEY=your_api_key_here
```

## 🚨 Troubleshooting

### "API Key Not Configured"
- Ensure `.env` file exists in project root
- Verify `GROQ_API_KEY=` is set with your actual key
- Restart the server after updating `.env`

### "Server Not Running"
- Start the server: `python main.py`
- Check that port 8000 is not in use
- Try a different port: `uvicorn main:app --port 8001`

### Connection Refused
- Ensure the FastAPI server is running
- Check if firewall is blocking port 8000
- Try accessing `http://localhost:8000/health`

### Slow Responses
- This is normal for first request (model loading)
- Subsequent requests should be faster
- Check your internet connection to Groq API

## 🔒 Security Notes

1. **Never commit `.env` file** to version control
2. **Keep API keys private** - they should only be on your machine
3. **Use environment variables** for all sensitive data
4. **CORS is open** in development - restrict in production

## 📈 Enhancements

Ideas for extending this project:

- [ ] Save conversation history to database
- [ ] User authentication
- [ ] Export chat as PDF/TXT
- [ ] Dark mode toggle
- [ ] Custom system prompts
- [ ] Rate limiting
- [ ] Conversation search
- [ ] Multi-user support
- [ ] WebSocket for real-time updates
- [ ] Token usage analytics

## 🤝 Contributing

Feel free to fork, modify, and improve this project!

## 📄 License

MIT License - Feel free to use this project for personal or commercial purposes.

## 🔗 Useful Links

- [Groq Console](https://console.groq.com)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Groq Python SDK](https://github.com/groq/groq-python)

---

**Happy Chatting! 🎉**

For issues or questions, check the Groq API documentation or FastAPI docs.
