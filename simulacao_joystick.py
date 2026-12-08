import os
# Permite que o Pygame continue lendo o controle mesmo com a janela em segundo plano (focada no emulador)
os.environ["SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS"] = "1"

import pygame
import evdev
from evdev import UInput, AbsInfo, ecodes as e
import random
from collections import deque

# Lista de botoes padrao de Gamepad no Linux para mapear todos os botoes do controle fisico
BOTOES_UINPUT = [
    e.BTN_SOUTH, e.BTN_EAST, e.BTN_NORTH, e.BTN_WEST,
    e.BTN_TL, e.BTN_TR, e.BTN_SELECT, e.BTN_START,
    e.BTN_MODE, e.BTN_THUMBL, e.BTN_THUMBR, e.BTN_TR2, e.BTN_TL2
]

# 1. Configuracao do Controle Virtual (uinput) Completo
cap = {
    e.EV_KEY: BOTOES_UINPUT,
    e.EV_ABS: [
        (e.ABS_X, AbsInfo(value=0, min=-32768, max=32767, fuzz=0, flat=0, resolution=0)),
        (e.ABS_Y, AbsInfo(value=0, min=-32768, max=32767, fuzz=0, flat=0, resolution=0)),
        (e.ABS_RX, AbsInfo(value=0, min=-32768, max=32767, fuzz=0, flat=0, resolution=0)),
        (e.ABS_RY, AbsInfo(value=0, min=-32768, max=32767, fuzz=0, flat=0, resolution=0)),
        (e.ABS_HAT0X, AbsInfo(value=0, min=-1, max=1, fuzz=0, flat=0, resolution=0)),
        (e.ABS_HAT0Y, AbsInfo(value=0, min=-1, max=1, fuzz=0, flat=0, resolution=0)),
    ]
}

try:
    ui = UInput(cap, name="Joystick_Condicionado_AOP", vendor=0x045e, product=0x028e, version=0x110)
except PermissionError:
    print("ERRO: Execute 'sudo chmod 666 /dev/uinput' no terminal antes de abrir o programa.")
    exit()

# 2. Inicializacao do Pygame e Controle Fisico
pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("ERRO: Nenhum controle fisico detectado! Conecte o controle e tente novamente.")
    exit()

# Garante que vai pegar o controle fisico real e nao o proprio controle virtual
joy = None
for i in range(pygame.joystick.get_count()):
    j = pygame.joystick.Joystick(i)
    j.init()
    if "Joystick_Condicionado_AOP" not in j.get_name():
        joy = j
        break

if joy is None:
    joy = pygame.joystick.Joystick(0)
    joy.init()

print(f"Controle fisico conectado: {joy.get_name()} ({joy.get_numbuttons()} botoes)")

# Configuracao da Janela
screen = pygame.display.set_mode((650, 520))
pygame.display.set_caption("Condicionamento de Sinal em Joysticks - Demo")
font_title = pygame.font.SysFont("monospace", 18, bold=True)
font_text = pygame.font.SysFont("monospace", 14)
clock = pygame.time.Clock()

modo = 1
hist_x = deque([2.50]*12, maxlen=12)
hist_y = deque([2.50]*12, maxlen=12)

VCC = 5.0
R_P = 10000.0
R_L = 10000.0

def aplicar_efeito_carga(pos_x):
    if pos_x <= 0.001: return 0.0
    if pos_x >= 0.999: return VCC
    r_a = (1.0 - pos_x) * R_P
    r_b = pos_x * R_P
    r_eq = (r_b * R_L) / (r_b + R_L)
    return VCC * (r_eq / (r_a + r_eq))

