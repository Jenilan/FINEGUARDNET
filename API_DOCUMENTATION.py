"""
FinGuardNet API Documentation & Guide
=====================================

This document outlines all endpoints available in the production FinGuardNet API.
Perfect for your resume/portfolio video.
"""

# API OVERVIEW
# ============

BASE_URL = "http://127.0.0.1:8010"

# ============================================================================
# SECTION 1: CORE SCORING & EXPLANATION ENDPOINTS
# ============================================================================

class Endpoints_Scoring:
    """Transaction scoring and explanation endpoints"""
    
    POST = f"{BASE_URL}/api/v1/explain"
    """
    Explain a transaction's suspicion score with counterfactual analysis.
    
    REQUEST:
    {
        "transaction_id": 42,
        "interventions": {
            "offshore_risk": 0.1,
            "legitimacy_score": 0.95
        }
    }
    
    RESPONSE:
    {
        "transaction_id": 42,
        "baseline_score": 0.87,
        "risk_level": "high",
        "top_risk_factors": ["offshore_risk", "shell_company", "txn_velocity"],
        "causal_factors": {
            "offshore_risk": 0.45,
            "shell_company": 0.38,
            "txn_velocity": 0.28,
            "pep_flag": 0.15
        },
        "counterfactual_scenarios": [
            {
                "feature": "offshore_risk",
                "intervention_value": 0.1,
                "counterfactual_score": 0.67,
                "delta": -0.20
            }
        ],
        "narrative": "Transaction 42 was scored at 87% risk..."
    }
    
    USE CASES:
    - Investigator review: "Why was this flagged?"
    - What-if analysis: "What needs to change to lower risk?"
    - Training: Understanding model decisions
    """


class Endpoints_BatchScoring:
    """Batch scoring for portfolio risk assessment"""
    
    POST = f"{BASE_URL}/api/v1/batch-score"
    """
    Score multiple transactions efficiently.
    
    REQUEST:
    {
        "transaction_ids": [1, 2, 3, ..., 1000],
        "return_explanations": false
    }
    
    RESPONSE:
    {
        "total": 1000,
        "high_risk_count": 47,
        "medium_risk_count": 123,
        "low_risk_count": 830,
        "scores": [
            {"transaction_id": 1, "score": 0.92, "risk_level": "high"},
            ...
        ]
    }
    
    USE CASES:
    - Portfolio-level AML screening
    - Daily risk reports
    - Batch investigation prioritization
    """


# ============================================================================
# SECTION 2: INVESTIGATOR FEEDBACK & ONLINE LEARNING
# ============================================================================

class Endpoints_Feedback:
    """Feedback collection for model improvement"""
    
    POST = f"{BASE_URL}/api/v1/feedback"
    """
    Record investigator's ground truth determination.
    
    REQUEST:
    {
        "transaction_id": 42,
        "true_label": 1,  // 0=legitimate, 1=suspicious
        "investigator_id": "INVEST_john_doe",
        "notes": "Related to known crime network. Confirmed AML.",
        "model_prediction": 0.87
    }
    
    RESPONSE:
    {
        "status": "recorded",
        "transaction_id": 42,
        "buffer_size": 347
    }
    
    SIDE EFFECTS:
    - Feedback accumulated in buffer
    - Automatic retraining triggered every 100 samples
    - Model continuously improves from investigator corrections
    
    USE CASES:
    - Close investigation feedback loops
    - Online learning from real AML cases
    - Model drift correction
    """
    
    GET = f"{BASE_URL}/api/v1/feedback/statistics"
    """
    Get feedback collection statistics.
    
    RESPONSE:
    {
        "total_samples": 12450,
        "true_positive_rate": 0.94,
        "false_positive_rate": 0.08,
        "model_improvement": 0.03,  // AUC delta
        "last_retrain": "2026-04-01T12:34:56Z",
        "retraining_count": 124,
        "disagreement_rate": 0.12
    }
    
    USE CASES:
    - Monitor model accuracy
    - Audit trail compliance
    - Model health dashboard
    """


# ============================================================================
# SECTION 3: MODEL MANAGEMENT & VERSIONING
# ============================================================================

