# 🖐️ Virtual Mouse com Python

Um projeto de Visão Computacional que permite controlar o mouse utilizando gestos das mãos capturados pela webcam.

## 🚀 Tecnologias

- Python
- OpenCV
- MediaPipe
- PyAutoGUI

## ✨ Funcionalidades

- Controle do cursor com o dedo indicador da mão direita.
- Clique ao aproximar o polegar do indicador.
- Scroll para cima com o indicador da mão esquerda.
- Scroll para baixo com o dedo médio da mão esquerda.

## 🧠 Como funciona

O projeto utiliza o MediaPipe para detectar os pontos de referência (landmarks) das mãos em tempo real.

- O movimento do dedo indicador é convertido para as coordenadas da tela.
- A distância entre o polegar e o indicador é utilizada para identificar o clique.
- Gestos específicos da mão esquerda controlam o scroll da página.

## 📦 Bibliotecas utilizadas

```bash
pip install opencv-python mediapipe pyautogui
```

## ▶️ Como executar

```bash
python main.py
```

## 🎥 Demonstração

<p align="center">
  <img src="print_projeto.png" width="700">
</p>
![Funcionamento do Progeto](print_projeto.png)

## 👨‍💻 Autor

Seu Nome