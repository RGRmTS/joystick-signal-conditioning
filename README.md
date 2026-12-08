# 🎮 Analog Signal Conditioning Simulator for Joysticks (Linux / uinput)

[🇺🇸 English](#english) | [🇧🇷 Português](#português)

---

<a name="english"></a>
## 🇺🇸 English

### 📌 About the Project
This is an **academic project** developed for the **Analog Electronics II** course in the Computer Engineering undergraduate program. 

The software demonstrates, in real time, the behavior of analog signals coming from a physical joystick's potentiometers and how hardware signal conditioning solves real-world issues such as **loading effect** and **analog drift**. Using the Linux kernel's `uinput` module, the script creates a **virtual gamepad** that intercepts the physical controller's axes, applies mathematical circuit simulations, and forwards the conditioned signal to the operating system or any external application (such as game emulators).

> **Note on Development & Legal Disclaimer:**
> * **AI Assistance:** Artificial Intelligence tools were used as a programming assistant to structure the Python interface (`pygame`) and Linux kernel device mapping (`evdev`/`uinput`).
> * **Copyright Notice:** **No game files, ROMs, BIOS, or copyrighted software are included** in this repository. The tool acts strictly as a virtual input driver/simulator.

### ⚙️ How the Simulation Works (3 Modes)
The graphical interface displays the real-time voltage ($0\text{V}$ to $5\text{V}$) for the X and Y axes and allows switching between three circuit states:
1. **Mode 1 (`1: Normal`):** Direct pass-through of the ideal raw potentiometer signal ($0\text{V} - 5\text{V}$) without interference.
2. **Mode 2 (`2: Drift/Carga`):** Simulates impedance mismatch (loading effect using a $10\text{k}\Omega$ load resistor $R_L$ over a $10\text{k}\Omega$ potentiometer $R_P$) combined with electrical noise and DC offset (simulating severe joystick drift).
3. **Mode 3 (`3: AOP+Filtro`):** Simulates a hardware **Operational Amplifier (Op-Amp) voltage follower buffer** (eliminating the loading effect due to high input impedance) paired with a **low-pass filter** (implemented via a 12-sample moving average) to suppress noise and stabilize the analog stick.

| Mode 1: Normal | Mode 2: Drift / Loading Effect | Mode 3: Op-Amp Buffer + Filter |
| :---: | :---: | :---: |
| <img width="300" alt="Mode 1" src="https://github.com/user-attachments/assets/20524f4a-74ea-4ec3-b715-1c8e44015be5" /> | <img width="300" alt="Mode 2" src="https://github.com/user-attachments/assets/7aca8912-4544-4e02-b870-809afe1850ef" /> | <img width="300" alt="Mode 3" src="https://github.com/user-attachments/assets/97a9d77d-f942-4c9b-81de-827395129bdc" /> |

### 💻 System Requirements & Dependencies
* **Operating System:** Linux (developed and tested on **Ubuntu-based** distributions, such as Linux Mint). *Note: This project relies on `/dev/uinput` and `evdev`, so it will not run natively on Windows or macOS.*
* **Python:** Python 3.8 or higher.
* **System Packages:** `python3-pip`, `python3-dev`, and kernel `uinput` module support.
* **Python Libraries:**
  * `pygame` (GUI rendering and physical joystick reading)
  * `evdev` (Virtual gamepad creation via Linux `uinput`)

### 🚀 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/RGRmTS/joystick-signal-conditioning.git
   cd joystick-signal-conditioning
   ```

2. **Install the required Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *(On newer Ubuntu/Debian systems, you may need to use a virtual environment `venv` or install `python3-pygame` and `python3-evdev` via `apt`).*

3. **Connect a physical USB/Bluetooth gamepad** to your computer.

4. **Run the startup script:**
   Grant execution permission to the shell script and run it (it will ask for `sudo` password to load the `uinput` kernel module and set permissions on `/dev/uinput`):
   ```bash
   chmod +x iniciar_demo.sh
   ./iniciar_demo.sh
   ```

5. **Controls:**
   * Click the on-screen buttons or press keys **`1`**, **`2`**, or **`3`** to switch between simulation modes.
   * Open any gamepad tester or emulator and select **`Joystick_Condicionado_AOP`** as the input device to feel the circuit behavior in real time.

---

<a name="português"></a>
## 🇧🇷 Português

### 📌 Sobre o Projeto
Este é um **projeto acadêmico** desenvolvido para a disciplina de **Eletrônica Analógica II** do curso de graduação em Engenharia da Computação.

O software demonstra, em tempo real, o comportamento dos sinais analógicos provenientes dos potenciômetros de um joystick físico e como o condicionamento de sinais em hardware resolve problemas práticos como o **efeito de carga** e o **drift (desvio) analógico**. Utilizando o módulo `uinput` do kernel Linux, o script cria um **controle virtual** que intercepta os eixos do controle físico, aplica simulações matemáticas de circuitos eletrônicos e repassa o sinal condicionado para o sistema operacional ou qualquer aplicação externa (como emuladores).

> **Transparência e Avisos Legais:**
> * **Uso de Inteligência Artificial:** Ferramentas de IA foram utilizadas como auxílio no desenvolvimento do código para estruturar a interface gráfica (`pygame`) e o mapeamento de dispositivos virtuais no kernel Linux (`evdev`/`uinput`).
> * **Direitos Autorais:** **Nenhum arquivo de jogo, ROM, BIOS ou software protegido por direitos autorais acompanha este repositório.** O projeto atua estritamente como um simulador e driver de entrada virtual.

### ⚙️ Como a Simulação Funciona (3 Modos)
A interface gráfica exibe a tensão em tempo real ($0\text{V}$ a $5\text{V}$) nos eixos X e Y e permite alternar entre três cenários de circuito:
1. **Modo 1 (`1: Normal`):** Repasse direto do sinal bruto ideal do potenciômetro ($0\text{V} - 5\text{V}$) sem interferências.
2. **Modo 2 (`2: Drift/Carga`):** Simula o descasamento de impedâncias (efeito de carga aplicando um resistor de carga $R_L = 10\text{k}\Omega$ sobre um potenciômetro $R_P = 10\text{k}\Omega$) somado a ruído elétrico e *offset* DC (simulando um controle com *drift* severo).
3. **Modo 3 (`3: AOP+Filtro`):** Simula a atuação de um **Amplificador Operacional (AOP) na configuração Buffer / Seguidor de Tensão** (eliminando o efeito de carga devido à sua altíssima impedância de entrada) aliado a um **filtro passa-baixas** (implementado via média móvel de 12 amostras) para atenuar ruídos e estabilizar o analógico.

| Modo 1: Normal | Modo 2: Drift / Efeito de Carga | Modo 3: Buffer AOP + Filtro |
| :---: | :---: | :---: |
| <img width="300" alt="Modo 1" src="https://github.com/user-attachments/assets/20524f4a-74ea-4ec3-b715-1c8e44015be5" /> | <img width="300" alt="Modo 2" src="https://github.com/user-attachments/assets/7aca8912-4544-4e02-b870-809afe1850ef" /> | <img width="300" alt="Modo 3" src="https://github.com/user-attachments/assets/97a9d77d-f942-4c9b-81de-827395129bdc" /> |

### 💻 Requisitos do Sistema e Dependências
* **Sistema Operacional:** Linux (desenvolvido e testado em distribuições **baseadas em Ubuntu**, como o Linux Mint). *Nota: Como o projeto depende diretamente de `/dev/uinput` e da biblioteca `evdev`, ele foi projetado exclusivamente para Linux e não funciona nativamente no Windows ou macOS.*
* **Python:** Python 3.8 ou superior.
* **Pacotes do Sistema:** `python3-pip`, `python3-dev` e suporte ao módulo `uinput` no kernel.
* **Bibliotecas Python:**
  * `pygame` (Renderização da interface gráfica e leitura do controle físico)
  * `evdev` (Criação do gamepad virtual via `uinput` do Linux)

### 🚀 Instalação e Execução

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/RGRmTS/joystick-signal-conditioning.git
   cd joystick-signal-conditioning
   ```

2. **Instale as dependências Python necessárias:**
   ```bash
   pip install -r requirements.txt
   ```
   *(Em versões mais recentes do Ubuntu/Mint, caso prefira usar os pacotes do sistema, você pode instalar via `sudo apt install python3-pygame python3-evdev`).*

3. **Conecte um controle físico (USB ou Bluetooth)** ao computador.

4. **Execute o script de inicialização:**
   Dê permissão de execução ao script shell e execute-o (será solicitada a senha `sudo` para carregar o módulo `uinput` do kernel e liberar a permissão de escrita em `/dev/uinput`):
   ```bash
   chmod +x iniciar_demo.sh
   ./iniciar_demo.sh
   ```

5. **Controles:**
   * Clique nos botões na tela ou pressione as teclas **`1`**, **`2`** ou **`3`** para alternar entre os modos de operação.
   * Abra qualquer testador de controles no Linux ou emulador e selecione o dispositivo **`Joystick_Condicionado_AOP`** para testar a resposta do circuito na prática.
