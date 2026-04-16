FROM public.ecr.aws/docker/library/python:3.11-slim
WORKDIR /app
COPY app/ .
ENV VERSION=v1.0
CMD ["python", "procesador.py"]
