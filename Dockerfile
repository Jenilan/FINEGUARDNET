# Multi-stage Docker build for FinGuardNet
# Optimized for production deployment

FROM python:3.10-slim as builder

WORKDIR /build

# Install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY pyproject.toml setup.py* ./
RUN pip install --user --no-cache-dir --upgrade pip setuptools wheel

# Install dependencies
RUN pip install --user --no-cache-dir -e .

# ============================================================================
# Runtime stage
FROM python:3.10-slim

WORKDIR /app

# Install runtime dependencies only
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy Python dependencies from builder
COPY --from=builder /root/.local /root/.local

# Add to PATH
ENV PATH=/root/.local/bin:$PATH \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    FINGUARDNET_CONFIG_FILE=/app/configs/production.yaml

# Copy application code
COPY src/ src/
COPY configs/ configs/
COPY frontend/ frontend/
COPY models/ models/

# Create necessary directories
RUN mkdir -p logs data/feedback models/checkpoints

# Healthcheck
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8010/health || exit 1

# Expose port
EXPOSE 8010

# Run application
CMD ["python", "-m", "uvicorn", "src.finguardnet.api.app:app", \
     "--host", "0.0.0.0", "--port", "8010", "--workers", "4"]
