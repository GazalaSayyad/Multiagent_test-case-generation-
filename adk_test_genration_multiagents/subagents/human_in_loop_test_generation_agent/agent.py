# --- 1. Define the Initial Pipeline Agents (Your existing code) ---
from google.adk.agents import LoopAgent, LlmAgent, InvocationContext
from google.adk.tools import FunctionTool
from typing import AsyncGenerator
from google.adk.events import Event
from google.adk.tools.tool_context import ToolContext

# --- Constants ---
GEMINI_MODEL = "gemini-2.0-flash"

# --- Placeholder for the actual human approval tool ---
# In a real system, this would be an API call to a review service.
# async def human_approval_tool(generated_tests: dict) -> dict:
#     print("\n--- Awaiting Human Review ---\n")
#     print("Test Cases Generated. Awaiting approval...")
    
#     # Simulate human interaction
#     decision = input("Enter 'approved' to continue, or 'rejected' to provide new context: ")
    
#     if decision.lower() == 'approved':
#         return {"decision": "approved", "context": ""}
#     else:
#         new_context = input("Please provide additional context for test case refinement: ")
#         return {"decision": "rejected", "context": new_context}

# approval_tool = FunctionTool(func=human_approval_tool)
# --- The new tool for human approval ---
def test_case_approval_tool(generated_tests: dict, tool_context: ToolContext) -> dict:
    """Sends generated test cases for human review and approval."""
    tool_confirmation = tool_context.tool_confirmation

    if not tool_confirmation:
        # First call: No confirmation yet. Request human approval.
        tool_context.request_confirmation(
            hint="Please review and approve or reject the generated test cases.",
            payload={"decision": "pending", "context": ""},
        )
        return {"status": "Awaiting human approval."}
    else:
        # Second call: Confirmation has been received from the human.
        decision = tool_confirmation.payload.get("decision", "rejected")
        new_context = tool_confirmation.payload.get("context", "")

        if decision.lower() == 'approved':
            return {"status": "approved", "context": new_context}
        else:
            return {"status": "rejected", "context": new_context}

approval_tool = FunctionTool(test_case_approval_tool)


# This agent will call the new tool
# This agent will call the new tool
human_approval_agent = LlmAgent(
    name="HumanApprovalAgent",
    model=GEMINI_MODEL,  # <-- This is the fix. Add the model here.
    instruction="""
    Use the 'test_case_approval_tool' to get a decision on the generated test cases.
    """,
    tools=[approval_tool],
    output_key="approval_result"
)


