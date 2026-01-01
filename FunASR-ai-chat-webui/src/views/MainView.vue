<template>
  <div class="audio-container">
    <div class="recording-control">
      <el-button
        v-if="!isStarted"
        @click="start"
        type="primary"
        size="large"
        circle
        class="record-button"
      >
        <el-icon :size="24"><Mic /></el-icon>
      </el-button>
      <el-button
        v-else
        @click="stop"
        type="danger"
        size="large"
        circle
        class="record-button recording"
      >
        <el-icon :size="24"><VideoPause /></el-icon>
      </el-button>
    </div>

    <div v-if="isStarted" class="wave-visualization">
      <div ref="recwave" class="wave-canvas"></div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { defineEmits } from 'vue'
import Recorder from 'recorder-core'
import 'recorder-core/src/engine/mp3'
import 'recorder-core/src/engine/mp3-engine'
import 'recorder-core/src/engine/wav'
import 'recorder-core/src/engine/pcm'
import 'recorder-core/src/extensions/waveview'
import { WebSocketConnectMethod } from '@/utils/wsconnecter.ts'

const emit = defineEmits<{
  (e: 'updateText', offline_text: any): void
}>()

const offline_text = ref('')
const wsconnecter = new WebSocketConnectMethod({
  msgHandle: getJsonMessage,
  stateHandle: getConnState
})
let sampleBuf = new Int16Array()
let rec: any = null
let wave: any = null
const recwave = ref(null)
const isStarted = ref(false)

function start() {
  isStarted.value = !isStarted.value
  recOpen()
}

function stop() {
  offline_text.value = ''
  isStarted.value = !isStarted.value
  getStop()
  recStop()
}

const sendStop = () => {
  if (isStarted.value) {
    stop()
  }
}

defineExpose({
  sendStop
})

function recOpen() {
  const ret = wsconnecter.wsStart()
  if (ret !== 1) {
    alert('wsconnecter connection failed!')
  }
  console.log('wsconnecter connection successful!')
  rec = Recorder({
    type: 'pcm',
    sampleRate: 16000,
    bitRate: 16,
    onProcess: recProcess
  })

  rec.open(
    () => {
      console.log('Recording has been activated.')
      if (recwave.value) {
        wave = Recorder.WaveView({ elem: recwave.value })
      }
      recStart()
    },
    (msg: unknown, isUserNotAllow: unknown) => {
      console.log((isUserNotAllow ? 'UserNotAllow，' : '') + '无法录音:' + msg)
      alert('Recording failed to start.')
    }
  )
}

function recStart() {
  if (!rec) {
    console.error('Recording not yet played.')
    return
  }
  rec.start()
  console.log('Recording has begun...')
}

function recStop() {
  if (!rec) {
    console.error('Recording not yet played.')
    return
  }
  rec.stop(
    (blob: unknown, duration: unknown) => {
      console.log('Recording successful: ', blob, 'Duration: ' + duration + ' ms')
      rec.close()
      rec = null
    },
    (err: unknown) => {
      console.error('An error occurred at the end of the recording: ' + err)
      rec.close()
      rec = null
    }
  )
}

function recProcess(
  buffer: any,
  powerLevel: any,
  bufferDuration: any,
  bufferSampleRate: any,
  newBufferIdx: any,
  asyncEnd: any
) {
  const data_48k = buffer[buffer.length - 1]
  const array_48k = new Array(data_48k)
  const data_16k = Recorder.SampleData(array_48k, bufferSampleRate, 16000).data

  sampleBuf = Int16Array.from([...sampleBuf, ...data_16k])
  const chunk_size = 960
  while (sampleBuf.length >= chunk_size) {
    const sendBuf = sampleBuf.slice(0, chunk_size)
    sampleBuf = sampleBuf.slice(chunk_size, sampleBuf.length)
    wsconnecter.wsSend(sendBuf)
  }

  if (wave) wave.input(buffer[buffer.length - 1], powerLevel, bufferSampleRate)
}

function getJsonMessage(jsonMsg: any) {
  console.log('message: ' + JSON.parse(jsonMsg.data)['text'])
  const rectxt = '' + JSON.parse(jsonMsg.data)['text']
  const asrmodel = JSON.parse(jsonMsg.data)['mode']
  const timestamp = JSON.parse(jsonMsg.data)['timestamp']
  if (asrmodel == '2pass-offline' || asrmodel == 'offline') {
    offline_text.value += rectxt
    emit('updateText', offline_text.value)
    console.log('offline_text: ' + asrmodel + ',' + timestamp + ':' + offline_text.value)
  } else {
    const rec_text = rectxt
    console.log('rec_text: ' + rec_text)
  }
}

function getConnState(connState: any) {
  if (connState === 0) {
    console.log('on open!')
  } else if (connState === 1) {
    // Connection closed
  } else if (connState === 2) {
    console.log('call stop ws!')
    wsconnecter.wsStop()
    console.log('connecttion error!')
    alert('ws连接地址失败,请检查asr地址和端口。')
  }
}

function getStop() {
  const chunk_size = [5, 10, 5]
  const request = {
    chunk_size: chunk_size,
    wav_name: 'h5',
    is_speaking: false,
    chunk_interval: 10,
    mode: '2pass'
  }
  console.log(request)
  if (sampleBuf.length > 0) {
    wsconnecter.wsSend(sampleBuf)
    console.log('sampleBuf.length: ' + sampleBuf.length)
    sampleBuf = new Int16Array()
  }
  wsconnecter.wsSend(JSON.stringify(request))

  setTimeout(function () {
    console.log('call stop ws!')
    wsconnecter.wsStop()
  }, 100)
}
</script>

<style scoped>
.audio-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.25rem;
}

.recording-control {
  position: relative;
}

.record-button {
  width: 56px;
  height: 56px;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.record-button:hover {
  transform: scale(1.1);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.2);
}

.record-button.recording {
  animation: pulse 1.5s ease-in-out infinite;
  box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7);
}

@keyframes pulse {
  0% {
    box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7);
  }
  50% {
    box-shadow: 0 0 0 15px rgba(239, 68, 68, 0);
  }
  100% {
    box-shadow: 0 0 0 0 rgba(239, 68, 68, 0);
  }
}

.wave-visualization {
  width: 100%;
  max-width: 500px;
  animation: fadeIn 0.3s ease;
}

.wave-canvas {
  height: 100px;
  width: 100%;
  position: relative;
}

.wave-canvas :deep(canvas) {
  position: relative !important;
  z-index: 10;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
