#!/usr/bin/env bash

PID_FILE="/tmp/easy_radio_server.pid"

if [ -f "$PID_FILE" ]; then
    PID=$(cat "$PID_FILE")
    kill "$PID" 2>/dev/null || true
    rm -f "$PID_FILE"
fi

fuser -k 8080/tcp 2>/dev/null || pkill -f "radio_server.py" 2>/dev/null || true
echo "Servidor de rádio encerrado."
