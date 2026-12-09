#!/usr/bin/env bash
# Sirve el curso en http://localhost:8000 para probar progreso, quizzes y certificado.
set -e
cd "$(dirname "$0")"
PORT="${1:-8000}"
echo "Curso disponible en http://localhost:$PORT"
echo "Ctrl+C para detener."
python3 -m http.server "$PORT"
