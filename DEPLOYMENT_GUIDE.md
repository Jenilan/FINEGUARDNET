# 🚀 FinGuardNet: Complete Deployment & Architecture Guide

## Table of Contents
1. [Quick Start](#quick-start)
2. [Local Development](#local-development)
3. [Docker Deployment](#docker-deployment)
4. [Kubernetes Production](#kubernetes-production)
5. [Monitoring & Observability](#monitoring--observability)
6. [Performance Tuning](#performance-tuning)
7. [Security](#security)
8. [Troubleshooting](#troubleshooting)

---

## Quick Start

### Prerequisites
```bash
# Python 3.10+
python --version

# Docker (optional)
docker --version

# Kubernetes (optional)
kubectl version --client
```

### Install & Run (5 minutes)

```bash
# Clone and navigate
cd c:\FINE_GUARD

# Create virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -e .

# Run server
python -m uvicorn src.finguardnet.api.app:app --host 127.0.0.1 --port 8010

# Open browser
# http://127.0.0.1:8010
```

---

## Local Development

### Setup Development Environment

```bash
# 1. Clone repository
git clone https://github.com/yourusername/finguardnet.git
cd finguardnet

# 2. Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .\.venv\Scripts\Activate.ps1

# 3. Install dev dependencies
pip install -e ".[dev]"

# 4. Create config file
cp configs/default.yaml configs/local.yaml

# 5. Run tests
pytest tests/ -v

# 6. Start development server with auto-reload
pytest --watch  # if pytest-watch installed
# OR
python -m uvicorn src.finguardnet.api.app:app --reload
```

### Project Structure

```
finguardnet/
├── src/finguardnet/
│   ├── api/              # FastAPI application
│   │   ├── app.py        # Main application setup
│   │   └── routes/       # API endpoints
│   ├── models/           # PyTorch models
│   ├── data/             # Data loading & processing
│   ├── explainers/       # Counterfactual explainer
│   ├── causal/           # Causal discovery
│   ├── training/         # Training loops
│   ├── monitoring/       # Metrics & monitoring
│   └── feedback_system.py
├── tests/                # Test suite
├── configs/              # Configuration files
├── models/               # Saved checkpoints
├── logs/                 # Application logs
├── frontend/             # HTML/CSS dashboard
├── pyproject.toml        # Dependencies
├── Dockerfile            # Container image
├── docker-compose.yml    # Local stack
└── k8s-deployment.yaml  # Kubernetes manifest
```

---

## Docker Deployment

### Build Docker Image

```bash
# Build image
docker build -t finguardnet:latest .
docker tag finguardnet:latest yourregistry/finguardnet:latest

# Push to registry
docker push yourregistry/finguardnet:latest
```

### Run with Docker Compose

```bash
# Start full stack (API + PostgreSQL + Redis + Prometheus + Grafana)
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f api

# Stop
docker-compose down

# Clean everything
docker-compose down -v
```

### Verify Deployment

```bash
# Health check
curl http://localhost:8010/health

# Dashboard
open http://localhost:8010/

# Metrics
curl http://localhost:8010/metrics

# Prometheus
open http://localhost:9090

# Grafana (admin/admin123)
open http://localhost:3000

# pgAdmin (admin@finguardnet.local/admin123)
open http://localhost:5050
```

### Scale Services

```bash
# Scale API to 5 containers
docker-compose up -d --scale api=5

# Note: Load balancing requires nginx or similar
```

---

## Kubernetes Production

### Prerequisites

```bash
# Install kubectl
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/windows/amd64/kubectl.exe"

# Install Helm
choco install kubernetes-helm

# Configure cluster access
kubectl config use-context your-cluster-context
```

### Deploy to Kubernetes

```bash
# Create namespace
kubectl create namespace finguardnet

# Apply manifests
kubectl apply -f k8s-deployment.yaml

# Verify deployment
kubectl get pods -n finguardnet
kubectl get svc -n finguardnet

# Check logs
kubectl logs -f deployment/finguardnet-api -n finguardnet

# Port forward for local testing
kubectl port-forward svc/finguardnet-service 8010:80 -n finguardnet

# Access dashboard
open http://localhost:8010
```

### Rolling Updates

```bash
# Update image
kubectl set image deployment/finguardnet-api \
  finguardnet-api=yourregistry/finguardnet:v1.2.0 \
  -n finguardnet

# Check rollout status
kubectl rollout status deployment/finguardnet-api -n finguardnet

# Rollback if issues
kubectl rollout undo deployment/finguardnet-api -n finguardnet
```

### Monitor Deployment

```bash
# Watch pods
kubectl get pods -n finguardnet --watch

# Describe pod for details
kubectl describe pod [pod-name] -n finguardnet

# Stream logs from all pods
kubectl logs -f -l app=finguardnet -n finguardnet --max-log-requests=10
```

---

## Monitoring & Observability

### Prometheus Setup

Create `monitoring/prometheus.yml`:

```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: 'finguardnet'
    static_configs:
      - targets: ['localhost:8010']
    metrics_path: '/metrics?format=prometheus'
    scrape_interval: 30s
  
  - job_name: 'postgres'
    static_configs:
      - targets: ['localhost:5432']
  
  - job_name: 'redis'
    static_configs:
      - targets: ['localhost:6379']
```

### Grafana Dashboards

Key metrics to track:

- **API Performance**
  - Request latency (p50, p95, p99)
  - Request rate (requests/sec)
  - Error rate (%)
  - Endpoint breakdown

- **Model Performance**
  - ROC-AUC
  - Average Precision
  - Model drift (PSI)
  - False positive rate

- **System Health**
  - CPU usage
  - Memory usage
  - Disk I/O
  - Database connections

### Structured Logging

```python
import json
import logging

# Configure JSON logging
class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_obj = {
            'timestamp': datetime.now(timezone.utc).isoformat(),
            'level': record.levelname,
            'message': record.getMessage(),
            'logger': record.name,
            'trace_id': getattr(record, 'trace_id', 'N/A')
        }
        return json.dumps(log_obj)

handler = logging.StreamHandler()
handler.setFormatter(JSONFormatter())
logger.addHandler(handler)
```

### Distributed Tracing

```python
# Example: Add trace IDs to requests
from fastapi import Request
from uuid import uuid4

@app.middleware("http")
async def add_trace_id(request: Request, call_next):
    trace_id = str(uuid4())
    request.state.trace_id = trace_id
    response = await call_next(request)
    response.headers["X-Trace-ID"] = trace_id
    return response
```

---

## Performance Tuning

### API Optimization

```python
# Use connection pooling
async def get_db():
    return await AsyncPool.connect(DATABASE_URL, min_size=10, max_size=20)

# Cache model embeddings
from functools import lru_cache

@lru_cache(maxsize=10000)
def get_entity_embedding(entity_id: str):
    return model.get_embedding(entity_id)

# Batch requests together
async def batch_explain(transactions: List[Transaction]):
    # Process batch with single GPU inference
    pass
```

### Database Optimization

```sql
-- Create indexes
CREATE INDEX idx_entities_shell_company ON entities(shell_company);
CREATE INDEX idx_transactions_sender_receiver ON transactions(sender_id, receiver_id);
CREATE INDEX idx_transactions_timestamp ON transactions(timestamp DESC);

-- Analyze query plans
EXPLAIN ANALYZE SELECT * FROM transactions WHERE timestamp > NOW() - INTERVAL '7 days';

-- Vacuum and analyze regularly
VACUUM ANALYZE;
```

### Model Optimization

```python
# Use quantization for faster inference
from torch.quantization import quantize_dynamic

quantized_model = quantize_dynamic(model, {nn.Linear}, dtype=torch.qint8)

# Use model pruning
import torch.nn.utils.prune as prune
prune.l1_unstructured(layer, name='weight', amount=0.3)

# Batch inference
outputs = model([batch_of_graphs])
```

---

## Security

### Authentication & Authorization

```python
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from datetime import timedelta
import jwt

security = HTTPBearer()

async def verify_token(credentials: HTTPAuthorizationCredentials):
    try:
        payload = jwt.decode(
            credentials.credentials,
            SECRET_KEY,
            algorithms=["HS256"]
        )
        return payload
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=403, detail="Invalid token")

@app.get("/secure-endpoint")
async def secure_endpoint(token = Depends(verify_token)):
    return {"message": "Secure data"}
```

### Rate Limiting

```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.get("/batch/score")
@limiter.limit("10/minute")
async def batch_score(request: Request, ...):
    pass
```

### HTTPS & TLS

```bash
# Generate self-signed certificate
openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365

# Run with HTTPS
uvicorn app:app --ssl-keyfile=key.pem --ssl-certfile=cert.pem
```

### Environment Variables

```bash
# Never commit secrets
echo ".env" >> .gitignore

# Use environment files
cat > .env << EOF
DATABASE_URL=postgresql://...
REDIS_URL=redis://...
API_KEY=your-secret-key
EOF

# Load in code
from dotenv import load_dotenv
load_dotenv()
```

---

## Troubleshooting

### Common Issues

**Issue: "Model not ready" on startup**
```bash
# Check logs
docker logs finguardnet-api

# Increase timeout
# In app.py: await model_state.wait_ready(timeout=120)
```

**Issue: High latency on `/explain` endpoint**
```bash
# Check GPU availability
nvidia-smi

# Enable caching
# Use @cache decorator for embeddings

# Profile code
from cProfile import run
run('app.run()')
```

**Issue: Database connection errors**
```bash
# Check PostgreSQL
docker logs finguardnet-postgres

# Test connection
psql -U finguard -h localhost -d finguardnet

# Reset database
docker-compose exec postgres psql -U finguard -c "DROP DATABASE finguardnet; CREATE DATABASE finguardnet;"
```

**Issue: Out of memory errors**
```bash
# Reduce batch size in config
batch_size: 32

# Reduce model size
hidden_dim: 128

# Use gradient checkpointing
# torch.utils.checkpoint.checkpoint(layer, x)
```

### Monitoring & Alerting

```yaml
# alerting_rules.yml (Prometheus)
groups:
  - name: finguardnet
    rules:
      - alert: HighErrorRate
        expr: finguardnet_error_rate > 0.05
        for: 5m
        annotations:
          summary: "High error rate on FinGuardNet"
      
      - alert: ModelDrift
        expr: finguardnet_model_drift_psi > 0.1
        for: 1h
        annotations:
          summary: "Model drift detected"
```

### Debugging Commands

```bash
# Check API health
curl -v http://localhost:8010/health

# Trace request
curl -H "X-Trace-ID: debug-123" http://localhost:8010/metrics

# Check model status
curl http://localhost:8010/health | jq .model_status

# Batch score test
curl -X POST http://localhost:8010/batch/score \
  -H "Content-Type: application/json" \
  -d '{
    "transactions": [
      {"transaction_id": "TXN-001", "sender_id": "E001", "receiver_id": "E002", "amount": 50000}
    ]
  }'
```

---

## Performance Benchmarks

Typical performance metrics (single container):

| Metric | Value | Target |
|--------|-------|--------|
| Health check latency | < 5ms | < 10ms |
| Dashboard load | < 100ms | < 200ms |
| Single transaction scoring | 50-100ms | < 500ms |
| Batch score (100 txns) | 2-3 seconds | < 10 seconds |
| Explain endpoint | 200-500ms | < 1s |
| Metrics export | 10-20ms | < 100ms |

---

## Next Steps

1. **Configure Database**: Update `DATABASE_URL` with real connection string
2. **Set Up Monitoring**: Deploy Prometheus + Grafana
3. **Enable Authentication**: Add JWT token validation
4. **Security Audit**: Review and implement security recommendations
5. **Load Testing**: Run k6 or Apache JMeter benchmarks
6. **Blue-Green Deployment**: Set up for zero-downtime updates
7. **Backup & Disaster Recovery**: Implement automated backups
8. **SLA Monitoring**: Track uptime and performance SLAs

---

## Support & Resources

- **Documentation**: See `README.md`
- **Issues**: GitHub Issues
- **Contributing**: See `CONTRIBUTING.md`
- **License**: See `LICENSE`

