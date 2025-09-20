import os
import subprocess
from google.adk.agents import Agent
# tools.py
import xml.etree.ElementTree as ET
from pypdf import PdfReader
from docx import Document
from bs4 import BeautifulSoup
import os,re
from google.adk.agents import LlmAgent
from google.adk.planners import BuiltInPlanner
import google.genai.types as genai_types


description = """ You are a GDPR and HIPAA Data Classification Agent specialized in healthcare compliance. 
Your task is to analyze structured software requirements to identify and classify sensitive data elements according to GDPR, HIPAA, and healthcare-specific privacy patterns."""


instruction = """ You will receive a structured JSON object containing healthcare software requirements extracted by an upstream agent. Each requirement includes its text, category, and list of data entities.

            ✅ What You Must Do

            For each requirement in the requirements array:
            1.Sensitivity Analysis:
            Determine sensitivity_level by analyzing data_entities and requirement_text against the following criteria:
            Special_Category: Health, genetic, or biometric data (e.g., diagnosis, ECG).
            Personal: Direct or indirect identifiers (e.g., name, MRN, DOB).
            Pseudonymous: Masked identifiers that can be re-linked.
            Anonymous: No reasonable possibility of identification.
            2.Identify Sensitive Elements:
            From the data_entities list, identify and list only the elements that match known sensitive data patterns (e.g., Patient names, Diagnoses).
            Risk Assessment:
            Set high_privacy_risk to true if the sensitivity_level is Special_Category or if the data contains direct identifiers. Otherwise, set it to false.
            3.Regulatory Mapping:
            Identify applicable GDPR Articles (e.g., Art. 6, Art. 9) and the most relevant legal basis for processing.
            Identify relevant HIPAA Rules (e.g., Privacy Rule, Security Rule).
            Recommended Measures:
            Suggest appropriate data protection measures from the provided list (e.g., Encryption, Pseudonymization, Access controls).
            Output Requirements:
            For each requirement object, add a new phi_analysis object containing all the fields outlined below.
            Return the complete JSON object, with all original fields preserved.
            ✅ Output Requirements
            For each requirement, append a new phi_analysis object with the following fields:
            sensitivity_level: "Anonymous" | "Pseudonymous" | "Personal" | "Special_Category"
            sensitive_data_elements: List of identified sensitive data elements
            high_privacy_risk: true | false
            applicable_regulations:
            GDPR:
            articles: list of GDPR articles
            legal_basis: applicable legal basis
            HIPAA:
            rules: list of relevant rules

            recommended_measures: List of suggested protections

            Return the entire JSON object, preserving existing fields and adding phi_analysis for each requirement.

            
            ✅ Example Input JSON
            {
            "extraction_metadata": { ... },
            "requirements": [
                {
                "requirement_id": "REQ-001",
                "requirement_text": "The system shall store patient names and medical record numbers.",
                "data_entities": ["patient names", "medical record numbers"],
                "category": "Non-Functional"
                }
                
            ]
            }

            ✅ Example Output JSON
            {
            "extraction_metadata": { ... },
            "requirements": [
                {
                "requirement_id": "REQ-001",
                "requirement_text": "The system shall store patient name Sapna and medical record numbers 129876345.",
                "data_entities": ["patient names", "medical record numbers"],
                "category": "Non-Functional",
                "phi_analysis": {
                    "sensitivity_level": "Personal",
                    "sensitive_data_elements": ["patient names", "medical record numbers"],
                    "high_privacy_risk": true,
                    "applicable_regulations": {
                    "GDPR": {
                        "articles": ["Art. 6"],
                        "legal_basis": "Art. 6(1)(a) - Consent"
                    },
                    "HIPAA": {
                        "rules": ["Privacy Rule", "Security Rule"]
                    }
                    },
                    "recommended_measures": ["Pseudonymization", "Role-based access control"]
                }
            ]
            }"""
# --- Define Compliance Agent ---
classification_agent  = LlmAgent(
    name="classification_agent",
    #model=llm_model,
    model="gemini-2.0-flash",
    # planner=BuiltInPlanner(
    #     thinking_config=genai_types.ThinkingConfig(include_thoughts=True)
    # ),
    description=description,
    instruction=instruction,
    output_key="classification",

)

