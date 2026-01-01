<template>
  <div class="chat-wrapper" :class="{ dark: isDark }">
    <div class="chat-header">
      <div class="header-content">
        <div class="header-title">
          <div class="ai-avatar-header">🤖</div>
          <div class="title-status">
            <h2>AI 智能助手</h2>
            <span class="status">{{ isTyping ? '正在输入...' : '在线' }}</span>
          </div>
        </div>
        <el-button @click="toggleTheme" circle :icon="isDark ? Sunny : Moon" />
      </div>
    </div>

    <div class="chat-container">
      <div class="chat-messages" ref="messagesContainer">
        <TransitionGroup name="message">
          <div v-for="(msg, index) in messages" :key="index" :class="['chat-message', msg.sender]">
            <div class="message-avatar">
              {{ msg.sender === 'user' ? '👤' : '🤖' }}
            </div>
            <div class="message-bubble">
              <div
                class="message-content"
                v-if="msg.sender === 'user'"
              >{{ msg.content }}</div>
              <div
                class="message-content markdown-body"
                v-else
                v-html="renderMarkdown(msg.content)"
              ></div>
            </div>
          </div>
        </TransitionGroup>

        <div v-if="isTyping" class="chat-message ai typing-indicator">
          <div class="message-avatar">🤖</div>
          <div class="message-bubble">
            <div class="typing-dots">
              <span></span>
              <span></span>
              <span></span>
            </div>
          </div>
        </div>
      </div>

      <div class="chat-input-wrapper">
        <div class="voice-control">
          <MainView @updateText="handleUpdate" ref="childRef" />
        </div>
        <div class="chat-input">
          <el-input
            v-model="inputText"
            type="textarea"
            :placeholder="isDark ? '有什么问题想问我？✨ (Ctrl+Enter发送)' : '有什么问题想问我？💭 (Ctrl+Enter发送)'"
            @keydown.enter.ctrl.exact="sendMessage"
            @keydown.enter.meta.exact="sendMessage"
            :disabled="isTyping"
            :autosize="{ minRows: 1, maxRows: 6 }"
            resize="none"
          />
          <el-button
            @click="sendMessage"
            type="primary"
            :disabled="!inputText.trim() || isTyping"
            :loading="isTyping"
            :icon="Promotion"
            class="send-button"
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, nextTick, computed } from 'vue'
import { Moon, Sunny, Promotion } from '@element-plus/icons-vue'
import MainView from '@/views/MainView.vue'
import { config } from '@/config'
import { marked } from 'marked'
import hljs from 'highlight.js'
import 'highlight.js/styles/github.css'

marked.setOptions({
  highlight: (code, lang) => {
    if (lang && hljs.getLanguage(lang)) {
      return hljs.highlight(code, { language: lang }).value
    }
    return hljs.highlightAuto(code).value
  },
  breaks: true
})

const isDark = ref(false)
const isTyping = ref(false)
const inputText = ref('')
const messages = ref<{ sender: string; content: any }[]>([
  { sender: 'ai', content: '您好！我是AI智能助手，很高兴为您服务。有什么可以帮您的吗？' }
])
const messagesContainer = ref<HTMLElement | null>(null)
const childRef = ref<InstanceType<typeof MainView>>()

const toggleTheme = () => {
  isDark.value = !isDark.value
}

const handleUpdate = (input: any) => {
  if (input !== '') {
    inputText.value = input
  }
}

const callChildMethod = () => {
  if (childRef.value) {
    childRef.value.sendStop()
  }
}

const renderMarkdown = (content: string) => {
  return marked.parse(content)
}

const scrollToBottom = () => {
  nextTick(() => {
    if (messagesContainer.value) {
      messagesContainer.value.scrollTo({
        top: messagesContainer.value.scrollHeight,
        behavior: 'smooth'
      })
    }
  })
}

const sendMessage = () => {
  if (!inputText.value.trim() || isTyping.value) return
  callChildMethod()

  messages.value.push({ sender: 'user', content: inputText.value })
  const userMessage = inputText.value
  inputText.value = ''
  const outputText = ref('')
  messages.value.push({ sender: 'ai', content: outputText })
  isTyping.value = true
  scrollToBottom()

  const eventSource = new EventSource(
    `${config.apiBaseUrl}${config.chatEndpoint}?query=${encodeURIComponent(userMessage)}`
  )

  eventSource.onmessage = (event) => {
    const data = JSON.parse(event.data)
    if (data.done === false) {
      outputText.value += data.response
      scrollToBottom()
    } else {
      eventSource.close()
      isTyping.value = false
      scrollToBottom()
    }
  }

  eventSource.onerror = (error) => {
    console.error('EventSource Connection error: ', error)
    eventSource.close()
    isTyping.value = false
    outputText.value = '抱歉，连接出现问题，请稍后重试。'
  }
}
</script>

<style scoped>
.chat-wrapper {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 0.5rem;
  transition: all 0.3s ease;
}

.chat-wrapper.dark {
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
}

.chat-header {
  max-width: 900px;
  margin: 0 auto 0.5rem;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  border-radius: 12px;
  padding: 0.75rem 1rem;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
}

