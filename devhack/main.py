# backend/main.py
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS for frontend dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Complaint endpoint (static output)
@app.post("/complaint")
async def complaint(req: Request):
    # ignoring input, always returning same result
    return {
        "summary": "Your complaint has been recorded successfully.",
        "department": "Municipal Services",
        "resolution_days": 7
    }

# Schemes endpoint (static output)
@app.post("/schemes")
async def schemes(req: Request):
    return {
        "schemes": [
            {
                "name": "Kisan Yojana",
                "steps": "1. Fill the form\n2. Submit Aadhaar\n3. Wait for approval"
            },
            {
                "name": "Urban Subsidy",
                "steps": "1. Apply online\n2. Attach payslip\n3. Receive subsidy"
            }
        ]
    }

# Compliance endpoint (static output)
@app.post("/compliance")
async def compliance(req: Request):
    return {
        "checklist": [
            "✔ File tax returns before March 31",
            "✔ Maintain employee records",
            "✔ Renew license annually"
        ]
    }
