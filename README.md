# Lab 2 — NGINX Reverse Proxy, Load Balancing & TLS

## Overview

This project demonstrates how NGINX can be used as a complete web infrastructure solution.

The environment consists of:

* A static careers website served by NGINX
* A Flask API that provides job listings
* NGINX reverse proxy for `/api/` requests
* Load balancing across two Flask backend instances
* HTTPS using a self-signed TLS certificate
* Automatic HTTP to HTTPS redirection

## Architecture

Client Browser
↓
NGINX (Port 80 / 443)
↓
Reverse Proxy
↓
Load Balancer (Round Robin)
↓ ↓
Flask API :5000 Flask API :5001

## Components

### Static Website

The careers landing page is stored in:

```text
/var/www/careers/index.html
```

NGINX serves the page directly.

### Flask API

The API provides available job positions through:

```text
/api/jobs
```

Example response:

```json
[
  {"title":"SRE Intern"},
  {"title":"DevOps Junior"},
  {"title":"Cloud Support Engineer"},
  {"title":"Linux System Administrator"},
  {"title":"Network Operations Intern"}
]
```

### Reverse Proxy

Requests arriving at:

```text
/api/jobs
```

are forwarded to Flask by NGINX.

### Load Balancing

NGINX uses an upstream block:

```nginx
upstream flask_backends {
    server 127.0.0.1:5000;
    server 127.0.0.1:5001;
}
```

Requests are distributed using round-robin scheduling.

### TLS / HTTPS

A self-signed certificate was generated using OpenSSL.

HTTP requests are redirected automatically to HTTPS using:

```nginx
return 301 https://$host$request_uri;
```

---

## Files

* app.py
* index.html
* nginx/careers.conf
* certs/careers.crt
* README.md

---

## Testing Performed

### Static Site

```bash
curl http://careers.local
```

Result: HTML page returned successfully.

### API

```bash
curl http://careers.local/api/jobs
```

Result: JSON response returned successfully.

### Load Balancing

```bash
for i in $(seq 1 10); do
curl -s http://careers.local/api/jobs
done
```

Result: Requests distributed across both Flask instances.

### HTTPS

```bash
curl -I http://careers.local
```

Result:

```text
HTTP/1.1 301 Moved Permanently
```

```bash
curl -k https://careers.local/api/jobs
```

Result: JSON response returned successfully.

---

## Post-Lab Reflection

### Q1

The trailing slash in:

```nginx
proxy_pass http://127.0.0.1:5000/;
```

changes how NGINX forwards the URL path.

With the trailing slash, NGINX removes the matched location prefix and forwards the remaining path correctly.

Without the trailing slash, NGINX forwards the complete original path, which can cause routing problems depending on the backend application.

### Q2

The `least_conn` algorithm sends requests to the server with the fewest active connections.

It is better than round-robin when requests have different processing times.

Example:

A video streaming platform where some users download large files while others make quick requests.

Using `least_conn` prevents one server from becoming overloaded.

### Q3

Self-signed certificates are not suitable for production because browsers cannot verify their authenticity.

Production systems should use certificates issued by trusted Certificate Authorities such as Let's Encrypt.

Browsers trust those certificates because the CA is already included in the browser trust store.

---

## Screenshots

### Checkpoint 1

* JSON output from `curl http://careers.local/api/jobs`
* Flask instance logs on port 5000
* Flask instance logs on port 5001

### Careers Landing Page

* Browser showing the careers website

### Bonus HTTPS

* Browser showing HTTPS page
* Certificate warning / padlock
* HTTP to HTTPS redirect output

---

## Conclusion

This lab demonstrated serving static content, reverse proxying API requests, load balancing traffic across multiple backend services, and securing communications using HTTPS with NGINX.
