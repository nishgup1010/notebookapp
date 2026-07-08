FROM node:20-alpine

RUN addgroup -g 1001 appgroup || true && adduser -S -u 1001 -G appgroup appuser || true
WORKDIR /app
COPY package.json /app/
RUN npm install
COPY . /app
USER 1001
EXPOSE 3000
CMD ["npm", "run", "start"]
