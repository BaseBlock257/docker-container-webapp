# Docker Containerized Web Application

## Project Overview

This project demonstrates how to deploy a simple web application using Docker containerization.
A Python Flask web application is packaged into a Docker image and executed as a container, allowing it to run consistently across different environments.

---

## Technologies Used

* Python
* Flask
* Docker
* Git
* GitHub

---

## Project Structure

```
container-webapp
│
├── app.py
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## Prerequisites

Before running the project install:

* Python
* Docker Desktop
* Git

---

## Step 1: Clone the Repository

```
git clone https://github.com/BaseBlock257/docker-container-webapp.git
cd docker-container-webapp
```

---

## Step 2: Build Docker Image

```
docker build -t my-webapp .
```

This command builds a Docker image using the Dockerfile in the project directory.

---

## Step 3: Run Docker Container

```
docker run -p 5000:5000 my-webapp
```

This command starts the container and maps container port **5000** to the host machine.

---

## Step 4: Run Container in Background

```
docker run -d -p 5000:5000 my-webapp
```

Runs the container in detached mode.

---

## Step 5: View Running Containers

```
docker ps
```

Displays currently running containers.

---

## Step 6: Access the Application

Open your browser and go to:

```
http://localhost:5000
```

The Flask web application will be displayed.

---

## Docker Commands Used

```
docker --version
docker info
docker build -t my-webapp .
docker images
docker run -p 5000:5000 my-webapp
docker run -d -p 5000:5000 my-webapp
docker ps
```

---

## Conclusion

This project demonstrates how Docker containerization simplifies application deployment by packaging the application and its dependencies into a portable container environment.
