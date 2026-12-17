FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements/prod.txt requirements/prod.txt
RUN pip install --no-cache-dir -r requirements/prod.txt
COPY . .
RUN useradd --create-home appuser
USER appuser
# CONDUIT_SECRET (>=32 chars) and DATABASE_URL must be provided at runtime
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "autoapp:app"]
