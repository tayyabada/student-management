# Steps you run (screenshot each)

## 1. Git and GitHub
    git init -b main && git add . && git commit -m "Initial app"
    git remote add origin https://github.com/USER/REPO.git && git push -u origin main
Add members as collaborators. Create Issues and a Project board. Each member:
    git clone URL ; git switch -c feature/name ; git add . ; git commit -m "..." ; git push -u origin feature/name
Open a PR, have a teammate review, merge. Also run: git status, log, fetch, pull, branch, checkout, merge.
Merge conflict: two branches edit the same <h1> line; merge one, then `git merge main` in the other, fix, commit.

## 2. Docker Hub
    docker login ; docker tag student-app USER/student-app:v1 ; docker push USER/student-app:v1
On another machine: docker run -p 8000:8000 USER/student-app:v1

## 3. Azure (Cloud Shell)
    az group create -n sms-rg -l <allowed-region>
    az appservice plan create -g sms-rg -n sms-plan --is-linux --sku B1
    az webapp create -g sms-rg -p sms-plan -n APPNAME --container-image-name docker.io/USER/student-app:v1
    az webapp config appsettings set -g sms-rg -n APPNAME --settings WEBSITES_PORT=8000 SECRET_KEY=<random> WEBSITES_ENABLE_APP_SERVICE_STORAGE=true DB_PATH=/home/data/students.db
B1 is billed (check your student credit) and avoids the F1 daily CPU quota. Delete the group after grading.

## 4. Jenkins
    docker build -t my-jenkins jenkins
    docker run -d -p 8080:8080 -u root -v jenkins_home:/var/jenkins_home -v /var/run/docker.sock:/var/run/docker.sock --name jenkins my-jenkins
(root + Docker socket is for a local demo only.)
Plugins: suggested set plus GitHub. Credentials: dockerhub (user/token), azure-sp (user/password), azure-tenant (secret text).
    az ad sp create-for-rbac -n sms-jenkins --role contributor --scopes $(az group show -n sms-rg --query id -o tsv)
Set APP in Jenkinsfile. New Item > Pipeline > Pipeline script from SCM > branch main.
Webhook: http://PUBLIC-URL/github-webhook/ (localhost cannot receive it; polling covers that).

## 5. GitHub Actions (OIDC)
Create an app registration, give it Contributor on sms-rg, add a federated credential: GitHub, your repo, entity Environment = production.
Secrets: DOCKERHUB_USERNAME, DOCKERHUB_TOKEN, AZURE_CLIENT_ID, AZURE_TENANT_ID, AZURE_SUBSCRIPTION_ID. Variable: APP_NAME.
Both pipelines deploy on a push to main: disable one while demonstrating the other.

## 6. Scenarios
A success: change the heading, merge to main.
B failed build: change "ok" to "bad" in the test, push, screenshot the failure, revert.
C release: add a feature (e.g. delete course) by PR.
D recovery:
    az webapp config container set -g sms-rg -n APPNAME --container-image-name docker.io/USER/student-app:<good-tag>
    az webapp restart -g sms-rg -n APPNAME

## 7. Monitoring
    az webapp log config -g sms-rg -n APPNAME --docker-container-logging filesystem
    az webapp log tail -g sms-rg -n APPNAME
Portal: Deployment Center logs, Metrics, Application Insights > Availability test on /health.
