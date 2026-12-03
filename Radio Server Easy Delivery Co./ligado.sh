#!/usr/bin/env bash

RADIO_DIR="/mnt/4fca8b63-368e-475f-a3c3-13423a21a3a8/SteamLibrary/steamapps/common/Easy Delivery Co/radio easy"
SERVER_SCRIPT="$RADIO_DIR/radio_server.py"
PID_FILE="/tmp/easy_radio_server.pid"

# Encerra instância anterior se existir
if [ -f "$PID_FILE" ]; then
    OLD_PID=$(cat "$PID_FILE")
    kill "$OLD_PID" 2>/dev/null || true
    rm -f "$PID_FILE"
fi
fuser -k 8080/tcp 2>/dev/null || true

nohup python3 "$SERVER_SCRIPT" > /tmp/easy_radio.log 2>&1 &
echo $! > "$PID_FILE"
sleep 0.5
echo "Servidor de rádio iniciado (PID $(cat "$PID_FILE"))."
