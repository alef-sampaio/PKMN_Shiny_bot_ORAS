"""Bot de soft reset para o Lugia: carrega o save, anda para frente e interage.
Detecta shiny pelo tempo até o botão Fight aparecer.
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
ANDAR = "t"            # tecla de andar para frente (veja em Controles)

ESPERA_REINICIO = 5.0  # depois do soft reset
ENTRE_A = 0.7
A_DO_MENU = 5           # apertos para carregar o save
ESPERA_CARREGAR = 4.0   # espera o mapa aparecer antes de andar
TEMPO_ANDANDO = 0.5
MAXIMO_A = 30
AMOSTRAS = 5
ATRASO_SHINY = 0.4      # segundos acima do normal para parar


def apertar(tecla, segurar=0.5):
    pydirectinput.keyDown(tecla)
    time.sleep(segurar)
    pydirectinput.keyUp(tecla)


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
        return sum(dif) / 3 < 25

    def esperar(segundos):
        fim = time.perf_counter() + segundos
        while time.perf_counter() < fim:
            if olhar():
                parar("O menu apareceu antes da hora. CONFIRA O JOGO.")

    soft_reset()
    time.sleep(ESPERA_REINICIO + random.random())

    for _ in range(A_DO_MENU):       # carrega o save
        apertar(A)
        esperar(ENTRE_A)

    esperar(ESPERA_CARREGAR)
    inicio = None                    # ignora telas escuras do carregamento
    apertar(ANDAR, TEMPO_ANDANDO)
    esperar(1.0)

    for _ in range(MAXIMO_A):
        if inicio:
            break                    # batalha começou
        apertar(A)
        esperar(ENTRE_A)
    if not inicio:
        parar("Não vi a batalha começar. CONFIRA O JOGO.")

    limite_espera = time.perf_counter() + 40
    while time.perf_counter() < limite_espera:
        if olhar():
            return time.perf_counter() - inicio
    parar("O botão Fight não apareceu. CONFIRA O JOGO antes de resetar.")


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
