# 21 Legend Tracker

Python 3.10+; recomendado Python 3.13 o 3.14 de python.org. 

# 21 Legend Tracker

Herramienta de recopilación y análisis de estadísticas para clanes de Clash Royale, desarrollada en Python utilizando la API oficial de Supercell.

## Rankings históricos

- 🏆 Mayor cantidad de victorias.
- 💀 Mayor cantidad de derrotas.
- 📊 Mayor porcentaje de victorias (Win Rate).
- ⚔️ Mayor cantidad de partidas jugadas.

## Rankings diarios

- Mayor cantidad de partidas jugadas.
- Mayor cantidad de derrotas.
- Mayor racha de derrotas consecutivas.

## Próximas funcionalidades

- Almacenamiento de partidas en SQLite.
- Recolección automática cada hora.
- Rankings semanales y de temporada.
- Generación automática de infografías.
- Dashboard de estadísticas.

## Requisitos 

1. Python 
2. Descomprime el ZIP, abre la carpeta `21-legend-tracker` con File > Open Folder en VS Code e instala la extensión Python de Microsoft (`ms-python.python`).
3. Abre Terminal > New Terminal y ejecuta:

```sh
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

En VS Code, Cmd+Shift+P > Python: Select Interpreter > `.venv/bin/python`.

## Pruebas locales (sin token ni conexión a Supercell)

```sh
python -m unittest discover -s tests -v
```

## Token de Supercell

En https://developer.clashroyale.com/ puedes reutilizar tu clave si la IP pública de esta conexión está autorizada. Si cambia, crea una clave para la IP actual. Puedes comprobar la IP pública con `curl -4 https://api.ipify.org; echo` (consulta un servicio externo).

En la terminal zsh de macOS, introduce el token sin mostrarlo:

```zsh
read -rs 'CLASH_API_KEY?Pega tu token: '
export CLASH_API_KEY
printf '\n'
```

El token queda disponible solo en esa sesión y sus procesos hijos. No lo guardes en código ni lo compartas. En una terminal nueva, activa el entorno y vuelve a introducir el token.

Comprueba la API:

```sh
curl -sS -o /dev/null -w 'HTTP %{http_code}\n' \
  -H "Authorization: Bearer $CLASH_API_KEY" \
  'https://api.clashroyale.com/v1/clans/%23GGLV2CL'
```

200: funciona. 403: comprueba clave e IP. 503: servicio no disponible para la consulta; no implica un error de Python.

## Ejecutar

```sh
python tilt.py
python main.py
```

`tilt.py`: pérdidas, racha de derrotas y actividad del día de Tijuana. `main.py`: win rate histórico, batallas totales y CSV si la captura del clan está completa.

## Limitaciones

Solo las últimas 25 batallas disponibles por jugador; si jugó más, el ranking puede ser parcial. Se comparan coronas del primer participante de cada equipo, sin distinguir modos; no es un resultado oficial para todas las modalidades. Un empate o coronas desconocidas rompe la racha. No hay base de datos, automatización ni historial diario. Los CSV históricos de Fedora y su repositorio Git no se incluyen: cópialos desde ese equipo si los necesitas. Los CSV nuevos se guardan en `data/`.
