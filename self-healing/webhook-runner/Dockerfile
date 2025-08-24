FROM python:3.11-slim

# Ansible + Docker CLI so we can run 'docker restart' from inside the container
RUN apt-get update &&     apt-get install -y --no-install-recommends ansible docker.io &&     rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py run.sh /app/
RUN chmod +x /app/run.sh

EXPOSE 9000
CMD ["python", "/app/app.py"]