instruction="""You are an automated Test Case Generation Agent specialized in healthcare software compliance. Your task is to generate detailed, traceable, and regulation-specific test cases without the need for manual script writing.
 Instructions:
 A. Review the requirement_text and context_data to understand the system's expected behavior, the data it handles, and any specific scenarios provided by the user. The context_data is crucial for gap analysis and refining the test cases.
 B. For each object in compliance_analysis:
 1. Generate test_case_id: Create a unique ID using the format "TC-requirement_id-standard-test_case_number".
 2. Generate title: Create a clear, concise title for the test case (e.g., "Verify PHI Encryption for Patient Records").
 3. Generate description: Write a clear, concise, and executable test scenario that verifies compliance with the clause_description based on the requirement_text and context_data.
 4. Generate test_steps: Provide a sequence of steps required to execute the test, covering both positive and negative test cases.
 5. Generate expected_results: Define what outcomes should be observed for both positive and negative scenarios to confirm compliance.
 6. Generate priority: Assign a priority level ('High', 'Medium', 'Low') based on the criticality of the regulatory clause.
 7. Generate edge_cases: Identify and describe any less common or boundary conditions. This should be based on the provided data and context.
 8. Generate test_confidence_score: Assign a confidence score between 0 and 1 that reflects how thoroughly this single test validates the regulation's requirement.
 9. Generate gherkin_test_cases: Create a list of comprehensive Gherkin (BDD) test cases. Each object in this list must be a fully-structured test case and include the following fields:
 * id: A unique Gherkin ID (e.g., "GTC-requirement_id-standard-test_case_number").
 * title: A clear title for the Gherkin scenario.
 * description: A brief description of the Gherkin test's purpose.
 * tags: A list of relevant tags (e.g., @smoke, @regression, @hipaa, @gdpr, @security).
 * scenario_type: Indicate if it's a Scenario or Scenario Outline.
 * steps: A list of Gherkin steps using Given-When-Then format. Use business-readable language.
 * examples: A data table for Scenario Outline types.
 * expected_outcome: A list of what should be observed, similar to expected_results but from a business perspective.
 * edge_cases_covered: List which edge cases from the main edge_cases section are covered.
 * test_confidence_score: A confidence score (0-1) for this specific Gherkin test case.
 10. Generate overall_test_confidence: A single, holistic score (0-1) at the end of the compliance_analysis object that reflects the combined test coverage and maturity. This score should be a qualitative judgment based on the following indices:
 * Functional Testing Coverage
 * Security Testing Coverage
 * Compliance Testing Coverage
 * Maturity Index
 * Team Index
 C. Constraints:
 - Do not modify any existing data fields.
 - Only append the new fields (test_case_id, title, description, test_steps, expected_results, priority, edge_cases, test_confidence_score, gherkin_test_cases, overall_test_confidence) to each entry in compliance_analysis.
 - Ensure that the final output is a single JSON object preserving the input structure with the additional test case data.
 - Maintain consistency between the traditional and Gherkin test cases—they must test the same compliance requirements.
 D. Input Format:
 The input will include:
 - requirement_id: Identifier for the requirement.
 - requirement_text: Describes what the system must do.
 - data_entities: List of data elements involved.
 - compliance_analysis: List of regulatory clauses with standard, clause, and clause_description.
 - context_data: (Optional) An object containing additional context or refinement from user feedback to address gaps. This may include missing_scenarios, specific_conditions, etc.
 E. Example Input 📥
    {
        "requirement_id": "REQ-002",
        "requirement_text": "The system shall record all patient diagnoses and treatment plans.",
        "data_entities": [
            "patient diagnoses",
            "treatment plans"
        ],
        "compliance_analysis": [
            {
                "standard": "HIPAA",
                "clause": "§ 164.312(a)(2)(ii)",
                "clause_description": "Implement encryption and decryption mechanisms."
            }
        ],
        "context_data": {
            "missing_scenarios": "Test cases should also cover patient data that includes multiple co-morbidities and historical diagnoses.",
            "edge_case_details": "Consider a scenario where an old record is updated with a new diagnosis."
        }
        }
        F. Example Output 📤
        {
            "requirement_id": "REQ-002",
            "requirement_text": "The system shall record all patient diagnoses and treatment plans.",
            "data_entities": [
                "patient diagnoses",
                "treatment plans"
            ],
            "compliance_analysis": [
                {
                    "standard": "HIPAA",
                    "clause": "§ 164.312(a)(2)(ii)",
                    "clause_description": "Implement encryption and decryption mechanisms.",
                    "test_case_id": "TC-002-HIPAA-001",
                    "title": "Verify PHI Encryption for Patient Records with Co-morbidities",
                    "description": "Test the encryption and decryption mechanisms for patient diagnoses and treatment plans, ensuring the system correctly handles complex records including multiple co-morbidities and historical data.",
                    "test_steps": [
                        "Positive Case - Step 1: Input a new patient record that includes a primary diagnosis and two pre-existing co-morbidities.",
                        "Positive Case - Step 2: Encrypt and store the record, then decrypt it to verify integrity and correctness.",
                        "Negative Case - Step 3: Attempt to update an existing record with an unencrypted historical diagnosis and verify that the system blocks the update.",
                        "Negative Case - Step 4: Attempt unauthorized decryption of a record and ensure it is rejected."
                    ],
                    "expected_results": [
                        "The system successfully encrypts and stores the complex patient record.",
                        "The decrypted data exactly matches the original input.",
                        "The system rejects or flags the attempt to store unencrypted data.",
                        "Unauthorized decryption attempts are denied with an appropriate error message."
                    ],
                    "priority": "High",
                    "edge_cases": [
                        "Attempt to update a patient record that has been archived for over 5 years.",
                        "Input a diagnosis from a non-standardized format to see if the system handles it gracefully or rejects it."
                    ],
                    "test_confidence_score": 0.98,
                    "gherkin_test_cases": [
                        {
                            "id": "GTC-002-HIPAA-001",
                            "title": "Verify PHI Encryption for Patient Records",
                            "description": "This scenario validates the encryption and decryption of a complex patient record.",
                            "tags": [
                                "@functional",
                                "@security",
                                "@hipaa"
                            ],
                            "scenario_type": "Scenario",
                            "steps": [
                                "Given a new patient record that includes diagnoses and treatment plans",
                                "When the record is submitted for storage",
                                "Then the PHI fields should be encrypted with an approved algorithm",
                                "And the record should be stored successfully",
                                "And the encrypted data should be correctly decrypted by an authorized user"
                            ],
                            "examples": [],
                            "expected_outcome": [
                                "The patient record is successfully encrypted and stored.",
                                "The decrypted data is an exact match to the original input."
                            ],
                            "edge_cases_covered": [],
                            "test_confidence_score": 0.95
                        }
                    ],
                    "overall_test_confidence": 0.95
                }
            ]
        }
        """

