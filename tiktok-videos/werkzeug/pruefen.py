import sherpa_onnx as so,soundfile as sf,json,os
from scipy.signal import resample_poly
w=os.environ.get('TTS','/home/claude/tts')+'/sherpa-onnx-whisper-base/base-'
A=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='en',num_threads=2)
x,s=sf.read('mix.wav');x=resample_poly(x.mean(1),1,3).astype('float32')
for l in json.load(open('time_v.json'))['lines']:
  st=A.create_stream();st.accept_waveform(16000,x[int(max(0,l['t']-.1)*16000):int((l['e']+.1)*16000)]);A.decode_stream(st);print(l['t'],st.result.text)
