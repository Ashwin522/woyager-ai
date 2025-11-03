import os
from typing import Optional
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from openai import OpenAI
from dotenv import load_dotenv
from models import FollowupRequest, FollowupResponse, FollowupData, ErrorResponse

load_dotenv()

app = FastAPI(
    title="Interview Follow-up Question Generator",
    description="API for generating intelligent interview follow-up questions using AI",
    version="1.0.0"
)

openai_client = None

try:
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        openai_client = OpenAI(api_key=api_key)
except Exception as e:
    print(f"Warning: OpenAI client initialization failed: {e}")


def create_system_prompt() -> str:
    return """You are an expert interviewer and career coach. Your role is to generate thoughtful, relevant follow-up questions based on a candidate's response to an interview question.

Your follow-up questions should:
1. Probe deeper into the candidate's answer to understand their thought process
2. Clarify any vague or incomplete aspects of their response
3. Explore the impact and outcomes of their actions
4. Assess critical thinking and problem-solving skills
5. Be professional, respectful, and free from bias
6. Be concise and directly actionable for the interviewer

Safety guidelines:
- Never ask discriminatory questions about age, gender, race, religion, or other protected characteristics
- Avoid questions that could be considered inappropriate or invasive
- Focus on job-related competencies and experiences
- Keep questions professional and relevant to the role

Output only the follow-up question itself, without any preamble or explanation."""


def create_user_prompt(question: str, answer: str, role: Optional[str] = None, interview_type: Optional[str] = None) -> str:
    prompt = f"""Original Interview Question: {question}

Candidate's Answer: {answer}"""
    
    if role:
        prompt += f"\n\nRole Being Interviewed For: {role}"
    
    if interview_type:
        prompt += f"\nInterview Type: {interview_type}"
    
    prompt += "\n\nGenerate one high-quality follow-up question that the interviewer can ask immediately to probe deeper into this response."
    
    return prompt


@app.get("/")
async def root():
    return {
        "message": "Interview Follow-up Question Generator API",
        "version": "1.0.0",
        "endpoint": "/interview/generate-followups"
    }


@app.get("/health")
async def health_check():
    openai_status = "configured" if openai_client else "not_configured"
    return {
        "status": "healthy",
        "openai": openai_status
    }


@app.post(
    "/interview/generate-followups",
    response_model=FollowupResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "Follow-up question generated successfully"},
        400: {"model": ErrorResponse, "description": "Invalid request"},
        500: {"model": ErrorResponse, "description": "Internal server error"},
        503: {"model": ErrorResponse, "description": "OpenAI API not configured"}
    }
)
async def generate_followup(request: FollowupRequest):
    if not openai_client:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="OpenAI API is not configured. Please set OPENAI_API_KEY environment variable."
        )
    
    if not request.question.strip() or not request.answer.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Question and answer cannot be empty or whitespace only."
        )
    
    if len(request.question) > 2000 or len(request.answer) > 5000:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Question or answer exceeds maximum length."
        )
    
    try:
        system_prompt = create_system_prompt()
        user_prompt = create_user_prompt(
            question=request.question,
            answer=request.answer,
            role=request.role,
            interview_type=request.interview_type
        )
        
        response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=150,
            top_p=1.0,
            frequency_penalty=0.3,
            presence_penalty=0.3
        )
        
        content = response.choices[0].message.content
        if not content:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Generated follow-up question is empty."
            )
        
        followup_question = content.strip()
        
        if not followup_question:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Generated follow-up question is empty."
            )
        
        return FollowupResponse(
            result="success",
            message="Follow-up question generated.",
            data=FollowupData(followup_question=followup_question)
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error generating follow-up question: {str(e)}"
        )


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "result": "error",
            "message": exc.detail if isinstance(exc.detail, str) else "An error occurred",
            "detail": None
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)
