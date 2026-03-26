# Docker Test Project

This project contains several sub-projects demonstrating different aspects of Docker, Docker Compose, and Flask/MySQL integration.

## Project Structure

- `first_proj/`: A basic Python application running in a Docker container.
- `second_flask_proj/`: A Flask application containerized with Docker, demonstrating a multi-route Flask app.
- `third_docker_network/`: A Flask application interacting with a MySQL database, both running in separate Docker containers within a custom Docker network.
- `fourth_dockcomp/`: A Docker Compose setup orchestrating a Flask application and a MySQL database, with a health check for the database.
- `fifth_volume/`: A MySQL database container demonstrating Docker volumes for persistent data.

## Sub-projects Details

### `first_proj/`

**Description:** A simple Python application that prints "app on docker".

**Dockerfile:**
```dockerfile
FROM python:3.8-slim
WORKDIR /docker_test_app
COPY . /docker_test_app/
CMD [ "python","app.py" ]
```

**To Run:**
1. Build the Docker image: `docker build -t first_proj .`
2. Run the container: `docker run first_proj`

### `second_flask_proj/`

**Description:** A Flask web application with multiple routes (`/`, `/about`, `/contact`).

**Dockerfile:**
```dockerfile
FROM python:3.8-slim
WORKDIR /docker_test_app
COPY requirements.txt .
RUN pip install --no-cache -r requirements.txt
COPY . .
COPY . /docker_test_app/
CMD [ "python","app.py" ]
```

**Requirements:** `flask`

**To Run:**
1. Build the Docker image: `docker build -t second_flask_proj .`
2. Run the container: `docker run -p 5000:5000 second_flask_proj`
3. Access the application at `http://localhost:5000`

### `third_docker_network/`

**Description:** A Flask application that connects to a MySQL database to insert data, all orchestrated within a custom Docker network.

**Flask Dockerfile:**
```dockerfile
FROM python:3.8-slim
WORKDIR /docker_test_app
COPY requirements.txt .
RUN pip install --no-cache -r requirements.txt
COPY . .
EXPOSE 5000
COPY . /docker_test_app/
CMD [ "python","app.py" ]
```

**Flask Requirements:** `flask`, `pymysql`, `cryptography`

**MySQL Dockerfile:**
```dockerfile
FROM mysql:8.0
ENV MYSQL_ROOT_PASSWORD=demopassword
ENV MYSQL_DATABASE=demodb
COPY init.sql /docker-entrypoint-initdb.d/
EXPOSE 3307
```

**MySQL `init.sql`:**
```sql
USE demodb;
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    city VARCHAR(255) NOT NULL,
    temp FLOAT NOT NULL UNIQUE
);
```

**To Run:**
1. Build Flask image: `docker build -t third_flask_app third_docker_network/flask`
2. Build MySQL image: `docker build -t third_mysql third_docker_network/mysql`
3. Create a Docker network: `docker network create my_network`
4. Run MySQL container: `docker run -d --name mysql_container --network my_network -p 3307:3306 third_mysql`
5. Run Flask container: `docker run -d --name flask_container --network my_network -p 5000:5000 third_flask_app`
6. Access the application at `http://localhost:5000` and `http://localhost:5000/insert_data`

### `fourth_dockcomp/`

**Description:** Demonstrates Docker Compose to set up a Flask application and a MySQL database. Includes a health check for the MySQL service.

**`docker-compose.yml`:**
```yaml
version: '3.1'

services:
  mysql_container:
    image: mysql:8.0
    container_name: mysql_container
    restart: always
    command: --default-authentication-plugin=mysql_native_password
    environment:
      MYSQL_ROOT_PASSWORD: demopassword
      MYSQL_DATABASE: demodb
    ports:
      - "3307:3306"
    healthcheck:
      test: ["CMD", "mysqladmin", "ping", "-h", "localhost", "-u", "root", "-p$${MYSQL_ROOT_PASSWORD}"]
      interval: 10s
      timeout: 5s
      retries: 5
    volumes:
      - ./mysql/init.sql:/docker-entrypoint-initdb.d/init.sql
  
  flask_network_container:
    build: flask/.
    container_name: flask_network_container
    restart: always
    depends_on:
      mysql_container:
        condition: service_healthy
    ports:
      - "5000:5000"
```

**Flask Dockerfile:** (Same as `third_docker_network/flask/Dockerfile`)

**Flask Requirements:** (Same as `third_docker_network/flask/requirements.txt`)

**MySQL `init.sql`:** (Same as `third_docker_network/mysql/init.sql`)

**To Run:**
1. Navigate to `fourth_dockcomp/` directory.
2. Run Docker Compose: `docker-compose up --build -d`
3. Access the application at `http://localhost:5000` and `http://localhost:5000/insert_data`

### `fifth_volume/`

**Description:** A MySQL database container configured to use a Docker volume for persistent data storage.

**MySQL Dockerfile:** (Same as `third_docker_network/mysql/Dockerfile`)

**MySQL `init.sql`:** (Same as `third_docker_network/mysql/init.sql`)

**To Run (example with named volume):**
1. Create a Docker volume: `docker volume create my_mysql_data`
2. Run the MySQL container: `docker run -d --name fifth_mysql_vol -p 3307:3306 -e MYSQL_ROOT_PASSWORD=demopassword -e MYSQL_DATABASE=demodb -v my_mysql_data:/var/lib/mysql fifth_volume/mysql`