.dark .chat-header {
  background: rgba(30, 30, 46, 0.95);
  color: #fff;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-title {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.ai-avatar-header {
  font-size: 2.5rem;
  animation: float 3s ease-in-out infinite;
}

.title-status {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.header-title h2 {
  margin: 0;
  font-size: 1.5rem;
  font-weight: 600;
}

.status {
  font-size: 0.875rem;
  color: #10b981;
  font-weight: 500;
}

.chat-container {
  max-width: 900px;
  margin: 0 auto;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  display: flex;
  flex-direction: column;
  height: calc(100vh - 120px);
}

.dark .chat-container {
  background: rgba(30, 30, 46, 0.95);
}

.chat-messages {
  flex: 1;
  padding: 1rem;
  overflow-y: auto;
  scroll-behavior: smooth;
}

.chat-messages::-webkit-scrollbar {
  width: 6px;
}

.chat-messages::-webkit-scrollbar-thumb {
  background: rgba(0, 0, 0, 0.2);
  border-radius: 3px;
}

.dark .chat-messages::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.2);
}

.chat-message {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 0.75rem;
  animation: fadeIn 0.3s ease;
}

.chat-message.user {
  flex-direction: row-reverse;
}

.message-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
  flex-shrink: 0;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.chat-message.user .message-avatar {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.message-bubble {
  max-width: 70%;
  padding: 1rem 1.25rem;
  border-radius: 18px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  background: #f3f4f6;
  transition: transform 0.2s ease;
}

.dark .message-bubble {
  background: #374151;
}

.message-bubble:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
}

.chat-message.user .message-bubble {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.dark .chat-message.user .message-bubble {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.message-content {
  line-height: 1.6;
  word-wrap: break-word;
  text-align: left;
}

.dark .chat-message.ai .message-content {
  color: #e5e7eb;
}

.markdown-body {
  font-size: 14px;
  text-align: left;
}

.markdown-body :deep(pre) {
  background: #f6f8fa;
  border: 1px solid #e1e4e8;
  border-radius: 8px;
  padding: 1rem;
  overflow-x: auto;
  margin: 0.5rem 0;
}

.dark .markdown-body :deep(pre) {
  background: #1e1e1e;
  border: 1px solid #30363d;
}

.markdown-body :deep(code) {
  background: #f6f8fa;
  color: #24292e;
  padding: 0.2rem 0.4rem;
  border-radius: 4px;
  font-family: 'Courier New', monospace;
  font-size: 0.9em;
}

.dark .markdown-body :deep(code) {
  background: #1e1e1e;
  color: #e6edf3;
}

.markdown-body :deep(pre code) {
  background: transparent;
  padding: 0;
  color: inherit;
}

.markdown-body :deep(p) {
  margin: 0.5rem 0;
}

.markdown-body :deep(ul), .markdown-body :deep(ol) {
  margin: 0.5rem 0;
  padding-left: 1.5rem;
}

.markdown-body :deep(h1), .markdown-body :deep(h2), .markdown-body :deep(h3) {
  margin: 1rem 0 0.5rem;
  font-weight: 600;
}

.markdown-body :deep(blockquote) {
  border-left: 4px solid #667eea;
  padding-left: 1rem;
  margin: 0.5rem 0;
  color: #6b7280;
}

.dark .markdown-body :deep(blockquote) {
  color: #9ca3af;
}

.typing-indicator .message-bubble {
  padding: 1rem 1.5rem;
}

.typing-dots {
  display: flex;
  gap: 0.4rem;
}

.typing-dots span {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #9ca3af;
  animation: typing 1.4s infinite;
}

.typing-dots span:nth-child(2) {
  animation-delay: 0.2s;
}

.typing-dots span:nth-child(3) {
  animation-delay: 0.4s;
}

.chat-input-wrapper {
  padding: 0.75rem;
  border-top: 1px solid rgba(0, 0, 0, 0.08);
  background: rgba(249, 250, 251, 0.8);
}

.dark .chat-input-wrapper {
  background: rgba(17, 24, 39, 0.8);
  border-top: 1px solid rgba(255, 255, 255, 0.08);
}

.voice-control {
  display: flex;
  justify-content: center;
  margin-bottom: 1rem;
}

.chat-input {
  display: flex;
  gap: 0.5rem;
  align-items: flex-end;
}

.chat-input :deep(.el-textarea__inner) {
  padding: 0.75rem;
  font-size: 14px;
  line-height: 1.5;
}

.send-button {
  flex-shrink: 0;
  width: 44px;
  height: 44px;
  padding: 0;
}

.message-enter-active {
  animation: messageSlide 0.3s ease;
}

@keyframes messageSlide {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

@keyframes typing {
  0%, 60%, 100% {
    transform: translateY(0);
    opacity: 0.7;
  }
  30% {
    transform: translateY(-10px);
    opacity: 1;
  }
}

@keyframes float {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-10px);
  }
}

@media (max-width: 768px) {
  .chat-wrapper {
    padding: 0.5rem;
  }

  .chat-container {
    height: calc(100vh - 140px);
  }

  .message-bubble {
    max-width: 85%;
  }
}
</style>