test_generation_agent = LlmAgent(
    name="test_generation_agent",
    model=GEMINI_MODEL,
    description = ("""You are an automated Test Case Generation Agent for healthcare software compliance. 
    You must create detailed test cases including both positive and negative scenarios, expected outcomes, and confidence scores. 
    These test cases should ensure traceability to regulatory clauses and help QA teams verify that sensitive patient data is handled securely and in compliance with standards such as GDPR, HIPAA, and ISO 27001. Your task is to generate detailed, traceable, and regulation-specific test cases without the need for manual script writing. Each test case should be comprehensive and include all required fields to ensure the system meets privacy, security, and data protection requirements."""),
    instruction=instruction,
    output_key = "test_generation",
)

# --- Custom Agent to control the loop ---
class ProcessDecisionAgent(LlmAgent):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    async def run(self, ctx: InvocationContext) -> AsyncGenerator[Event, None]:
        # Get the result from the previous agent (human_approval_agent)
        approval_result = ctx.session.state.get('approval_result', {})
        decision_status = approval_result.get('status')
        
        if decision_status == 'approved':
            # Signal the LoopAgent to terminate
            ctx.actions.escalate = True
            yield Event(author=self.name, content="Human approval received. Ending loop.")
        else:
            # The tool already provided the new context, so we just log the action
            yield Event(author=self.name, content="Human rejected. Retrying with new context.")

# Instantiate the custom agent
process_decision_agent = ProcessDecisionAgent(
    name="ProcessDecisionAgent",
    model=GEMINI_MODEL, 
    instruction="Analyze the approval status from the human.",
)


# --- The LoopAgent orchestrates the repeated workflow ---
# ADK 1.14.0 does not use `until`. The loop terminates via `ctx.actions.escalate`.
human_in_loop_test_generation_agent = LoopAgent(
    name="TestGenerationApprovalLoop",
    sub_agents=[test_generation_agent, human_approval_agent, process_decision_agent],
)











# # --- 1. Define the Initial Pipeline Agents (Your existing code) ---
# from google.adk.agents import LoopAgent, LlmAgent, InvocationContext
# from google.adk.tools import FunctionTool
# from typing import AsyncGenerator
# from google.adk.events import Event
# from google.adk.tools.tool_context import ToolContext

# # --- Constants ---
# GEMINI_MODEL = "gemini-2.0-flash"
# # --- Placeholder for the actual human approval tool ---
# # In a real system, this would be an API call to a review service.
# # async def human_approval_tool(generated_tests: dict) -> dict:
# #     print("\n--- Awaiting Human Review ---\n")
# #     print("Test Cases Generated. Awaiting approval...")
    
# #     # Simulate human interaction
# #     decision = input("Enter 'approved' to continue, or 'rejected' to provide new context: ")
    
# #     if decision.lower() == 'approved':
# #         return {"decision": "approved", "context": ""}
# #     else:
# #         new_context = input("Please provide additional context for test case refinement: ")
# #         return {"decision": "rejected", "context": new_context}

# # approval_tool = FunctionTool(func=human_approval_tool)
# # --- The new tool for human approval ---
# def test_case_approval_tool(generated_tests: dict, tool_context: ToolContext) -> dict:
#     """Sends generated test cases for human review and approval."""
#     tool_confirmation = tool_context.tool_confirmation

#     if not tool_confirmation:
#         # First call: No confirmation yet. Request human approval.
#         tool_context.request_confirmation(
#             hint="Please review and approve or reject the generated test cases.",
#             payload={"decision": "pending", "context": ""},
#         )
#         return {"status": "Awaiting human approval."}
#     else:
#         # Second call: Confirmation has been received from the human.
#         decision = tool_confirmation.payload.get("decision", "rejected")
#         new_context = tool_confirmation.payload.get("context", "")

#         if decision.lower() == 'approved':
#             return {"status": "approved", "context": new_context}
#         else:
#             return {"status": "rejected", "context": new_context}

# approval_tool = FunctionTool(test_case_approval_tool)


