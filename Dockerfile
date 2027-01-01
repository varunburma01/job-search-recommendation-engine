FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install -r requirements.txt
RUN useradd --create-home --uid 10001 appuser
COPY --chown=appuser:appuser . .
USER appuser
CMD ["sh", "-c", "exec python cli.py \"Python retrieval\" --skills Python,FAISS --level junior --mode remote --salary 80000"]
