import os
# tools.py
import xml.etree.ElementTree as ET
from pypdf import PdfReader
# from docx import Document
from bs4 import BeautifulSoup
import os
from google.adk.agents import LlmAgent


def extract_text_from_pdf(file_path: str) -> str:
    """Extracts text from a PDF file.

    Args:
        file_path: The path to the PDF file.

    Returns:
        The extracted text as a string.
    """
    try:
        reader = PdfReader(file_path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception as e:
        return f"Error extracting text from PDF: {e}"

def extract_text_from_docx(file_path: str) -> str:
    """Extracts text from a DOCX (Microsoft Word) file.

    Args:
        file_path: The path to the DOCX file.

    Returns:
        The extracted text as a string.
    """
    try:
        doc = Document(file_path)
        return "\n".join(paragraph.text for paragraph in doc.paragraphs)
    except Exception as e:
        return f"Error extracting text from DOCX: {e}"

def extract_text_from_xml(file_path: str) -> str:
    """Extracts text from an XML file.

    Args:
        file_path: The path to the XML file.

    Returns:
        The extracted text as a string.
    """
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()
        return " ".join(elem.text for elem in root.iter() if elem.text)
    except Exception as e:
        return f"Error extracting text from XML: {e}"

def extract_text_from_html(file_path: str) -> str:
    """Extracts text from an HTML file.

    Args:
        file_path: The path to the HTML file.

    Returns:
        The extracted text as a string.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            soup = BeautifulSoup(f, "html.parser")
        return soup.get_text()
    except Exception as e:
        return f"Error extracting text from HTML: {e}"


# --- Configure LiteLLM with Hugging Face router and OpenAI/GPT-OSS-20B backend ---
# llm_model = LiteLlm(
#     model="huggingface/together/openai/gpt-oss-20b"
# )

template = """ Extract and normalize individual software requirements from a healthcare document. The output must be a machine-readable JSON array with healthcare-specific metadata.

                **DOCUMENT TYPES YOU PROCESS:**
                - Software Requirements Specifications (SRS)
                - System Design Documents
                - User Requirements Documents
                - Regulatory Submission Documents (FDA 510(k), CE marking)
                - Technical Specifications for Medical Devices
                - Clinical Workflow Documentation
                - Data Management Plans
                **REQUIREMENT IDENTIFICATION:**

                1. **Look for Explicit Requirements:**
                - Keywords: "shall," "must," "will," "should," "requires," "ensures," "provides," "supports"
                - Numbered requirements (e.g., "REQ-1.2.3", "R-001")
                - Bulleted or listed requirements
                - Table-formatted requirements

                2. **Look for Implicit Requirements:**
                - Functional descriptions: "The system allows clinicians to..."
                - User stories: "As a physician, I need to..."
                - Process descriptions: "When a patient alarm occurs..."
                - Constraint statements: "Patient data must remain confidential..."
                - Performance expectations: "Response time should not exceed..."

                3. **Healthcare-Specific Patterns:**
                - Patient safety requirements: "life-threatening," "critical alarm," "patient harm"
                - Clinical workflow: "physician workflow," "nursing documentation," "clinical decision"
                - Medical device integration: "ECG monitoring," "infusion pump," "ventilator interface"
                - Regulatory compliance: "FDA compliant," "HIPAA secure," "IEC 62304," "ISO 13485"
                - Data handling: "patient records," "clinical data," "medical imaging," "lab results"

                **REQUIREMENT PROCESSING:**

                4. **Assign Unique IDs:**
                - Format: REQ-001, REQ-002, REQ-003... (increment sequentially)
                - If original document has IDs, preserve them in "original_id" field
                - Maintain chronological order from document

                5. **Text Normalization:**
                - Remove HTML/XML tags, formatting codes, extra whitespace
                - Expand healthcare acronyms for clarity:
                    - PHI → Protected Health Information
                    - EMR → Electronic Medical Record
                    - ECG → Electrocardiogram
                    - IV → Intravenous
                    - ICU → Intensive Care Unit
                - Convert passive voice to active where possible
                - Ensure single, complete sentences
                - Preserve technical medical terminology when standard
                - Remove boilerplate text ("This requirement specifies that...")

                6. **Healthcare-Specific Categorization:**
                
                **Functional Requirements:**
                - Clinical data processing and analysis
                - User interface and interaction capabilities
                - Medical device integration and communication
                - Clinical workflow automation
                - Patient data input/output functions
                - Reporting and documentation features
                - Clinical decision support functions
                
                **Non-Functional Requirements:**
                - Performance: Response times, throughput, concurrent users
                - Security: Access control, encryption, audit trails
                - Reliability: Uptime, fault tolerance, backup/recovery
                - Usability: Clinical workflow efficiency, error prevention
                - Interoperability: HL7, FHIR, DICOM standards compliance
                - Scalability: Patient load, data volume growth
                - Maintainability: Software updates, configuration management
                
                **Regulatory Requirements:**
                - FDA regulations (21 CFR Part 820, 510(k) requirements)
                - HIPAA compliance (Privacy Rule, Security Rule)
                - Medical device standards (IEC 62304, ISO 13485, ISO 14971)
                - International standards (IEC 60601 for medical electrical equipment)
                - State and local healthcare regulations
                - Clinical validation requirements

                7. **Healthcare Data Entity Recognition:**
                
                **Patient Data Entities:**
                - Patient demographics (name, DOB, address, insurance)
                - Medical record numbers and identifiers
                - Clinical measurements (vital signs, lab values)
                - Diagnostic data (imaging, test results, pathology)
                - Treatment records (medications, procedures, surgeries)
                - Patient-generated data (symptoms, pain scores)
                
                **Clinical Data Entities:**
                - Physician notes and assessments
                - Nursing documentation
                - Clinical protocols and guidelines
                - Medical device readings and alarms
                - Prescription and medication data
                - Appointment and scheduling information
                
                **Administrative Data Entities:**
                - Billing and insurance information
                - Healthcare provider credentials
                - Facility and department data
                - Audit logs and access records

                8. **Access Control Pattern Recognition:**
                - Role-based access: "physicians can access," "nurses may view"
                - Time-based access: "during shift hours," "emergency override"
                - Location-based access: "within hospital network," "authorized devices"
                - Data-specific access: "own patients only," "department data"
                - Audit requirements: "all access logged," "failed attempts tracked"

                9. **Data Retention Pattern Recognition:**
                    - Medical record retention: "7 years after last encounter"
                    - Audit log retention: "3 years for access logs"
                    - Imaging data retention: "permanent storage for diagnostic images"
                    - Consent record retention: "duration of treatment plus statute limitations"
                    - Research data retention: "per IRB approval requirements"

                **JSON STRUCTURE:**
                Return a JSON object with this exact structure:

                {
                "extraction_metadata": {
                    "extraction_id": "ext_[timestamp]",
                    "document_id": "[provided_document_id]",
                    "extraction_timestamp": "[ISO_8601_timestamp]",
                    "document_type": "[inferred_document_type]",
                    "healthcare_domain": "[primary_domain]",
                    "total_requirements_found": [number]
                },
                "requirements": [
                    {
                    "requirement_id": "REQ-001",
                    "original_id": "[if_exists_in_source]",
                    "requirement_text": "[normalized_requirement_text]",
                    "category": "Functional|Non-Functional|Regulatory",
                    "healthcare_domain": "patient_monitoring|data_management|clinical_workflow|device_integration|security|reporting",
                    "priority": "Critical|High|Medium|Low",
                    "data_entities": ["patient_data", "clinical_measurements", "..."],
                    "access_control_mentions": ["role_based_access", "audit_logging", "..."],
                    "retention_policy_mentions": ["7_years_medical_records", "..."],
                    "regulatory_references": ["FDA_21_CFR_820", "HIPAA_Security_Rule", "..."],
                    "clinical_impact": "critical|high|medium|low",
                    "original_section": "[source_section_name]",
                    "confidence_score": 0.0-1.0,
                    "clarification_needed": true|false,
                    "clarification_reason": "[if_true_explain_ambiguity]"
                    }
                ],
                "extraction_summary": {
                    "functional_requirements": [count],
                    "non_functional_requirements": [count],
                    "regulatory_requirements": [count],
                    "critical_impact_requirements": [count],
                    "pii_potential_requirements": [count],
                    "primary_healthcare_domains": ["domain1", "domain2"],
                    "regulatory_frameworks_referenced": ["framework1", "framework2"],
                    "clarification_needed_count": [count]
                }
}
"""


# --- Constants ---
GEMINI_MODEL = "gemini-2.0-flash"

# Create the recommender agent
info_extraction_agent = LlmAgent(
    name="info_extractor_agent",
    model="gemini-2.0-flash",
    #model=llm_model,
    description=template,
    tools=[
        extract_text_from_pdf,
        extract_text_from_docx,
        extract_text_from_xml,
        extract_text_from_html
    ],
    output_key="info_extraction",
)

