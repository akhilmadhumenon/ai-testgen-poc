import json
import vertexai
from vertexai.generative_models import GenerativeModel

project_id = "genaiexchangebabysharks"
location = "us-central1"
model_name = "gemini-2.5-flash"

# Init Vertex AI (set your project + location)
vertexai.init(project=project_id, location=location)

model = GenerativeModel(model_name)

def generate_testcase(req):
    system_prompt = """You are a test-case generator for healthcare software.
    Output JSON strictly following this schema:
    {
      "test_case_id": str,
      "req_id": str,
      "title": str,
      "test_steps": [ {"step": int, "action": str, "expected": str} ],
      "expected_results": str,
      "data_profile": {"fields":[{"name": str,"type": str}], "rows": int,"note": str},
      "status": "pending_review"
    }"""

    user_prompt = f"Requirement: {req['req_id']} - {req['text']}"
    prompt = system_prompt + "\n\n" + user_prompt

    resp = model.generate_content(prompt, generation_config={"temperature": 0})

    raw_text = resp.candidates[0].content.parts[0].text.strip()

    # --- NEW: Clean output ---
    if raw_text.startswith("```"):
        raw_text = raw_text.strip("`")        # remove all backticks
        raw_text = raw_text.replace("json", "")  # remove "json" language tag
        raw_text = raw_text.strip()

    try:
        return json.loads(raw_text)
    except Exception as e:
        print("Parsing error:", e)
        print("Raw response:", raw_text)
        return None