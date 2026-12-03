# 📻 Radio Server Easy Delivery Co.

Um servidor proxy local leve em **Python 3 + FFmpeg** feito para Linux que converte e padroniza streams de rádios online (HTTPS moderno, AAC+, Icecast, Shoutcast, etc.) em fluxos **MP3 contínuos (`audio/mpeg`)** compatíveis com o mod **Easy Radio** no jogo *Easy Delivery Co.*

## 🎯 Por que este projeto existe?

O ambiente Unity/Mono do jogo (executado via Proton/Wine no Linux) e o decodificador interno do mod **Easy Radio** costumam enfrentar limitações com:

* Certificados **HTTPS / TLS** modernos.
* Codecs como **AAC / AAC+** ou redirecionamentos de playlists.
* Links que não entregam quadros MP3 puros na inicialização do stream.

O **Radio Server Easy Delivery Co.** resolve isso rodando localmente em `http://127.0.0.1:8080`, transcodificando qualquer stream da internet em tempo real via `ffmpeg` para MP3 padrão (`44.1 kHz`, `128 kbps`, estéreo) e permitindo que o rádio do veículo dentro do jogo funcione nativamente — mantendo o **áudio 3D** e o **efeito de som abafado** ao sair da cabine.

## 📂 Estrutura do Projeto

Os arquivos do projeto ficam dentro da pasta [`Radio Server Easy Delivery Co.`](https://github.com/kayronnBR/Radio-Server-Easy-Delivery-Co./tree/main/Radio%20Server%20Easy%20Delivery%20Co.):

```text
Radio-Server-Easy-Delivery-Co./
└── Radio Server Easy Delivery Co./
    ├── radio_server.py     # Servidor HTTP local que faz a ponte e transcodificação para MP3
    ├── ligado.sh           # Script para iniciar o servidor em segundo plano
    └── desligado.sh        # Script para encerrar o servidor e liberar a porta 8080
```

## ⚙️ Pré-requisitos

1. **Mod Easy Radio instalado no jogo:**
   * É obrigatório ter o mod **Easy Radio** (com BepInEx) já instalado e funcionando no *Easy Delivery Co.* para poder configurar as URLs das estações.
   * Baixe o mod no Nexus Mods: [Easy Radio - Nexus Mods](https://www.nexusmods.com/easydeliveryco/mods/20)

2. **Python 3 e FFmpeg no Linux:**
   * **Ubuntu / Debian / Linux Mint:**
     ```bash
     sudo apt update && sudo apt install -y python3 ffmpeg
     ```
   * **Arch Linux / Manjaro:**
     ```bash
     sudo pacman -Syu python ffmpeg
     ```
   * **Fedora:**
     ```bash
     sudo dnf install -y python3 ffmpeg
     ```

## 🚀 Instalação e Configuração

### 1. Clone o repositório e dê permissão aos scripts

```bash
git clone https://github.com/kayronnBR/Radio-Server-Easy-Delivery-Co..git
cd "Radio-Server-Easy-Delivery-Co./Radio Server Easy Delivery Co."
chmod +x radio_server.py ligado.sh desligado.sh
```

> **Nota:** Atualize a variável `RADIO_DIR` dentro do arquivo `ligado.sh` para apontar para o caminho completo da pasta onde você salvou os arquivos.

### 2. Encontre rádios e configure o `radio_server.py`

Você pode buscar URLs de streams de rádios do mundo todo gratuitamente no **[Radio Browser](https://www.radio-browser.info)**.

Depois de copiar o link direto do stream (`.mp3`, `.aac`, Icecast/Shoutcast, etc.), abra o arquivo `radio_server.py` e adicione no dicionário `STATIONS`:

```python
STATIONS = {
    "/metropolitana.mp3": "https://ice.fabricahost.com.br/metropolitana985sp",
    "/hunterlofi.mp3": "https://live.hunter.fm/lofi_normal",
    "/jovempan_florianopolis.mp3": "https://live.paineldj.com.br/proxy/jfloripa?mp=/stream",
}
```

> **Dica:** Evite espaços, acentos ou caracteres especiais nos nomes das rotas locais (ex.: use `/jovempan_florianopolis.mp3`).

### 3. Configure o mod Easy Radio (`diyksfol.easyradio.cfg`)

Abra o arquivo de configuração do mod em `BepInEx/config/diyksfol.easyradio.cfg` e aponte as estações para o endereço local `http://127.0.0.1:8080/...`:

* `http://127.0.0.1:8080/metropolitana.mp3`
* `http://127.0.0.1:8080/hunterlofi.mp3`
* `http://127.0.0.1:8080/jovempan_florianopolis.mp3`

> **Atenção:** Certifique-se de configurar frequências dentro da escala aceita pelo jogo (**`88.1` a `107.9` MHz**).

## 🎮 Automação com a Steam (Iniciar e Parar Automaticamente)

Para que o servidor inicie automaticamente ao abrir o jogo pela Steam e seja encerrado assim que você sair do jogo:

1. Na **Steam**, clique com o botão direito em **Easy Delivery Co.** > **Propriedades**.
2. Em **Opções de Inicialização**, adicione o comando abaixo (ajustando o caminho entre aspas para a sua pasta):

```bash
"/caminho/para/Radio Server Easy Delivery Co./ligado.sh" && %command%; "/caminho/para/Radio Server Easy Delivery Co./desligado.sh"
```

## 🛠️ Uso Manual e Diagnóstico

* **Iniciar manualmente:**
  ```bash
  ./ligado.sh
  ```

* **Parar manualmente:**
  ```bash
  ./desligado.sh
  ```

* **Testar uma estação no terminal:**
  ```bash
  curl -I --max-time 5 http://127.0.0.1:8080/metropolitana.mp3
  ```

* **Verificar logs do servidor:**
  ```bash
  cat /tmp/easy_radio.log
  ```

## 📜 Licença

Este projeto é distribuído sob a licença MIT. Sinta-se à vontade para modificar, adicionar novas rádios e compartilhar com a comunidade.
