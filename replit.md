# Interview Follow-up Question Generator

## Project Overview
A professional FastAPI backend service that generates intelligent interview follow-up questions using OpenAI's GPT models. This API helps interviewers ask better, more contextual follow-up questions based on candidates' responses in real-time.

## Current State
**Status**: Fully functional MVP
**Last Updated**: November 3, 2025

The API is production-ready with:
- Complete request/response validation using Pydantic
- Comprehensive error handling
- Safety rails in prompts to ensure professional, unbiased questions
- OpenAI integration with GPT-4o-mini
- Interactive API documentation (Swagger UI)

## Recent Changes
- **Nov 3, 2025**: Initial project setup
  - Created FastAPI endpoint at `/interview/generate-followups`
  - Implemented Pydantic models for validation
  - Added OpenAI integration with safety prompts
  - Configured workflow to run server on port 5000
  - Created comprehensive README and documentation

## Project Architecture

### Technology Stack
- **Framework**: FastAPI (Python 3.11)
- **AI Model**: OpenAI GPT-4o-mini
- **Validation**: Pydantic v2
- **Server**: Uvicorn ASGI server
- **Environment**: python-dotenv for config management

### File Structure
```
.
├── main.py              # FastAPI application and endpoint logic
├── models.py            # Pydantic models for request/response
├── .env.example         # Example environment configuration
├── .gitignore           # Git ignore rules
├── README.md            # Complete API documentation
├── replit.md            # This file - project memory
├── pyproject.toml       # Python project configuration
└── uv.lock              # Dependency lock file
```

### API Endpoint
**POST** `/interview/generate-followups`

Accepts:
- `question` (required): The interviewer's original question
- `answer` (required): The candidate's response
- `role` (optional): Target role/title for context
- `interview_type` (optional): Interview type for context

Returns a contextual follow-up question with proper error handling.

### Key Design Decisions
1. **Prompt Engineering**: Structured system prompts with safety rails ensure professional, unbiased questions
2. **Validation**: Comprehensive input validation prevents empty inputs and excessive lengths
3. **Error Handling**: Proper HTTP status codes and error responses for all failure scenarios
4. **Type Safety**: Full type hints and Pydantic models for runtime validation
5. **Model Choice**: Using GPT-4o-mini for cost-effective, high-quality responses

## Environment Setup
Required environment variables:
- `OPENAI_API_KEY`: OpenAI API key for GPT access

See `.env.example` for reference configuration.

## Running the Project
The FastAPI server runs automatically via the configured workflow on port 5000.

Access points:
- API Root: `http://localhost:5000/`
- Health Check: `http://localhost:5000/health`
- API Docs (Swagger): `http://localhost:5000/docs`
- ReDoc: `http://localhost:5000/redoc`

## User Preferences
None specified yet.

## Dependencies
Core packages (managed via uv):
- fastapi: Web framework
- uvicorn: ASGI server
- openai: OpenAI API client
- pydantic: Data validation
- python-dotenv: Environment management

## Future Enhancements
Potential improvements:
- Rate limiting to prevent API abuse
- Conversation history tracking for multi-turn interviews
- Support for generating multiple follow-up questions at once
- Comprehensive test suite
- Logging and monitoring
- Caching for similar questions
