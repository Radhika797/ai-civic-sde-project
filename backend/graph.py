# backend/graph.py

DEPARTMENT_KEYWORDS = {
    "Water Department": ["water", "dirty", "pipeline", "tap", "supply"],
    "Sanitation Department": ["garbage", "waste", "drain", "toilet"],
    "Electricity Department": ["electricity", "power", "light"],
    "Road Department": ["road", "pothole", "traffic"],
}

def process_issue(issue_text: str):
    text = issue_text.lower()

    for dept, keywords in DEPARTMENT_KEYWORDS.items():
        for word in keywords:
            if word in text:
                return {
                    "department": dept,
                    "message": "Issue classified successfully under SDG-11",
                    "next_question": "Please share the location and since when this issue exists."
                }

    return {
        "department": "General Civic Department",
        "message": "Issue classified successfully under SDG-11",
        "next_question": "Please provide more details and location."
    }
