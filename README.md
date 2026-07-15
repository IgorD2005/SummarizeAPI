## SummarizeAPI 
SummarizeAPI A REST API that uses Claudes API to summarize text and classify sentiment, built with FastAPI and PostgreSQL.
## Overview
Text is sent to two endpoints, processed by Claude and the output. Along with the text. Is saved to a PostgreSQL database. This keeps a record of every request made making this project more than a simple wrapper around a large language model call.
## Tech Stack
* FastAPI. A web framework for building REST APIs
* Claude API (Anthropic). Used for summarization and classification
* PostgreSQL. A database that stores request history
* SQLAlchemy. Helps interact with the database
* Pydantic. Checks requests and responses
* Docker & Docker Compose. Used for containerization and service management
## Features
* The /summarize endpoint can take text and turn it into a 2-3 sentence summary.
* The /classify endpoint can classify sentiment as positive, negative or neutral.
* Every request. What was done, the text that was input Claudes response and a timestamp. Is stored in PostgreSQL. Can be retrieved through /history.
## Endpoints
* **Method** **Endpoint** **Description**
* POST /summarize Summarize text via Claude
* POST /classify Classify sentiment of text via Claude
* GET /history Retrieve all past requests
## Running the Project
You need Docker, Docker Compose and an Anthropic API key.

* Create a.env file in the project root:

ANTHROPIC_API_KEY=your_key_here

* Start the application:

docker compose up --build

The API is then available, at http://localhost:8000. You can find documentation at http://localhost:8000/docs.
## Project Structure
 
```
SummarizeAPI/
├── main.py            # API endpoints
├── models.py           # SQLAlchemy database models
├── schemas.py           # Pydantic schemas
├── database.py          # Database connection and session
├── claude_client.py        # Claude API integration
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .gitignore
```
 
## Security Note
The API key is read from an environment variable and not included in version control via.gitignore. Its never directly coded into the source.