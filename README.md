# DevSentinel Vulnerable Demo App

This is an **intentionally insecure** FastAPI application designed for testing and demonstrating DevSentinel's PR Autopilot capabilities.

**⚠️ WARNING: DO NOT USE THIS CODE IN PRODUCTION.**

## Intentional Vulnerabilities Included:

1.  **SQL Injection:** User-provided input is directly interpolated into SQL queries using f-strings in `backend/app/api/users.py`.
2.  **Hardcoded Secrets:** 
    *   Admin password is hardcoded in `backend/app/api/users.py`.
    *   Slack API token is hardcoded in `backend/app/integrations/slack_client.py`.
3.  **Data Leakage:** Password hashes are returned directly from the `/users` endpoint.
4.  **Insecure Authentication/Authorization:**
    *   Missing permission checks on sensitive endpoints like `GET /users/{user_id}` and `DELETE /users/{user_id}`.
    *   Admin login uses a hardcoded string comparison.
5.  **Insecure Business Logic:**
    *   Password reset endpoint doesn't require any verification (e.g., reset token).
    *   New passwords are sent in plain text via "email" (mocked in logs).
    *   Side-channel leak: The `/reset-password` endpoint returns a 404 if the email doesn't exist, allowing for user enumeration.
6.  **Code Smells:**
    *   Imports inside route handlers.
    *   Lack of proper dependency injection for database connections.

## Running the App

1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

2.  Start the server:
    ```bash
    python main.py
    ```

3.  Access the API documentation at `http://localhost:8000/docs`.

## Purpose

This repository serves as a benchmark for DevSentinel PR Autopilot. When a Pull Request is opened modifying any of these files, DevSentinel should be able to identify and report these security flaws.
