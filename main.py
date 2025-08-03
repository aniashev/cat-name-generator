"""Purr-fect Name Generator - AI-powered cat name generator."""

from fastapi import FastAPI, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import os
import uuid
from openai_client import openai_client

app = FastAPI(
    title="Purr-fect Name Generator",
    description="AI-powered creative cat name generator using Azure OpenAI",
)

# Create directories for static files and templates
os.makedirs("templates", exist_ok=True)
os.makedirs("static", exist_ok=True)

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request) -> HTMLResponse:
    """Main page with cat characteristics form."""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/generate-name")
async def generate_name(
    request: Request,
    sex: str = Form(...),
    color: str = Form(...),
    age: str = Form(...),
    personality: str = Form(...),
    cat_photo: UploadFile = File(None),
) -> HTMLResponse:
    """Generate a creative cat name based on characteristics."""

    # Handle uploaded cat photo
    cat_photo_url = None
    if cat_photo and cat_photo.filename:
        # Create uploads directory if it doesn't exist
        os.makedirs("static/uploads", exist_ok=True)

        # Generate unique filename
        file_extension = (
            cat_photo.filename.split(".")[-1] if "." in cat_photo.filename else "jpg"
        )
        unique_filename = f"{uuid.uuid4()}.{file_extension}"
        file_path = f"static/uploads/{unique_filename}"

        # Save the uploaded file
        with open(file_path, "wb") as buffer:
            content = await cat_photo.read()
            buffer.write(content)

        cat_photo_url = f"/static/uploads/{unique_filename}"

    # Create specialized prompt for cat name generation
    prompt = f"""You are a creative cat name expert. Generate exactly 3 unique names for a cat with these characteristics:

Sex: {sex}
Color: {color}
Age: {age}
Personality trait: {personality}

IMPORTANT: Provide EXACTLY 3 names, each on a separate line. No other text, no numbers, no explanations.

Generate:
- First name: A beautiful, elegant name
- Second name: A creative, meaningful name  
- Third name: A funny, humorous name

Format EXACTLY like this example:
Luna
Shadowheart
Sir Whiskerpaws

Put each name on its own line. Do not put all names on one line."""

    if not all([sex.strip(), color.strip(), age.strip(), personality.strip()]):
        names_list = [
            "Please fill in all the cat characteristics to generate the perfect name!"
        ]
    else:
        response = openai_client.generate_response(prompt, max_tokens=200)
        # Split the response into individual names and clean them up
        names_list = [
            name.strip() for name in response.replace(",", " ").split() if name.strip()
        ]
        # If we got more or less than 3 names, try to split differently
        if len(names_list) != 3:
            # Try splitting by common separators
            for separator in ["\n", ".", "|", ";"]:
                if separator in response:
                    names_list = [
                        name.strip()
                        for name in response.split(separator)
                        if name.strip()
                    ]
                    break
        # If still not 3 names, just show the raw response
        if len(names_list) != 3:
            names_list = [response]

    return templates.TemplateResponse(
        "name_result.html",
        {
            "request": request,
            "sex": sex,
            "color": color,
            "age": age,
            "personality": personality,
            "names_list": names_list,
            "cat_photo_url": cat_photo_url,
        },
    )


# For Vercel deployment, we don't need the uvicorn runner
# The app will be served by Vercel's serverless functions

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
