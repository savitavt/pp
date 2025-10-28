### Local

## create certificates in certs dir

mkdir -p certs

openssl req -x509 -newkey rsa:2048 -nodes \
  -keyout certs/privkey.pem \
  -out certs/cert.pem \
  -days 365 \
  -subj "/CN=localhost"

## run docker to proxy rest service

docker rm -f nginx 2>/dev/null

docker run -d --name nginx \
  -p 80:80 -p 443:443 \
  -v $(pwd)/nginx.conf:/etc/nginx/nginx.conf:ro \
  -v $(pwd)/certs:/etc/nginx/certs:ro \
  nginx:latest


## check https link works

https://localhost/

shows:

{"message":"Welcome to the REST API"}
