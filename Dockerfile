FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg fonts-dejavu-core ca-certificates && rm -rf /var/lib/apt/lists/* && pip install --no-cache-dir Pillow==11.3.0
WORKDIR /app
COPY art.py short.py ./
USER 1000:1000
ENTRYPOINT ["python","short.py","--out","/tmp/shorts"]
