from kokoro_onnx import Kokoro
k=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin')
for w in["Betelgeuse glows red","Rigel glows blue white","Max Planck soon found one","Planck's curve","infrared: waves","blackbody radiation"]:print(w,k.tokenizer.phonemize(w,'en-us'))
