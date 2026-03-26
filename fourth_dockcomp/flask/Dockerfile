#pull mqsql image
FROM python:3.8-slim
WORKDIR /docker_test_app
COPY requirements.txt .
RUN pip install --no-cache -r requirements.txt
COPY . .

EXPOSE 5000

COPY . /docker_test_app/
CMD [ "python","app.py" ]
