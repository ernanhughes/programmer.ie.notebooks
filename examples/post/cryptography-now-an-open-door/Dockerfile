# syntax=docker/dockerfile:1
FROM python:3.13-slim-bookworm@sha256:f0fa218d5b06f9b9235024fa061cde2cb141f726de52134471053d2d9b5324a3 AS lean-release
ADD --checksum=sha256:7289597a44543246c9227b8cae501767e095ce17f6d448b95fc4a8dc97268f6d https://github.com/leanprover/lean4/releases/download/v4.35.0/lean-4.35.0-linux.tar.zst /tmp/lean.tar.zst
RUN python -m pip install --no-cache-dir zstandard==0.25.0 \
    && mkdir /opt/lean \
    && python -c "import sys, zstandard; zstandard.ZstdDecompressor().copy_stream(open('/tmp/lean.tar.zst', 'rb'), sys.stdout.buffer)" \
       | tar -xf - -C /opt/lean --strip-components=1 --wildcards '*/bin/lean' '*/lib/lean/*.olean*' '*/lib/lean/*.so'

FROM python:3.13-slim-bookworm@sha256:f0fa218d5b06f9b9235024fa061cde2cb141f726de52134471053d2d9b5324a3 AS runtime
COPY --from=lean-release /opt/lean /opt/lean
ENV PATH="/opt/lean/bin:${PATH}" PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /lab
COPY requirements.txt .
RUN python -m pip install --no-cache-dir --only-binary=:all: -r requirements.txt \
    && lean --version

FROM runtime
COPY fixtures.json investigation.json verify.py verified.lean rejected.lean bench.py mathematics.py lab.py ./
USER 65534:65534
ENTRYPOINT ["python", "lab.py"]
CMD ["verify"]