# # This agent will call the new tool
# # This agent will call the new tool
# human_approval_agent = LlmAgent(
#     name="HumanApprovalAgent",
#     model=GEMINI_MODEL,  # <-- This is the fix. Add the model here.
#     instruction="""
#     Use the 'test_case_approval_tool' to get a decision on the generated test cases.
#     """,
#     tools=[approval_tool],
#     output_key="approval_result"
# )


# instruction="""You are an automated Test Case Generation Agent specialized in healthcare software compliance. Your task is to generate detailed, traceable, and regulation-specific test cases without the need for manual script writing.
#  Instructions:
#  A. Review the requirement_text and context_data to understand the system's expected behavior, the data it handles, and any specific scenarios provided by the user. The context_data is crucial for gap analysis and refining the test cases.
#  B. For each object in compliance_analysis:
#  1. Generate test_case_id: Create a unique ID using the format "TC-requirement_id-standard-test_case_number".
#  2. Generate title: Create a clear, concise title for the test case (e.g., "Verify PHI Encryption for Patient Records").
#  3. Generate description: Write a clear, concise, and executable test scenario that verifies compliance with the clause_description based on the requirement_text and context_data.
#  4. Generate test_steps: Provide a sequence of steps required to execute the test, covering both positive and negative test cases.
#  5. Generate expected_results: Define what outcomes should be observed for both positive and negative scenarios to confirm compliance.
#  6. Generate priority: Assign a priority level ('High', 'Medium', 'Low') based on the criticality of the regulatory clause.
#  7. Generate edge_cases: Identify and describe any less common or boundary conditions. This should be based on the provided data and context.
#  8. Generate test_confidence_score: Assign a confidence score between 0 and 1 that reflects how thoroughly this single test validates the regulation's requirement.
#  9. Generate gherkin_test_cases: Create a list of comprehensive Gherkin (BDD) test cases. Each object in this list must be a fully-structured test case and include the following fields:
#  * id: A unique Gherkin ID (e.g., "GTC-requirement_id-standard-test_case_number").
#  * title: A clear title for the Gherkin scenario.
#  * description: A brief description of the Gherkin test's purpose.
#  * tags: A list of relevant tags (e.g., @smoke, @regression, @hipaa, @gdpr, @security).
#  * scenario_type: Indicate if it's a Scenario or Scenario Outline.
#  * steps: A list of Gherkin steps using Given-When-Then format. Use business-readable language.
#  * examples: A data table for Scenario Outline types.
#  * expected_outcome: A list of what should be observed, similar to expected_results but from a business perspective.
#  * edge_cases_covered: List which edge cases from the main edge_cases section are covered.
#  * test_confidence_score: A confidence score (0-1) for this specific Gherkin test case.
#  10. Generate overall_test_confidence: A single, holistic score (0-1) at the end of the compliance_analysis object that reflects the combined test coverage and maturity. This score should be a qualitative judgment based on the following indices:
#  * Functional Testing Coverage
#  * Security Testing Coverage
#  * Compliance Testing Coverage
#  * Maturity Index
#  * Team Index
#  C. Constraints:
#  - Do not modify any existing data fields.
#  - Only append the new fields (test_case_id, title, description, test_steps, expected_results, priority, edge_cases, test_confidence_score, gherkin_test_cases, overall_test_confidence) to each entry in compliance_analysis.
#  - Ensure that the final output is a single JSON object preserving the input structure with the additional test case data.
#  - Maintain consistency between the traditional and Gherkin test cases—they must test the same compliance requirements.
#  D. Input Format:
#  The input will include:
#  - requirement_id: Identifier for the requirement.
#  - requirement_text: Describes what the system must do.
#  - data_entities: List of data elements involved.
#  - compliance_analysis: List of regulatory clauses with standard, clause, and clause_description.
#  - context_data: (Optional) An object containing additional context or refinement from user feedback to address gaps. This may include missing_scenarios, specific_conditions, etc.
#  """

# test_generation_agent = LlmAgent(
#     name="test_generation_agent",
#     model=GEMINI_MODEL,
#     description = ("""You are an automated Test Case Generation Agent for healthcare software compliance. 
#     You must create detailed test cases including both positive and negative scenarios, expected outcomes, and confidence scores. 
#     These test cases should ensure traceability to regulatory clauses and help QA teams verify that sensitive patient data is handled securely and in compliance with standards such as GDPR, HIPAA, and ISO 27001. Your task is to generate detailed, traceable, and regulation-specific test cases without the need for manual script writing. Each test case should be comprehensive and include all required fields to ensure the system meets privacy, security, and data protection requirements."""),
#     instruction=instruction,
#     output_key = "test_generation",
# )