class Endpoints_ModelManagement:
    """Production model versioning and deployment"""
    
    GET_VERSIONS = f"{BASE_URL}/api/v1/model/versions"
    """
    List all available model checkpoints.
    
    RESPONSE:
    {
        "checkpoints": [
            {
                "version_id": "v1.2.3_2026-04-01T12-34-56",
                "created_at": "2026-04-01T12:34:56Z",
                "metrics": {
                    "roc_auc": 0.924,
                    "avg_precision": 0.876,
                    "f1_score": 0.845
                },
                "is_active": true,
                "description": "Production model"
            },
            {
                "version_id": "v1.2.2_2026-03-29T10-15-22",
                "created_at": "2026-03-29T10:15:22Z",
                "metrics": {
                    "roc_auc": 0.918,
                    "avg_precision": 0.868,
                    "f1_score": 0.838
                },
                "is_active": false,
                "description": "Previous version"
            }
        ]
    }
    
    USE CASES:
    - Model comparison
    - A/B testing between versions
    - Performance regression detection
    - Model rollback
    """
    
    POST_ACTIVATE = f"{BASE_URL}/api/v1/model/activate/v1.2.2_2026-03-29T10-15-22"
    """
    Switch to specific model version without restart.
    
    RESPONSE:
    {
        "status": "activated",
        "version_id": "v1.2.2_2026-03-29T10-15-22",
        "timestamp": "2026-04-01T13:00:00Z"
    }
    
    USE CASES:
    - Rollback if new version has issues
    - Fast deployment without downtime
    - A/B testing between versions
    """
    
    POST_RETRAIN = f"{BASE_URL}/api/v1/model/retrain"
    """
    Trigger manual model retraining.
    
    RESPONSE:
    {
        "status": "retrain_initiated",
        "timestamp": "2026-04-01T13:00:00Z",
        "feedback_samples": 540,
        "estimated_duration_seconds": 300
    }
    
    USE CASES:
    - Manual retrain after data updates
    - Debugging model performance
    - Validation of new config
    """


# ============================================================================
# SECTION 4: MONITORING & DRIFT DETECTION
# ============================================================================

class Endpoints_Monitoring:
    """Production monitoring and alerting"""
    
    GET_DRIFT = f"{BASE_URL}/api/v1/monitoring/drift"
    """
    Get current model drift metrics.
    
    RESPONSE:
    {
        "drift_detected": false,
        "psi_value": 0.08,  // Population Stability Index
        "ks_statistic": 0.15,  // Kolmogorov-Smirnov test
        "drift_level": "normal",  // normal | medium | high
        "recommendations": [
            "Continue monitoring"
        ],
        "timestamp": "2026-04-01T13:00:00Z"
    }
    
    METRICS EXPLAINED:
    - PSI < 0.1: No significant drift
    - PSI 0.1-0.25: Minor drift, monitor
    - PSI > 0.25: Significant drift, retrain recommended
    
    - KS < 0.2: Similar distributions
    - KS 0.2-0.3: Some divergence
    - KS > 0.3: Significant drift
    
    USE CASES:
    - Detect concept drift
    - Identify when retraining needed
    - Monitor data quality
    - SLA compliance
    """
    
    GET_HEALTH = f"{BASE_URL}/health"
    """
    Simple health check.
    
    RESPONSE:
    {
        "status": "healthy",
        "model_status": "ready",
        "requests_served": 1247
    }
    
    USE CASES:
    - Load balancer health checks
    - Container orchestration
    - Uptime monitoring
    """


# ============================================================================
# SECTION 5: ACTIVE LEARNING & INVESTIGATION
# ============================================================================

class Endpoints_ActiveLearning:
    """Smart investigator workload prioritization"""
    
    GET_SUGGESTIONS = f"{BASE_URL}/api/v1/active-learning/suggestions?limit=10"
    """
    Get top transactions for investigator review.
    
    Uses active learning to maximize investigator value:
    - Uncertainty sampling: Near decision boundary
    - Hard example mining: Model mistakes
    - Rare class prioritization: Suspicious transactions
    
    RESPONSE:
    {
        "suggestions": [
            {
                "transaction_id": 42,
                "model_score": 0.51,
                "uncertainty": 0.45,
                "reason": "Uncertain prediction near decision boundary",
                "recommended_priority": "high"
            },
            {
                "transaction_id": 127,
                "model_score": 0.78,
                "uncertainty": 0.22,
                "reason": "Hard example mining - model disagreement",
                "recommended_priority": "high"
            }
        ]
    }
    
    USE CASES:
    - Investigator work prioritization
    - Maximize value of limited resources
    - Continuous model improvement
    """


