import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random


duration = 5 # segundos
sample_rate = 44100 # Hz

palavras_por_nivel = {
    "nível 1": ["casa", "gato", "cachorro", "carro", "árvore"],
    "nível 2": ["computador", "telefone", "bicicleta", "avião", "navio"],
    "nível 3": ["universidade", "hospital", "restaurante", "supermercado", "biblioteca"]
}
print("Bem vindo ao jogo de tradução de palavras 😄! Você pode escolher entre três níveis de dificuldade. Cada nível tem um conjunto de palavras para você traduzir. Boa sorte!")
nivel = input("Escolha um nível (nível 1, nível 2, nível 3): ")

while nivel not in palavras_por_nivel:
    print("Nível inválido. Por favor, escolha um nível válido ❌.")
    nivel = input("Escolha um nível (nível 1, nível 2, nível 3): ")

palavras = palavras_por_nivel[nivel]
random.shuffle(palavras)

print(f"Nível escolhido: {nivel.capitalize()} 🎉")
print("Você terá 5 segundos para falar a palavra em inglês. Vamos começar! 🚀")

for palavra in palavras:
    print(f"Traduza a palavra: {palavra} 🗣️")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1)
    sd.wait()
    wav.write("recording.wav", sample_rate, recording)

    recognizer = sr.Recognizer()
    with sr.AudioFile("recording.wav") as source:
        audio = recognizer.record(source)

    try:
        texto = recognizer.recognize_google(audio, language="en-US")
        print(f"Você disse: {texto} 🎤")
        translator = Translator()
        traducao = translator.translate(palavra, src='pt', dest='en').text
        if texto.lower() == traducao.lower():
            print("Parabéns! Você acertou! 🎉")
        else:
            print(f"Ops! A tradução correta é: {traducao} ❌")
    except sr.UnknownValueError:
        print("Não entendi o que você disse. Tente novamente! ❌")
    except sr.RequestError as e:
        print(f"Erro ao se comunicar com o serviço de reconhecimento de fala: {e} ❌")
