pipeline {
  agent any
  triggers { githubPush(); pollSCM('H/2 * * * *') }
  environment {
    DOCKERHUB = credentials('dockerhub')
    AZ = credentials('azure-sp')   // username = appId, password = secret
    TENANT = credentials('azure-tenant')
    RG = 'sms-rg'
    APP = 'CHANGE-ME-app-name'
  }
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Dependencies') { steps { sh 'python3 -m venv .venv && .venv/bin/pip install -r requirements.txt' } }
    stage('Build') { steps { sh '.venv/bin/python -m compileall -q app.py tests' } }
    stage('Test') { steps { sh '.venv/bin/python -m pytest -q' } }
    stage('Docker Build') { steps { sh '''
      V=jk-$(git rev-parse --short HEAD)
      docker build --build-arg APP_VERSION=$V -t $DOCKERHUB_USR/student-app:$V .''' } }
    stage('Publish') { steps { sh '''
      V=jk-$(git rev-parse --short HEAD)
      echo "$DOCKERHUB_PSW" | docker login -u "$DOCKERHUB_USR" --password-stdin
      docker push $DOCKERHUB_USR/student-app:$V''' } }
    stage('Deploy') { steps { sh '''
      V=jk-$(git rev-parse --short HEAD)
      az login --service-principal -u "$AZ_USR" -p "$AZ_PSW" --tenant "$TENANT" -o none
      az webapp config container set -g $RG -n $APP --container-image-name docker.io/$DOCKERHUB_USR/student-app:$V -o none
      az webapp restart -g $RG -n $APP''' } }
    stage('Verify') { steps { sh '''
      V=jk-$(git rev-parse --short HEAD)
      HOST=$(az webapp show -g $RG -n $APP --query defaultHostName -o tsv)
      for i in $(seq 30); do curl -fs https://$HOST/health | grep -q "$V" && exit 0; sleep 10; done
      exit 1''' } }
  }
  post { always { sh 'docker logout; az logout || true' } }
}