class Endpoints_Investigation:
    """Detailed investigation tools"""
    
    GET_ENTITY_PROFILE = f"{BASE_URL}/api/v1/entities/E12345/profile"
    """
    Get comprehensive risk profile for entity.
    
    RESPONSE:
    {
        "entity_id": "E12345",
        "name": "Acme Corporation Ltd.",
        "shell_company_risk": 0.35,
        "offshore_risk": 0.42,
        "pep_flag": false,
        "sanction_flag": false,
        "transaction_count": 47,
        "total_volume": 2500000.00,
        "network_connections": 12,
        "investigation_status": "under_review",
        "related_entities": ["E12346", "E12347"]
    }
    
    USE CASES:
    - Investigator deep-dive
    - Risk profiling
    - Network analysis
    - Enhanced due diligence (EDD)
    """


# ============================================================================
# SECTION 6: DASHBOARD & METRICS
# ============================================================================

class Endpoints_Dashboard:
    """Interactive web dashboard"""
    
    GET_HOME = f"{BASE_URL}/"
    """
    Interactive dashboard with:
    - Real-time metrics
    - Risk alerts
    - Investigation queue
    - Model performance
    - Drift monitoring
    
    Auto-refreshes every 5 seconds
    """
    
    GET_METRICS = f"{BASE_URL}/metrics"
    """
    Comprehensive metrics endpoint.
    
    Supports multiple formats:
    - /metrics (HTML dashboard)
    - /metrics?format=json (JSON API)
    - /metrics?format=prometheus (Prometheus scrape format)
    
    PROMETHEUS METRICS:
    - finguardnet_requests_total
    - finguardnet_model_roc_auc
    - finguardnet_model_avg_precision
    - finguardnet_model_drift_psi
    - finguardnet_request_latency_seconds
    """


# ============================================================================
# SECTION 7: TESTING THE API
# ============================================================================

class APITestingGuide:
    """How to test the API"""
    
    @staticmethod
    def test_health_check():
        """Verify server is running"""
        import requests
        response = requests.get("http://127.0.0.1:8010/health")
        assert response.status_code == 200
        print("✓ Server is healthy")
    
    @staticmethod
    def test_explain_transaction():
        """Test explanation endpoint"""
        import requests
        data = {
            "transaction_id": 42,
            "interventions": {
                "offshore_risk": 0.1,
                "legitimacy_score": 0.95
            }
        }
        response = requests.post(
            "http://127.0.0.1:8010/api/v1/explain",
            json=data
        )
        assert response.status_code == 200
        result = response.json()
        print(f"✓ Transaction score: {result['baseline_score']:.2%}")
        print(f"✓ Risk level: {result['risk_level']}")
        print(f"✓ Explanation: {result['narrative']}")
    
    @staticmethod
    def test_batch_scoring():
        """Test bulk scoring"""
        import requests
        data = {
            "transaction_ids": [1, 2, 3, 4, 5],
            "return_explanations": False
        }
        response = requests.post(
            "http://127.0.0.1:8010/api/v1/batch-score",
            json=data
        )
        assert response.status_code == 200
        result = response.json()
        print(f"✓ Processed {result['total']} transactions")
        print(f"✓ High risk: {result['high_risk_count']}")
    
    @staticmethod
    def test_feedback_loop():
        """Test feedback submission"""
        import requests
        data = {
            "transaction_id": 42,
            "true_label": 1,
            "investigator_id": "INVEST_john_doe",
            "notes": "Confirmed AML activity",
            "model_prediction": 0.87
        }
        response = requests.post(
            "http://127.0.0.1:8010/api/v1/feedback",
            json=data
        )
        assert response.status_code == 200
        result = response.json()
        print(f"✓ Feedback recorded")
        print(f"✓ Buffer size: {result['buffer_size']} samples")
    
    @staticmethod
    def test_drift_monitoring():
        """Test drift detection"""
        import requests
        response = requests.get(
            "http://127.0.0.1:8010/api/v1/monitoring/drift"
        )
        assert response.status_code == 200
        result = response.json()
        print(f"✓ Drift level: {result['drift_level']}")
        print(f"✓ PSI: {result['psi_value']:.3f}")
        print(f"✓ KS Statistic: {result['ks_statistic']:.3f}")


# ============================================================================
# SECTION 8: CURL EXAMPLES FOR QUICK TESTING
# ============================================================================

