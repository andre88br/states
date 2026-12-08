# Gerador de vídeos de mistério

Requisitos: `pip install edge-tts faster-whisper numpy pillow` e `ffmpeg`.

Cada série tem dois arquivos:
- `textos_<serie>.py`: roteiro (frases por cena), palavra de impacto, legendas finais, palavras em destaque
- `registro_<serie>.py`: desenho das cenas (fundo + animação) e efeitos sonoros

Passo a passo (exemplo com a série `et`):
```
python3 voz2.py 1 textos_et          # gera a narração da parte 1 (verifica o idioma frase a frase)
python3 checa.py textos_et 1 2 3 4    # confere de novo cada frase isolada
python3 motor_g.py et 1               # renderiza o vídeo da parte 1
python3 folha.py et ETVarginha        # gera imagens de conferência de cada cena
```
Dyatlov usa `motor.py`, Máscaras usa `motor_m.py`; as séries novas usam `motor_g.py`.

Regra importante da voz: frases muito curtas (1 a 4 palavras) podem sair com sotaque de outra língua. Junte-as com a frase seguinte.
