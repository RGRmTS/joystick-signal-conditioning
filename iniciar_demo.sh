#!/bin/bash

# Garante que o script rode no diretorio onde ele esta localizado
cd "$(dirname "$0")"

# Carrega o modulo uinput do kernel Linux e libera permissao de leitura/escrita
sudo modprobe uinput
sudo chmod 666 /dev/uinput

# Encerra instancias anteriores caso o programa ja esteja rodando
pkill -f simulacao_joystick.py

# Inicia o simulador em Python
python3 simulacao_joystick.py
