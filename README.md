# Interview Follow-up Question Generator API

A FastAPI backend endpoint that generates intelligent interview follow-up questions using OpenAI's GPT models. This API helps interviewers ask better follow-up questions based on candidates' responses in real-time.

## Features

- **Smart Follow-up Questions**: Generates contextual, relevant follow-up questions based on interview responses
- **Role-Aware**: Takes into account the target role and interview type for better context
- **Safety Rails**: Built-in prompts ensure professional, unbiased, and appropriate questions
- **Validation**: Comprehensive input validation and error handling
- **RESTful API**: Clean, well-documented REST API following best practices

## API Specification

### Endpoint

**POST** `/interview/generate-followups`

### Request

```json
{
  "question": "Tell me about a time you handled conflicting priorities.",
  "answer": "In my last role, we had two urgent client requests. I triaged by impact, aligned stakeholders, and delivered...",
  "role": "Senior Backend Engineer",
  "interview_type": "Behavioral interview"
}
```

**Required Fields:**
- `question` (string): The interviewer's original question
- `answer` (string): The candidate's response

**Optional Fields:**
- `role` (string): Target role/title for context
- `interview_type` (string): Interview type for context

### Response

**Success (200 OK):**
```json
{
  "result": "success",
  "message": "Follow-up question generated.",
  "data": {
    "followup_question": "Looking back, what would you change about your triage approach?"
  }
}
```

**Error (4xx/5xx):**
```json
{
  "result": "error",
  "message": "Error description",
  "detail": null
}
```

## Setup

### Prerequisites

- Python 3.11+
- OpenAI API Key

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd <repo-name>
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or using uv (recommended on Replit):
```bash
uv sync
```

3. Configure environment variables:
```bash
cp .env.example .env
```

4. Add your OpenAI API key to `.env`:
```
OPENAI_API_KEY=your_actual_api_key_here
```

### Running the Server

Start the FastAPI server:

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --host 0.0.0.0 --port 5000 --reload
```

The API will be available at `http://localhost:5000`

## API Documentation

Once the server is running, visit:

- **Swagger UI**: `http://localhost:5000/docs`
- **ReDoc**: `http://localhost:5000/redoc`

## Usage Examples

### Using cURL

```bash
curl -X POST "http://localhost:5000/interview/generate-followups" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Tell me about a time you handled conflicting priorities.",
    "answer": "In my last role, we had two urgent client requests. I triaged by impact, aligned stakeholders, and delivered both on time.",
    "role": "Senior Backend Engineer",
    "interview_type": "Behavioral interview"
  }'
```

### Using Python

```python
import requests

url = "http://localhost:5000/interview/generate-followups"
payload = {
    "question": "Tell me about a time you handled conflicting priorities.",
    "answer": "In my last role, we had two urgent client requests. I triaged by impact, aligned stakeholders, and delivered both on time.",
    "role": "Senior Backend Engineer",
    "interview_type": "Behavioral interview"
}

response = requests.post(url, json=payload)
print(response.json())
```

### Using JavaScript/Node.js

```javascript
const response = await fetch('http://localhost:5000/interview/generate-followups', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    question: "Tell me about a time you handled conflicting priorities.",
    answer: "In my last role, we had two urgent client requests. I triaged by impact, aligned stakeholders, and delivered both on time.",
    role: "Senior Backend Engineer",
    interview_type: "Behavioral interview"
  })
});

const data = await response.json();
console.log(data);
```

## Project Structure

```
.
├── main.py              # FastAPI application and endpoint logic
├── models.py            # Pydantic models for request/response validation
├── .env                 # Environment variables (not in git)
├── .env.example         # Example environment configuration
├── .gitignore           # Git ignore rules
├── README.md            # This file
├── pyproject.toml       # Python project configuration
└── uv.lock              # Dependency lock file
```

## Error Handling

The API includes comprehensive error handling:

- **400 Bad Request**: Invalid input (empty fields, excessive length)
- **500 Internal Server Error**: Issues generating the follow-up question
- **503 Service Unavailable**: OpenAI API not configured

## Safety Features

The AI prompt includes safety rails to ensure:

- No discriminatory questions based on protected characteristics
- Professional and respectful tone
- Job-relevant and appropriate questions
- Focus on competencies and experiences

## Development

### Health Check

Check API and OpenAI configuration status:

```bash
curl http://localhost:5000/health
```

### Testing

To test the endpoint manually, use the interactive API documentation at `/docs` after starting the server.

## License

MIT License - See LICENSE file for details

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues or questions, please open an issue on GitHub.
