# Use official Node image
FROM node:18-alpine

WORKDIR /app

# Copy dependency files
COPY package*.json ./

RUN npm install

# Copy the rest of the frontend code
COPY . .

EXPOSE 8080

CMD ["npm", "start"]
