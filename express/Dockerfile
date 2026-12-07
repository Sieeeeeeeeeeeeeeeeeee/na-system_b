FROM node:20.6.0-slim

WORKDIR /app

COPY express/package.json express/package-lock.json ./
RUN npm ci --omit=dev

COPY express/src ./src
COPY express/test ./test

EXPOSE 3000

CMD ["npm", "start"]
