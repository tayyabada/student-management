## Architecture
```mermaid
flowchart LR
  Dev --> GitHub
  GitHub --> Jenkins & Actions[GitHub Actions]
  Jenkins & Actions --> Hub[Docker Hub]
  Jenkins & Actions -->|deploy| Azure[Azure App Service]
  Hub -->|pull| Azure
  User --> Azure --> Monitor[Azure Monitor]
```
## Jenkins pipeline
```mermaid
flowchart LR
  Checkout-->Dependencies-->Build-->Test-->DockerBuild-->Publish-->Deploy-->Verify
```
## GitHub Actions pipeline
```mermaid
flowchart LR
  Push-->Checkout-->Install-->Test-->Build-->PushImage-->OIDC[Azure OIDC login]-->Deploy-->Verify
```