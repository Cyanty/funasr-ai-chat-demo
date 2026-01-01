import { config } from '@/config'

interface WebSocketConfig {
  msgHandle: (e: MessageEvent) => void
  stateHandle: (state: number) => void
}

export class WebSocketConnectMethod {
  private speechSokt: WebSocket | null = null
  private msgHandle: (e: MessageEvent) => void
  private stateHandle: (state: number) => void

  constructor(wsConfig: WebSocketConfig) {
    this.msgHandle = wsConfig.msgHandle
    this.stateHandle = wsConfig.stateHandle
  }

  public wsStart(): number {
    const Uri = config.wsUrl

    if (!Uri.match(/wss?:\/\/\S+/)) {
      alert('请检查 WebSocket 地址正确性!')
      return 0
    }

    if ('WebSocket' in window) {
      console.log('start websocket!')
      this.speechSokt = new WebSocket(Uri, ['binary'])

      this.speechSokt.onopen = (e: Event) => this.onOpen(e)
      this.speechSokt.onclose = (e: CloseEvent) => this.onClose(e)
      this.speechSokt.onmessage = (e: MessageEvent) => this.onMessage(e)
      this.speechSokt.onerror = (e: Event) => this.onError(e)
      return 1
    } else {
      alert('当前浏览器不支持 WebSocket')
      return 0
    }
  }

  public wsStop(): void {
    if (this.speechSokt) {
      console.log('stop websocket!')
      this.speechSokt.close()
    }
  }

  public wsSend(oneData: string | ArrayBuffer | Blob): void {
    if (!this.speechSokt || this.speechSokt.readyState !== WebSocket.OPEN) return
    this.speechSokt.send(oneData)
  }

  private onOpen(e: Event): void {
    console.log(e)
    const request = {
      chunk_size: [5, 10, 5],
      wav_name: 'h5',
      is_speaking: true,
      chunk_interval: 10,
      itn: false,
      mode: '2pass',
      hotwords: '{"阿里巴巴":20,"hello world":40}'
    }

    if (this.speechSokt) {
      this.speechSokt.send(JSON.stringify(request))
    }
    console.log('websocket connection successful!')
    this.stateHandle(0)
  }

  private onClose(e: CloseEvent): void {
    console.log(e)
    this.stateHandle(1)
  }

  private onMessage(e: MessageEvent): void {
    this.msgHandle(e)
  }

  private onError(e: Event): void {
    console.log(e)
    this.stateHandle(2)
  }
}
