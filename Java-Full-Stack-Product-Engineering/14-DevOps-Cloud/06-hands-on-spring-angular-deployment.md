# Hands-On Deployment: Spring Boot + Angular Behind One Origin

![Spring Boot and Angular Unified Deployment](../assets/devops/spring-angular-deploy-flow.svg)

## Production `nginx.conf` for Angular + `/api` Reverse Proxy
```nginx
server {
    listen 80;
    root /usr/share/nginx/html;
    index index.html;

    # Never cache index.html so users get new hashed JS bundles immediately!
    location = /index.html {
        add_header Cache-Control "no-cache, no-store, must-revalidate";
    }

    # Immutable cache for hashed Angular build assets
    location ~* \.(js|css|png|svg|woff2)$ {
        add_header Cache-Control "public, max-age=31536000, immutable";
    }

    # Proxy API calls to Spring Boot container on Docker/K8s network
    location /api/ {
        proxy_pass http://backend:8080/api/;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # SPA fallback so deep links like /employees/42 work on hard refresh!
    location / {
        try_files $uri $uri/ /index.html;
    }
}
```
*(Illustrative config — verify upstream hostnames, TLS termination, and security headers before public exposure.)*
