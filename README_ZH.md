# FunASR AI Chat Demo

<div align="center">

[English](README.md) | [简体中文](README_ZH.md)

一个基于 FunASR 实现精准语音识别的对话式 AI 助手的演示项目。

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![Vue](https://img.shields.io/badge/vue-3.5+-green.svg)](https://vuejs.org/)

</div>

## 📝 关于项目

这是一个演示项目，展示了如何构建支持语音交互的 AI 聊天应用，使用了以下技术：
- **FunASR** - 中文语音识别
- **Dify** - AI 对话能力
- **FastAPI** - 后端服务
- **Vue 3** - 前端界面

> **注意**：这是一个用于学习目的的演示/示例项目，不是生产就绪的应用程序。

## ✨ 功能特性

- 🎤 **实时语音识别** - 基于 FunASR 的中文语音转文字
- 💬 **AI 聊天集成** - 接入 Dify AI 平台
- 🎨 **现代化界面** - Vue 3 + Element Plus，支持深色模式
- 🔄 **流式响应** - 通过 SSE 实现实时 AI 响应
- 🌐 **WebSocket 支持** - 低延迟语音数据传输

## 📸 项目截图

### 聊天视图
![聊天视图](docs/images/chat-view.png)

## 🚀 快速开始

### 环境要求

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) - 快速的 Python 包管理器
- Node.js 18+ & pnpm 10+（用于前端开发）
- Dify API 访问权限

### 安装步骤

1. 克隆仓库：
```bash
git clone https://github.com/Cyanty/funasr-ai-chat-demo.git
cd funasr-ai-chat-demo
```

2. 使用 uv 安装依赖：
```bash
uv sync
```

3. 配置环境变量：
```bash
cp .env.example .env
# 编辑 .env 文件，添加你的 Dify API 凭证
```

### 构建前端

前端需要构建并放置到 `static` 文件夹，由 FastAPI 后端提供静态文件服务：

```bash
cd FunASR-ai-chat-webui
pnpm install
pnpm build
```

### 运行应用

使用 uv 启动服务器：

```bash
uv run python main.py
```

应用将在 `http://localhost:8000` 上运行

## 📖 使用说明

1. **开始语音识别**：点击麦克风按钮开始录音
2. **发送消息**：输入或说出你的消息，按 Ctrl + Enter 或点击发送
3. **查看响应**：AI 响应会实时流式显示，支持 Markdown 格式
4. **切换主题**：在亮色和暗色模式之间切换

## 🛠️ 技术栈

### 后端
- **FastAPI** - 现代 Python Web 框架
- **FunASR** - 语音识别引擎
- **WebSockets** - 实时通信
- **Uvicorn** - ASGI 服务器

### 前端
- **Vue 3** - 渐进式 JavaScript 框架
- **TypeScript** - 类型安全开发
- **Element Plus** - UI 组件库
- **Vite** - 下一代前端构建工具
- **Pinia** - 状态管理
- **Vue Router** - 官方路由解决方案

## 🤝 贡献

这是一个演示项目，但欢迎提出建议和改进！你可以：

- 提交 issue 报告 bug 或功能请求
- 提交 pull request 改进项目
- 基于此演示分享你自己的实现

## 📝 开源协议

本项目采用 Apache License 2.0 协议 - 详见 [LICENSE](LICENSE) 文件