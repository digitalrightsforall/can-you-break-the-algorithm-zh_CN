
FROM --platform=linux/amd64 node:8

WORKDIR /app

COPY package.json yarn.lock ./

RUN yarn install --frozen-lockfile

COPY . .

RUN npm run build

RUN npm install -g http-server@0.12.3

EXPOSE 3000

CMD ["http-server", "dist", "-p", "3000", "-c-1"]
