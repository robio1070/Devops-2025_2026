FROM python
WORKDIR /home/myapp
RUN pip install flask
COPY ./static ./static
COPY ./templates ./templates
COPY sample_app.py .
EXPOSE 8080
CMD ["python3", "sample_app.py"]
