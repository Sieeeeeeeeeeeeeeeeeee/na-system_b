FROM python:3.12-slim

COPY fastapi/ /app/fastapi/

WORKDIR /app

RUN pip install --no-cache-dir fastapi[standard]

EXPOSE 8000

CMD ["fastapi", "run", "fastapi/main.py"]
