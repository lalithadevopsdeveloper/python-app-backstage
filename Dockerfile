FROM python:3.10-alpine

COPY requirements.txt /tmp/requirements.txt
WORKDIR /app
RUN pip install -r /tmp/requirements.txt
COPY /src /app
CMD python /app/app.py
