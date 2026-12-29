"""Bot de soft reset que detecta shiny pelo TEMPO até o botão Fight aparecer.
Para de apertar A sozinho quando a tela de baixo escurece (início da batalha).
Parar: Ctrl+C no cmd, ou mouse no canto superior esquerdo da tela.
"""
import time
import random
import statistics
import winsound
import pyautogui
import pydirectinput
from PIL import ImageChops, ImageStat

A, L, R, START = "a", "q", "w", "m"

ESPERA_REINICIO = 5.0  # depois do soft reset
ENTRE_A = 0.7
A_DO_MENU = 5           # apertos para carregar o save (ignora telas escuras até aqui)
MAXIMO_A = 30           # limite de segurança
AMOSTRAS = 5
ATRASO_SHINY = 0.3      # segundos acima do normal para parar


def soft_reset():
    for t in (L, R, START):
        pydirectinput.keyDown(t)
    time.sleep(1.0)
    for t in (L, R, START):
        pydirectinput.keyUp(t)


def parar(msg):
    print(msg)
    for _ in range(10):
        winsound.Beep(1500, 400)
    raise SystemExit


def medir(regiao, botao):
    escuro_antes = False
    inicio = None

    def olhar():
        nonlocal escuro_antes, inicio
        pyautogui.failSafeCheck()
        img = pyautogui.screenshot(region=regiao).convert("RGB")
        escuro = sum(ImageStat.Stat(img).mean) / 3 < 15
        if escuro and not escuro_antes:
            inicio = time.perf_counter()
        escuro_antes = escuro
        dif = ImageStat.Stat(ImageChops.difference(img, botao)).mean
        return sum(dif) / 3 < 25   # True = botão Fight na tela

    soft_reset()
    time.sleep(ESPERA_REINICIO + random.random())
    for i in range(MAXIMO_A):
        if i == A_DO_MENU:
            inicio = None              # daqui em diante, escurecer = batalha
        if i > A_DO_MENU and inicio:
            break                      # batalha começou: não aperta mais
        pydirectinput.keyDown(A)
        time.sleep(0.5)
        pydirectinput.keyUp(A)
        fim = time.perf_counter() + ENTRE_A
        while time.perf_counter() < fim:
            if olhar():
                parar("O menu apareceu antes da hora. CONFIRA O JOGO.")
    if not inicio:
        parar("Não vi a batalha começar. CONFIRA O JOGO.")

    limite_espera = time.perf_counter() + 30
    while time.perf_counter() < limite_espera:
        if olhar():
            return time.perf_counter() - inicio
    parar("O botão Fight não apareceu em 30s. CONFIRA O JOGO antes de resetar.")


def marcar(nome):
    input(f"Coloque o mouse no canto {nome} do botão FIGHT e aperte Enter...")
    return pyautogui.position()


print("Entre numa batalha e deixe o botão Fight aparecendo.")
x1, y1 = marcar("superior esquerdo")
x2, y2 = marcar("inferior direito")
if x2 <= x1 or y2 <= y1:
    parar("Área inválida: marque primeiro em cima à esquerda, depois embaixo à direita.")
regiao = (x1, y1, x2 - x1, y2 - y1)
input("Tire o mouse de cima do botão e aperte Enter...")
botao = pyautogui.screenshot(region=regiao).convert("RGB")

input("Jogo salvo? Aperte Enter e clique no jogo em até 5s...")
time.sleep(5)

normais = []
for i in range(AMOSTRAS):
    normais.append(medir(regiao, botao))
    print(f"Referência {i + 1}/{AMOSTRAS}: {normais[-1]:.2f}s")

base = statistics.median(normais)
if max(normais) - min(normais) > 0.4:
    parar(f"Tempos variando demais ({min(normais):.2f} a {max(normais):.2f}s). "
          "Confira o jogo: pode ser shiny ou velocidade instável.")

tentativa = AMOSTRAS
while True:
    tempo = medir(regiao, botao)
    tentativa += 1
    print(f"Tentativa {tentativa}: {tempo:.2f}s (normal {base:.2f}s)")
    if tempo > base + ATRASO_SHINY:
        parar("POSSÍVEL SHINY! Confira o jogo antes de qualquer coisa.")
