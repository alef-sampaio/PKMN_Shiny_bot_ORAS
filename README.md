# Pokémon ORAS Shiny Bot


![Zekrom shiny](imagens/zekrom_shiny.png)

*Zekrom shiny encontrado pelo bot.*


Bots de **soft reset** em Python para caçar lendários shiny no **Pokémon Omega Ruby / Alpha Sapphire**, rodando no emulador **Citra** no **Windows**.

> Não funciona em um 3DS físico: o bot controla o teclado e lê a tela do PC.

## Como funciona

O bot reseta o jogo, inicia a batalha e mede o tempo entre a tela de baixo escurecer e o botão **Fight** aparecer. Um shiny tem a animação de brilho, que atrasa o menu. Se o tempo passar do normal mais uma margem, o bot **apita e para**.

Os 5 primeiros encontros servem de referência para o tempo normal.

## Versões

| Bot | Versão | Arquivo | O que faz | Situação |
|---|---|---|---|---|
| Normal | **v1** | `normal/shiny_bot_normal_v1.py` | Para lendários parados em que basta apertar A (ex.: Zekrom) | **Recomendada** |
| Lugia | **v1** | `lugia/shiny_bot_lugia_v1.py` | Carrega o save, anda até o Lugia e interage | Experimental |

### Bot normal

É o bot para quando você só precisa ficar de frente para o pokémon e apertar A. A cada tentativa ele:

1. Faz o soft reset (**L + R + Start**) e espera o jogo reiniciar.
2. Aperta **A** para passar o título, carregar o save e falar com o pokémon.
3. Quando a tela de baixo escurece, a batalha começou: ele para de apertar e liga o cronômetro.
4. Espera o botão **Fight** aparecer e anota o tempo.
5. Se o tempo estiver normal, reseta de novo. Se passar do limite, apita e para.

Se algo sair do esperado (a batalha não começa ou o Fight não aparece), ele também para, para você conferir o jogo.

### Bot do Lugia

Faz o mesmo, mas depois de carregar o save ele anda um pouco para a frente antes de interagir.

## Instalação

1. Instale o [Python](https://www.python.org/downloads/) marcando **Add python.exe to PATH**.
2. Na pasta do projeto, rode:

```
py -m pip install -r requirements.txt
```

## Teclas no Citra

Em **Emulação > Configurar > Controles**:

| Botão do 3DS | Tecla |
|---|---|
| A | `A` |
| L | `Q` |
| R | `W` |
| Start | `M` |
| Direcional para cima (só Lugia) | `T` |

Se as suas forem diferentes, edite as linhas `A, L, R, START` e `ANDAR` no script.

## Como usar

1. Salve o jogo em frente ao pokémon, virado para ele. No caso do Lugia, salve a poucos passos, virado para ele.
2. Rode o bot:

```
py normal/shiny_bot_normal_v1.py
py lugia/shiny_bot_lugia_v1.py
```

3. Entre em uma batalha até o botão **Fight** aparecer.
4. Coloque o mouse no canto superior esquerdo do botão e aperte Enter. Repita no canto inferior direito. Não precisa clicar.
5. Tire o mouse do botão, aperte Enter, aperte Enter de novo e clique no jogo em até 5 segundos.
6. Não use o PC enquanto o bot roda.

Para parar, use **Ctrl+C** no terminal ou leve o mouse ao canto superior esquerdo da tela.

## Ajustes

| Variável | Para que serve |
|---|---|
| `ATRASO_SHINY` | Margem acima do tempo normal. Menor é mais sensível |
| `ESPERA_REINICIO` | Segundos de espera após o reset |
| `ENTRE_A` | Intervalo entre os apertos no A |
| `ESPERA_CARREGAR` | (Lugia) Espera o mapa aparecer |
| `TEMPO_ANDANDO` | (Lugia) Por quanto tempo anda |

Em um PC novo, comece com `ESPERA_REINICIO = 10.0` e `ATRASO_SHINY = 0.5` e reduza aos poucos.

Os tempos dos scripts dependem da velocidade da emulação e do PC. Use uma velocidade **fixa** e, se mudar, reinicie o bot.

## Quando o bot apitar

**Não resete.** Capture o pokémon sem salvar e procure a **estrela vermelha** no resumo. Se tiver, salve.

## Limitações

- A detecção por tempo já encontrou um Zekrom shiny, mas não foi testada com outros pokémon.
- Travadas do PC ou janelas sobre o botão Fight causam alarmes falsos.
- Mover ou redimensionar a janela do Citra exige marcar o botão de novo.

## Aviso

Projeto de fã, sem vínculo com Nintendo, Game Freak ou The Pokémon Company. Não inclui jogos, ROMs nem saves.
