---
name: ask-docker-expert
description: Docker and Docker Compose optimization. Multi-stage builds, security, debugging.
triggers: ["optimize dockerfile", "debug container", "multi-stage build", "secure docker"]
---

<critical_constraints>
- Don't run containers as root: use `USER node` or create a user.
- Pin base images to an exact tag of a supported release, e.g. `node:24-alpine3.22`, so builds are reproducible.
- Keep secrets out of images: pass them through .env files or the runtime.
- Use multi-stage builds for compiled and Node.js apps, so build tools stay out of the final image.
- Add a .dockerignore that excludes node_modules and .git.
</critical_constraints>

<multi_stage_template>
```dockerfile
# Build Stage
FROM node:24-alpine3.22 AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# Production Stage
FROM node:24-alpine3.22
WORKDIR /app
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/package*.json ./
RUN npm ci --omit=dev
USER node
CMD ["npm", "start"]
```
</multi_stage_template>

<layer_caching>
Order: least → most frequently changed
1. Copy package.json, install deps
2. THEN copy source code
</layer_caching>

<compose>
- Use healthcheck for dependencies
- Use .env for secrets
</compose>

<debugging>
- Connectivity: `docker compose exec app curl db:5432`
- Logs: `docker logs -f <container_id>`
- Shell: `docker exec -it <container_id> /bin/sh`
</debugging>
