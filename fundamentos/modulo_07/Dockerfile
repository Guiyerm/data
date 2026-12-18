FROM python:3.12-slim
WORKDIR /app
COPY conciliar_en_docker.py /app/conciliar_en_docker.py
USER 10001:10001
ENTRYPOINT ["python", "/app/conciliar_en_docker.py"]
CMD ["/datos/origen.csv", "/datos/destino.csv"]
