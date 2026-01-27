#!/bin/bash
set -e

docker stop samplerunning 2>/dev/null || true
docker rm samplerunning 2>/dev/null || true

docker build -t sampleapp .
docker run -d -p 8080:8080 --name samplerunning sampleapp

docker ps
