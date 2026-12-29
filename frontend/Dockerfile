FROM node:24-slim AS build
WORKDIR /src/frontend
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY contracts /src/contracts
COPY frontend .
RUN npm run build

FROM nginx:1.29-alpine
COPY --from=build /src/frontend/dist /usr/share/nginx/html
