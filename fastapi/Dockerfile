FROM python:3.12-slim

RUN pip3 install --no-cache-dir "fastapi[standard]" asyncpg

COPY fastapi/ fastapi/

EXPOSE 8000

CMD [ "fastapi", "run", "fastapi/main.py" ]