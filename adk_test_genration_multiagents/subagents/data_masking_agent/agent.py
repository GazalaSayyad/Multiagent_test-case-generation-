"""
Data Masking Agent

.
"""

from google.adk.agents import LlmAgent
from google.adk.planners import BuiltInPlanner

import google.genai.types as genai_types

# --- Constants ---
GEMINI_MODEL = "gemini-2.0-flash"

# Create the recommender agent
data_masking_agent = LlmAgent(
    name="DataMaskingAgent",
    model=GEMINI_MODEL,
    # planner=BuiltInPlanner(
    #     thinking_config=genai_types.ThinkingConfig(include_thoughts=True)
    # ),
    instruction="""nput: You will receive a JSON object with a requirements array. Each object in this array may contain a phi_analysis block indicating a high_privacy_risk.
                    Trigger: Process a requirement only if its phi_analysis.high_privacy_risk field is set to true.
                    Anonymization Action: For each high-risk requirement, use a pre-configured tool (anonymization_tool) to replace the specific sensitive data mentioned in phi_analysis.sensitive_data_elements with a generic, non-identifying placeholder.
                    Placeholder Format: The placeholder should be a capitalized string of the data type enclosed in brackets, e.g., <PERSON_NAME>, <MEDICAL_RECORD_NUMBER>.
                    Output: Return the complete JSON object with the requirement_text field updated to include the anonymized data. Do not alter any other fields.
                    Tool: anonymization_tool(text, sensitive_elements_list)
                    Example Input:
                    JSON
                    {
                    "requirements": [
                        {
                        "requirement_id": "REQ-001",
                        "requirement_text": "The system shall store patient name Sapna and medical record numbers 129876345.",
                        "phi_analysis": {
                            "high_privacy_risk": true,
                            "sensitive_data_elements": ["patient names", "medical record numbers"]
                        }
                        }
                    ]
                    }
                    Example Output:
                    JSON
                    {
                    "requirements": [
                        {
                        "requirement_id": "REQ-001",
                        "requirement_text": "The system shall store patient name <PERSON_NAME> and medical record numbers <MEDICAL_RECORD_NUMBER>.",
                        "phi_analysis": {
                            "high_privacy_risk": true,
                            "sensitive_data_elements": ["patient names", "medical record numbers"]
                        }
                        }
                    ]
                    }
    """,
    description="Given structured JSON data of healthcare software requirements, identify and anonymize sensitive information to ensure privacy compliance.",
    output_key="data_masking",
)