CURL_EXAMPLES = """
# Health Check
curl http://127.0.0.1:8010/health

# Explain Transaction
curl -X POST http://127.0.0.1:8010/api/v1/explain \\
  -H "Content-Type: application/json" \\
  -d '{
    "transaction_id": 42,
    "interventions": {"offshore_risk": 0.1}
  }'

# Batch Score
curl -X POST http://127.0.0.1:8010/api/v1/batch-score \\
  -H "Content-Type: application/json" \\
  -d '{
    "transaction_ids": [1, 2, 3, 4, 5]
  }'

# Submit Feedback
curl -X POST http://127.0.0.1:8010/api/v1/feedback \\
  -H "Content-Type: application/json" \\
  -d '{
    "transaction_id": 42,
    "true_label": 1,
    "investigator_id": "INVEST_john",
    "notes": "Confirmed AML"
  }'

# Get Model Versions
curl http://127.0.0.1:8010/api/v1/model/versions

# Get Drift Metrics
curl http://127.0.0.1:8010/api/v1/monitoring/drift

# Get Active Learning Suggestions
curl http://127.0.0.1:8010/api/v1/active-learning/suggestions?limit=10

# Get Entity Profile
curl http://127.0.0.1:8010/api/v1/entities/E12345/profile

# Dashboard
curl http://127.0.0.1:8010/

# Metrics (JSON)
curl http://127.0.0.1:8010/metrics?format=json

# Metrics (Prometheus)
curl http://127.0.0.1:8010/metrics?format=prometheus
"""


# ============================================================================
# SECTION 9: INTEGRATION EXAMPLES
# ============================================================================

INTEGRATION_EXAMPLES = """
// Node.js / TypeScript Example
const axios = require('axios');

async function scoreTransaction(transactionId) {
    const response = await axios.post(
        'http://127.0.0.1:8010/api/v1/explain',
        {
            transaction_id: transactionId,
            interventions: {
                offshore_risk: 0.1
            }
        }
    );
    
    return response.data;
}

async function collectFeedback(transactionId, label, investigatorId) {
    const response = await axios.post(
        'http://127.0.0.1:8010/api/v1/feedback',
        {
            transaction_id: transactionId,
            true_label: label,
            investigator_id: investigatorId,
            notes: 'Manual investigation completed'
        }
    );
    
    return response.data;
}


// Python Example
import requests

def score_transaction(transaction_id):
    response = requests.post(
        'http://127.0.0.1:8010/api/v1/explain',
        json={
            'transaction_id': transaction_id,
            'interventions': {'offshore_risk': 0.1}
        }
    )
    return response.json()

def get_drift_metrics():
    response = requests.get(
        'http://127.0.0.1:8010/api/v1/monitoring/drift'
    )
    return response.json()

def submit_feedback(transaction_id, label, investigator_id):
    response = requests.post(
        'http://127.0.0.1:8010/api/v1/feedback',
        json={
            'transaction_id': transaction_id,
            'true_label': label,
            'investigator_id': investigator_id
        }
    )
    return response.json()
"""


# ============================================================================
# SECTION 10: PRODUCTION DEPLOYMENT CHECKLIST
# ============================================================================

DEPLOYMENT_CHECKLIST = """
FinGuardNet Production Deployment Checklist
============================================

PRE-LAUNCH:
☐ Load testing (100+ concurrent requests)
☐ Integration testing with real database
☐ Security audit (SQL injection, XSS, auth)
☐ Backup strategy configured
☐ Monitoring/alerting setup (Prometheus + Grafana)
☐ Docker image built and tested
☐ Kubernetes manifests prepared
☐ Logging configured (structured, indexed)

DEPLOYMENT:
☐ Model checkpoint backed up
☐ Database migrations completed
☐ Environment variables configured
☐ SSL/TLS certificates installed
☐ Rate limiting enabled
☐ CORS configured for frontend
☐ API documentation deployed

POST-LAUNCH:
☐ Health metrics verified
☐ Load testing with real traffic profile
☐ Monitoring dashboard active
☐ Alert thresholds calibrated
☐ First drift check run
☐ Feedback loop validated
☐ Performance benchmarks recorded

COMPLIANCE:
☐ Model explainability audit
☐ Data retention policies
☐ PII handling verified
☐ Audit logging enabled
☐ Regulatory compliance checked
☐ Documentation updated
"""
