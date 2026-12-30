FROM rhysd/actionlint:1.7.12 AS actionlint
FROM zricethezav/gitleaks:v8.30.1 AS gitleaks

FROM mcr.microsoft.com/devcontainers/python:3.13-bookworm
RUN apt-get update \
    && apt-get install -y --no-install-recommends shellcheck \
    && rm -rf /var/lib/apt/lists/*
COPY --from=actionlint /usr/local/bin/actionlint /usr/local/bin/actionlint
COPY --from=gitleaks /usr/bin/gitleaks /usr/local/bin/gitleaks
COPY requirements-dev.txt /tmp/requirements-dev.txt
RUN pip install --no-cache-dir -r /tmp/requirements-dev.txt
