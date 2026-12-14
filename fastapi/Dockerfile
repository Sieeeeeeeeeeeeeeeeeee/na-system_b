FROM python:3.12-slim

RUN pip3 install fastapi[standard]

COPY fastapi/ fastapi/

EXPOSE 8000

CMD [ "fastapi", "run", "fastapi/main.py" ]