# CDN-aware proxy setup (single header definitions, no duplicates)
proxy_set_header Host $effective_host;
# Normalize split HTTP/2 Cookie headers from upstream CDN into a single RFC 6265 Cookie header
proxy_set_header Cookie $http_cookie;
proxy_set_header X-Real-IP $effective_client_ip;
proxy_set_header X-Real-Port $remote_port;
proxy_hide_header True-Client-IP;
proxy_hide_header CF-Connecting-IP;

proxy_set_header X-Forwarded-Proto $proxy_x_forwarded_proto;

proxy_set_header X-Forwarded-For $effective_client_ip;
proxy_set_header X-Forwarded-By $remote_addr;
proxy_hide_header X-Forwarded-By;

proxy_http_version 1.1;
proxy_hide_header Forwarded;
proxy_hide_header X-Forwarded-Host;
proxy_hide_header X-Forwarded-Server;
proxy_hide_header X-Host;
proxy_hide_header X-HTTP-Host-Override;

proxy_hide_header X-Original-URL;
proxy_hide_header X-Rewrite-URL;
proxy_hide_header X-URL;

proxy_hide_header X-HTTP-Method;
proxy_hide_header X-HTTP-Method-Override;
proxy_hide_header X-Method;
proxy_hide_header X-Method-Override;

proxy_hide_header X-Remote-User;
proxy_hide_header X-Script-Name;
