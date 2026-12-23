
# Design

## 1. Flow

1. The browser sends the question to our Flask server.
2. The server checks that the question is not empty and not too long.
3. The server searches the FAQ data using word matching.
4. If no FAQ section is found, reply:
   "I do not know. Please contact the office."
5. If a section is found, ask the AI to answer using only that section.
6. If AI is unavailable, show the original FAQ section text.

## 2. Files

| File | One job |
|------|---------|
| app.py | Flask web routes: page, API and health |
| faq_reader.py | Reads and searches FAQ information |
| ai.py | Calls the AI model |
| service.py | Decides what answer to return |
| limiter.py | Limits AI calls per minute |
| data/faq.md | Stores approved FAQ information |
| templates/index.html | Chatbot web page |
| static/style.css | Page colours and layout |
| tests/ | Automatic tests |

## 3. Routes

| Route | Method | Gives |
|-------|--------|-------|
| / | GET, POST | Chatbot web page |
| /api/ask | POST | JSON: ok, answer, source, mode |
| /health | GET | JSON: status |

## 4. Decisions

- Flask: Small and easy to understand.
- Word matching: Enough for a small FAQ.
- AI: Uses only the retrieved FAQ section.
- API key: Stored in an environment variable.
- No database: The application does not store student data.
- Fallback: If AI fails, show the original FAQ text.

## 5. Build Route

Python + Flask (existing project).

## 6. Approval

Approved by: __________________

Date: __________________
