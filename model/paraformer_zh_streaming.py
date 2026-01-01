import json

from funasr import AutoModel

chunk_size = [0, 10, 5] #[0, 10, 5] 600ms, [0, 8, 4] 480ms
encoder_chunk_look_back = 4 #number of chunks to lookback for encoder self-attention
decoder_chunk_look_back = 1 #number of encoder chunks to lookback for decoder cross-attention

"""
model(str): 模型仓库 中的模型名称，或本地磁盘中的模型路径
device(str): cuda:0（默认gpu0），使用 GPU 进行推理，指定。如果为cpu，则使用 CPU 进行推理
ncpu(int): 4 （默认），设置用于 CPU 内部操作并行性的线程数
output_dir(str): None （默认），如果设置，输出结果的输出路径
batch_size(int): 1 （默认），解码时的批处理，样本个数
hub(str)：ms（默认），从modelscope下载模型。如果为hf，从huggingface下载模型。
**kwargs(dict): 所有在config.yaml中参数，均可以直接在此处指定，例如，vad模型中最大切割长度 max_single_segment_time=6000 （毫秒）。
"""
model = AutoModel(model="paraformer-zh-streaming")

import soundfile
import os

wav_file = os.path.join(model.model_path, "example/asr_example.wav")
# speech: 音频数据,通常是一个NumPy数组
# sample_rate: 音频的采样率（Hz赫兹）,表示每秒的采样点数
speech, sample_rate = soundfile.read(wav_file)
chunk_stride = chunk_size[1] * 960  # 600ms


cache = {}
total_chunk_num = int(len((speech)-1)/chunk_stride+1)

for i in range(total_chunk_num):
    speech_chunk = speech[i*chunk_stride:(i+1)*chunk_stride]
    is_final = i == total_chunk_num - 1

    # res = model.generate(input=speech_chunk,
    #                      cache=cache,
    #                      is_final=is_final,
    #                      chunk_size=chunk_size,
    #                      encoder_chunk_look_back=encoder_chunk_look_back,
    #                      decoder_chunk_look_back=decoder_chunk_look_back
    #                      )
    # print(res)

async def generate(data: bytes):
    """
    input: 要解码的输入，可以是：
        ▲ wav文件路径, 例如: asr_example.wav
        ▲ pcm文件路径, 例如: asr_example.pcm，此时需要指定音频采样率fs（默认为16000）
        ▲ 音频字节数流，例如：麦克风的字节数数据
        ▲ wav.scp，kaldi 样式的 wav 列表 (wav_id \t wav_path), 例如:
            -- asr_example1  ./audios/asr_example1.wav
            -- asr_example2  ./audios/asr_example2.wav
          在 wav.scp 这种输入的情况下，必须设置 output_dir 以保存输出结果
             ▲ 音频采样点，例如：audio, rate = soundfile.read("asr_example_zh.wav"),
               数据类型为 numpy.ndarray。支持batch输入，类型为list： [audio_sample1, audio_sample2, ..., audio_sampleN]
             ▲ fbank输入，支持组batch。shape为[batch, frames, dim]，类型为torch.Tensor

    output_dir: None （默认），如果设置，输出结果的输出路径
    **kwargs(dict): 与模型相关的推理参数，例如，beam_size=10，decoding_ctc_weight=0.1。
    """
    global chunk_size
    # if data.__contains__("mode"):
    #     data_json = json.loads(data)
    #     chunk_size = data_json.get("chunk_size")
    # else:
    res = model.generate(input=data,
                         cache=cache,
                         is_final=is_final,
                         chunk_size=chunk_size,
                         encoder_chunk_look_back=encoder_chunk_look_back,
                         decoder_chunk_look_back=decoder_chunk_look_back
                         )
    print("generate ans")
    print(res)