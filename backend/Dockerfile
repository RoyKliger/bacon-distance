FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install -e .

EXPOSE 5000

CMD ["bash", "-c", "python3 bacon_distance/generate_db.py && python3 bacon_distance/app.py"]
