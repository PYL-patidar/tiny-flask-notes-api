# Stage 1: Builder
FROM python:3.13-slim-trixie AS Builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt --target /app/library

# Stage 2: Deployer

FROM gcr.io/distroless/python3-debian13 AS Deployer

WORKDIR /app

COPY --from=Builder /app/library /app/library

COPY app/ /app/app/

ENV PYTHONPATH=/app/library

EXPOSE 8000

CMD ["-m", "app.app"]