btn1 = pygame.Rect(35, 430, 170, 50)
btn2 = pygame.Rect(240, 430, 170, 50)
btn3 = pygame.Rect(445, 430, 170, 50)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if btn1.collidepoint(event.pos): modo = 1
            if btn2.collidepoint(event.pos): modo = 2
            if btn3.collidepoint(event.pos): modo = 3
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1: modo = 1
            if event.key == pygame.K_2: modo = 2
            if event.key == pygame.K_3: modo = 3

    raw_x = (joy.get_axis(0) + 1.0) / 2.0
    raw_y = (joy.get_axis(1) + 1.0) / 2.0

    if modo == 1:
        v_x = raw_x * VCC
        v_y = raw_y * VCC
    elif modo == 2:
        ruido_x = random.uniform(-0.45, 0.45) + 0.20
        ruido_y = random.uniform(-0.45, 0.45) - 0.20
        v_x = aplicar_efeito_carga(raw_x) + ruido_x
        v_y = aplicar_efeito_carga(raw_y) + ruido_y
    elif modo == 3:
        sinal_sujo_x = (raw_x * VCC) + random.uniform(-0.45, 0.45)
        sinal_sujo_y = (raw_y * VCC) + random.uniform(-0.45, 0.45)
        hist_x.append(sinal_sujo_x)
        hist_y.append(sinal_sujo_y)
        v_x = sum(hist_x) / len(hist_x)
        v_y = sum(hist_y) / len(hist_y)

    v_x = max(0.0, min(VCC, v_x))
    v_y = max(0.0, min(VCC, v_y))

    out_x = int(((v_x / VCC) * 65535) - 32768)
    out_y = int(((v_y / VCC) * 65535) - 32768)

    ui.write(e.EV_ABS, e.ABS_X, out_x)
    ui.write(e.EV_ABS, e.ABS_Y, out_y)

    # Repassa o segundo analogico (Camera / Botoes C do N64) se existir
    if joy.get_numaxes() >= 4:
        ui.write(e.EV_ABS, e.ABS_RX, int(joy.get_axis(2) * 32767))
        ui.write(e.EV_ABS, e.ABS_RY, int(joy.get_axis(3) * 32767))

    # Repassa o D-Pad (Setinhas) se existir
    if joy.get_numhats() > 0:
        hat_x, hat_y = joy.get_hat(0)
        ui.write(e.EV_ABS, e.ABS_HAT0X, hat_x)
        ui.write(e.EV_ABS, e.ABS_HAT0Y, -hat_y)

    # Repassa TODOS os botoes fisicos para o controle virtual
    botoes_ativos = []
    num_botoes = min(joy.get_numbuttons(), len(BOTOES_UINPUT))
    for i in range(num_botoes):
        estado = joy.get_button(i)
        ui.write(e.EV_KEY, BOTOES_UINPUT[i], estado)
        if estado:
            botoes_ativos.append(str(i))

    ui.syn()

    # --- Desenho da Interface ---
    screen.fill((25, 25, 30))

    center_pos = (325, 165)
    radius = 105
    pygame.draw.circle(screen, (50, 50, 60), center_pos, radius)
    pygame.draw.circle(screen, (120, 120, 140), center_pos, radius, 2)
    pygame.draw.line(screen, (70, 70, 80), (center_pos[0] - radius, center_pos[1]), (center_pos[0] + radius, center_pos[1]), 1)
    pygame.draw.line(screen, (70, 70, 80), (center_pos[0], center_pos[1] - radius), (center_pos[0], center_pos[1] + radius), 1)

    real_px = int(center_pos[0] + ((raw_x - 0.5) * 2 * radius))
    real_py = int(center_pos[1] + ((raw_y - 0.5) * 2 * radius))
    pygame.draw.circle(screen, (90, 90, 90), (real_px, real_py), 10, 2)

    adc_px = int(center_pos[0] + (((v_x / VCC) - 0.5) * 2 * radius))
    adc_py = int(center_pos[1] + (((v_y / VCC) - 0.5) * 2 * radius))
    cor_cursor = (0, 220, 100) if modo != 2 else (240, 70, 70)
    pygame.draw.circle(screen, cor_cursor, (adc_px, adc_py), 14)

    lbl_vx = font_title.render(f"Tensão Eixo X: {v_x:.2f} V", True, (255, 255, 255))
    lbl_vy = font_title.render(f"Tensão Eixo Y: {v_y:.2f} V", True, (255, 255, 255))
    screen.blit(lbl_vx, (205, 295))
    screen.blit(lbl_vy, (205, 325))

    # Mostrador de Botoes Pressionados em Tempo Real
    txt_btn = "Botões ativos: " + (", ".join(botoes_ativos) if botoes_ativos else "Nenhum")
    cor_txt_btn = (0, 255, 120) if botoes_ativos else (150, 150, 160)
    lbl_btns = font_text.render(txt_btn, True, cor_txt_btn)
    screen.blit(lbl_btns, (205, 370))

    for rect, num, texto in [(btn1, 1, "1: Normal"), (btn2, 2, "2: Drift/Carga"), (btn3, 3, "3: AOP+Filtro")]:
        cor_btn = (0, 140, 210) if modo == num else (60, 60, 75)
        pygame.draw.rect(screen, cor_btn, rect, border_radius=8)
        pygame.draw.rect(screen, (180, 180, 200), rect, 2, border_radius=8)
        txt_surf = font_text.render(texto, True, (255, 255, 255))
        txt_rect = txt_surf.get_rect(center=rect.center)
        screen.blit(txt_surf, txt_rect)

    pygame.display.flip()
    clock.tick(60)

ui.close()
pygame.quit()
