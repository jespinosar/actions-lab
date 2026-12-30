# The digest pins the exact base image. The tag is only there for readers.
FROM python:3.13-slim@sha256:8ecf205d1da0963036b80808e1d91b2a92c6eb305ecf9e663b5b4934e33d0f1f

# Links the package to this repository on GitHub.
LABEL org.opencontainers.image.source="https://github.com/jespinosar/actions-lab"
LABEL org.opencontainers.image.description="Sample image from Lab 04"

WORKDIR /app
COPY app.py .

# Run as an unprivileged user instead of root.
USER 10001
CMD ["python", "app.py"]
