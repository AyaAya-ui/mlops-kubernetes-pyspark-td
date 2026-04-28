# TD Kubernetes — Solution complète

## Prérequis

- Docker Desktop avec Kubernetes activé (Settings → Enable Kubernetes)
- `kubectl` disponible dans le terminal

Vérifier que le cluster tourne :
```bash
kubectl cluster-info
kubectl get nodes
```

---

## 1. QuickStart — API FastAPI en 3 versions

### Construire les images Docker
```bash
cd 1-quickstart

docker build -t api:0.1.0 v0.1.0/
docker build -t api:0.2.0 v0.2.0/
docker build -t api:0.3.0 v0.3.0/
```

### Pod simple
```bash
kubectl apply -f k8s/pod.yaml
kubectl get pods
kubectl describe pod api-pod
kubectl exec -it api-pod -- /bin/bash
kubectl port-forward pod/api-pod 8000:8000
kubectl delete -f k8s/pod.yaml
```

### 3 pods (1 par version)
```bash
kubectl apply -f k8s/pod-multi.yaml
kubectl get pods -l app=api
kubectl delete -f k8s/pod-multi.yaml
```

### Namespaces (dev / qualif / prod)
```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/pod-namespaced.yaml

kubectl get pods -n prod
kubectl get pods -n qualif
kubectl get pods -n dev
kubectl get pods -l environment=dev --all-namespaces

kubectl delete -f k8s/pod-namespaced.yaml
kubectl delete -f k8s/namespace.yaml
```

### Deployment (10 replicas) + Service
```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

kubectl get pods
kubectl get deploy api-deploy
# Accéder à l'API : http://localhost:30001

# Self-healing : supprimer un pod et observer
kubectl delete pod <pod-name>
kubectl get pods --watch

# Changer le nombre de replicas dans deployment.yaml puis :
kubectl apply -f k8s/deployment.yaml

kubectl delete -f k8s/service.yaml
kubectl delete -f k8s/deployment.yaml
```

---

## 2. Iris Fullstack — Client + Serveur ML

### Construire les images
```bash
cd 2-iris

docker build -t mlops-server:0.1.0 server-v0.1.0/
docker build -t mlops-server:0.2.0 server-v0.2.0/
docker build -t mlops-server:0.3.0 server-v0.3.0/
docker build -t mlops-client:latest client/
```

### Déployer sur Kubernetes
```bash
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/backend-service.yaml
kubectl apply -f k8s/frontend-deployment.yaml
kubectl apply -f k8s/frontend-service.yaml

kubectl get pods
kubectl get services

# Interface Streamlit : http://localhost:30002
```

---

## 3. Stratégies de déploiement

### Rolling Update
```bash
cd 3-strategies/rolling-update

kubectl apply -f deployment.yaml
kubectl rollout status deployment/mlops-server

# Pour upgrader : changer l'image dans deployment.yaml puis :
kubectl apply -f deployment.yaml
kubectl rollout status deployment/mlops-server

# Rollback si problème :
kubectl rollout undo deployment/mlops-server
```

### Blue/Green
```bash
cd 3-strategies/blue-green

kubectl apply -f deployments.yaml
kubectl apply -f service.yaml

# Le trafic va vers BLUE (v0.1.0)
# Pour basculer vers GREEN (v0.2.0) :
kubectl patch service mlops-server-svc -p '{"spec":{"selector":{"version":"green"}}}'

# Pour revenir vers BLUE :
kubectl patch service mlops-server-svc -p '{"spec":{"selector":{"version":"blue"}}}'
```

### Canary
```bash
cd 3-strategies/canary

kubectl apply -f deployments.yaml
kubectl apply -f service.yaml

# 90% stable (v0.1.0), 10% canary (v0.2.0)
# Pour augmenter le canary à 50% :
kubectl scale deployment mlops-server-stable --replicas=5
kubectl scale deployment mlops-server-canary --replicas=5

# Pour valider et migrer entièrement :
kubectl scale deployment mlops-server-stable --replicas=0
kubectl scale deployment mlops-server-canary --replicas=10

# Pour rollback :
kubectl scale deployment mlops-server-canary --replicas=0
kubectl scale deployment mlops-server-stable --replicas=10
```

---

## 4. Pratiques avancées

### ConfigMap + Secret
```bash
cd 4-advanced

# Créer les secrets
kubectl create secret generic api-secrets --from-literal=api-key=supersecretkey123
kubectl create secret generic db-secret --from-literal=password=mysecretpassword

# Appliquer le ConfigMap et le déploiement
kubectl apply -f configmap.yaml
kubectl apply -f deployment-with-env.yaml

# Vérifier les variables d'environnement injectées
kubectl exec -it <pod-name> -- env | grep -E "API|LOG"
```

### PVC + PostgreSQL
```bash
kubectl apply -f pvc.yaml
kubectl apply -f postgres-deployment.yaml

kubectl get pvc
kubectl get pods -l app=db

# Vérifier la persistance : supprimer le pod, le nouveau hérite des données
kubectl delete pod <postgres-pod-name>
kubectl get pods --watch
```

### CronJob
```bash
kubectl apply -f cronjob.yaml
kubectl get cronjobs

# Observer les jobs créés toutes les minutes
kubectl get jobs --watch

# Logs du dernier job
kubectl logs -l job-name=<job-name>

kubectl delete -f cronjob.yaml
```

---

## 5. AI Workloads — MCP Server + Agent

### Docker Compose (local)
```bash
cd 5-ai-workloads

docker compose up --build
```

### Kubernetes
```bash
# Construire les images
docker build -t mcp-math:latest mcp-server/
docker build -t agent:latest agent/

# Déployer
kubectl apply -f k8s/mcp-deployment.yaml
kubectl apply -f k8s/agent-deployment.yaml

kubectl get pods
kubectl logs -l app=agent -f

# Scale the agent to 5 replicas
kubectl scale deployment agent --replicas=5

# Scale the MCP server for load balancing
kubectl scale deployment mcp-math --replicas=3
```
