# Model Endpoint for the Document Classification Model

This repo contains a fastapi app, which can be dockerized and deployed.
It develops the following endpoints.

## Endpoints

**Classification**
This endpoint is used for the classification of documents into relevant or irrelevant articles.

- _/classify_ the endpoint expects a json array, where each element contains an id and text.
