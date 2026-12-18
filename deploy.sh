#!/usr/bin/env bash
set -e
NAMESPACE=lpdc71
RELEASE=lpdc71app

command -v helm >/dev/null || { echo "Helm is not installed"; exit 1; }

cp nginx/index.html nginx/nginx.conf helm/webapp/files/

helm upgrade --install "$RELEASE" ./helm/webapp --namespace "$NAMESPACE" --create-namespace --force-conflicts
helm status "$RELEASE" -n "$NAMESPACE"