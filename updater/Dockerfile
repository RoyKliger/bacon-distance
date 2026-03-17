FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install -e .

CMD ["bash", "-c", "python3 updater/updater.py"]
