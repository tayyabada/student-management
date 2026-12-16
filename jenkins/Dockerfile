FROM jenkins/jenkins:lts-jdk17
USER root
RUN apt-get update && apt-get install -y python3-venv curl \
 && curl -fsSL https://get.docker.com | sh \
 && python3 -m venv /opt/az && /opt/az/bin/pip install azure-cli \
 && ln -s /opt/az/bin/az /usr/local/bin/az
