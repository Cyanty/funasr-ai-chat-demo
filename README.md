# FunASR AI Chat Demo

<div align="center">

[English](README.md) | [简体中文](README_ZH.md)

A demo project showcasing a conversational AI assistant that uses FunASR for accurate speech recognition.

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![Vue](https://img.shields.io/badge/vue-3.5+-green.svg)](https://vuejs.org/)

</div>

## 📝 About

This is a demonstration project that shows how to build a voice-enabled AI chat application using:
- **FunASR** for Chinese speech recognition
- **Dify** for AI conversation capabilities
- **FastAPI** for backend services
- **Vue 3** for the frontend interface

> **Note**: This is a demo/example project for learning purposes, not a production-ready application.

## ✨ Features

- 🎤 **Real-time Speech Recognition** - FunASR-powered Chinese speech-to-text
- 💬 **AI Chat Integration** - Connected with Dify AI platform
- 🎨 **Modern UI** - Vue 3 + Element Plus with dark mode
- 🔄 **Streaming Response** - Real-time AI response via SSE
- 🌐 **WebSocket Support** - Low-latency voice data transmission

## 📸 Screenshots

### Chat View
![Chat View](docs/images/chat-view.png)

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer
- Node.js 18+ & pnpm 10+ (for frontend development)
- Dify API access

### Installation

1. Clone the repository:
```bash
git clone https://github.com/Cyanty/funasr-ai-chat-demo.git
cd funasr-ai-chat-demo
```

2. Install dependencies with uv:
```bash
uv sync
```

3. Configure environment variables:
```bash
cp .env.example .env
# Edit .env and add your Dify API credentials
```

### Build Frontend

The frontend needs to be built and placed in the `static` folder, which is served by the FastAPI backend:

```bash
cd FunASR-ai-chat-webui
pnpm install
pnpm build
```

### Run the Application

Start the server using uv:

```bash
uv run python main.py
```

The application will be available at `http://localhost:8000`

## 📖 Usage

1. **Start Voice Recognition**: Click the microphone button to begin recording
2. **Send Messages**: Type or speak your message and press Ctrl + Enter or click Send
3. **View Responses**: AI responses stream in real-time with markdown support
4. **Toggle Theme**: Switch between light and dark modes

## 🛠️ Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **FunASR** - Speech recognition engine
- **WebSockets** - Real-time communication
- **Uvicorn** - ASGI server

### Frontend
- **Vue 3** - Progressive JavaScript framework
- **TypeScript** - Type-safe development
- **Element Plus** - UI component library
- **Vite** - Next-generation frontend tooling
- **Pinia** - State management
- **Vue Router** - Official routing solution

## 🤝 Contributing

This is a demo project, but suggestions and improvements are welcome! Feel free to:

- Open an issue for bugs or feature requests
- Submit a pull request with improvements
- Share your own implementations based on this demo

## 📝 License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.