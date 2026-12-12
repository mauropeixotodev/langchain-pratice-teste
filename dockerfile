FROM postgres:17-alpine

ENV POSTGRES_DB=chatbot
ENV POSTGRES_USER=chatbot_user
ENV POSTGRES_PASSWORD=chatbot_password

EXPOSE 5432