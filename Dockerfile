FROM python:3.11-slim

WORKDIR /vdovenko

COPY 2_vdovenko.py .
COPY env_vdovenko.py .

RUN apt-get update && apt-get install -y bash

CMD ["bash"]