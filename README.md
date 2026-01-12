# DevOps Pet Project — CI/CD with GitLab, Docker, Kubernetes & Helm

# Используемые технологии

* **Python / Flask** — web‑приложение
* **Docker** — контейнеризация
* **Docker Compose** — локальный запуск
* **GitHub / GitLab** — управление кодом
* **GitLab CI/CD** — автоматизация
* **Kaniko** — сборка Docker‑образов без privileged runner
* **Kubernetes (kind)** — оркестрация контейнеров
* **Helm** — шаблонизация и деплой

---


# Как запускать проект локально

# Docker Compose

docker compose up --build


# Kubernetes (kind)


kind create cluster

kind load docker-image devops-app:local

kubectl apply -f k8s/


# Helm

helm install devops-app ./helm/devops-app

