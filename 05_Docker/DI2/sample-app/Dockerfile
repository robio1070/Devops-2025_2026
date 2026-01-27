FROM python:3.10-alpine

WORKDIR /app

RUN pip install --no-cache-dir flask

COPY sample_app.py .

EXPOSE 8080

CMD ["python3", "sample_app.py"]
