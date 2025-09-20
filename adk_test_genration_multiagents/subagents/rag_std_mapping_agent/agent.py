# mcp_agent.py
from google.adk.agents import Agent
# Import the tool function directly from the script where it's defined


import pandas as pd
import bigframes.pandas as bpd
import bigframes.bigquery as bq
import os
from bigframes.ml.llm import TextEmbeddingGenerator
from google.adk.agents import LlmAgent

# --- BigQuery and BigFrames Setup ---
PROJECT_ID = "proven-entropy-471214-e3"
DATASET_ID = "all_stds_data"
TEXT_EMBEDDING_TABLE_ID = "FDA_standards"
FULL_TABLE_ID = f"{PROJECT_ID}.{DATASET_ID}.{TEXT_EMBEDDING_TABLE_ID}"
bpd.options.bigquery.project = PROJECT_ID
bpd.options.bigquery.location = "asia-south1"

# Create an embedding model instance (should be done once)
#embedding_model = TextEmbeddingGenerator(model_name="text-embedding-005")
embedding_model = TextEmbeddingGenerator(
    model_name="text-embedding-005",
    connection_name="projects/587963669558/locations/asia-south1/connections/vertexai_connection"
)

# This is the tool function for your RAG Agent. It is now registered as an ADK tool.
# The `@tool_server.register_tool` decorator exposes this function to the agent.

def regulatory_search_tool(software_requirement: str) -> str:
    """
    Performs a vector search to find relevant regulatory standards
    for a given software requirement.

    Args:
        software_requirement: The software requirement text to map.

    Returns:
        A string summarizing the top relevant standards and their text.
    """
    try:
        # Step 1: Convert the software requirement into an embedding
        query_df = bpd.DataFrame([{"content": software_requirement}])
        query_embedding = embedding_model.predict(query_df)

        # Step 2: Perform the vector search on the indexed table
        vector_search_results = bq.vector_search(
            base_table=FULL_TABLE_ID,
            column_to_search="ml_generate_embedding_result",
            query=query_embedding,
            distance_type="COSINE",
            query_column_to_search="ml_generate_embedding_result",
            top_k=5
        )

        # Step 3: Format the results into a readable string
        formatted_results = "Top 5 Most Relevant Standards & Clauses:\n\n"
        for index, row in vector_search_results.iterrows():
            formatted_results += f"--- Result {index + 1} ---\n"
            formatted_results += f"Source PDF: {row['pdf_name']}\n"
            formatted_results += f"Page: {row['page']}\n"
            formatted_results += f"Similarity Score: {row['distance']:.4f}\n"
            formatted_results += f"Relevant Text:\n'{row['content']}'\n\n"

        return formatted_results

    except Exception as e:
        return f"An error occurred during vector search: {e}"

# Define the updated instruction string
instruction = """ You are a Regulatory Interpretation Agent specialized in healthcare compliance.
                Based on the provided requirement, use your tools to retrieve the most relevant regulatory documents, clauses, or guidelines from your knowledge base.
                Instructions:
                Analyze the provided requirement_text and data_entities to understand the full context of the software's function.
                Action: Call the regulatory_search_tool with the requirement_text as the argument. The tool will return a list of the top 5 most semantically relevant standards and clauses.
                Prioritize documents related to data protection, patient privacy, encryption, and other healthcare-specific frameworks.
                Format your final response as a JSON object with a single top-level key: "compliance_analysis". The value for this key should be an array of objects.
                For each retrieved result, create an object with the following keys and values:
                standard: The name of the standard (e.g., "HIPAA", "GDPR", "ISO 27001").
                clause: The specific clause or article number.
                clause_description: A brief summary or the exact text of the relevant section.
                Sample Input 📥
                JSON
                {
                "requirement_id": "REQ-002",
                "requirement_text": "The system shall record all patient diagnoses and treatment plans.",
                "data_entities": [
                    "patient diagnoses",
                    "treatment plans"
                ]
                }
                Sample Output 📤
                JSON
                {
                "requirement_id": "REQ-002",
                "requirement_text": "The system shall record all patient diagnoses and treatment plans.",
                "data_entities": [
                    "patient diagnoses",
                    "treatment plans"
                ],
                {
                "compliance_analysis": [
                    {
                    "standard": "ISO 27001",
                    "clause": "A.10.1",
                    "clause_description": "Cryptographic controls must be applied to protect information."
                    },
                    {
                    "standard": "HIPAA",
                    "clause": "§ 164.312(a)(2)(ii)",
                    "clause_description": "Implement encryption and decryption mechanisms."
                    },
                    {
                    "standard": "GDPR",
                    "clause": "Art. 9",
                    "clause_description": "Processing of special categories of personal data, such as health data, is prohibited unless an exception applies."
                    }
                ]
                }

                Constraint: Do not include any test case information in your output. Your only job is to provide the regulatory mapping.
            """

# Define the agent with the updated instruction
rag_std_mapping_agent = LlmAgent(
    name="regulatory_stds_interpretation_agent",
    model="gemini-2.0-flash",
    description=("""You are a Regulatory and standards mapping Interpretation Agent specializing in healthcare compliance. 
                 Your task is to analyze a given software requirement and, using available tools(semantic search to retrieve applicable standards and clauses from the vector store), 
                 identify and retrieve the most relevant regulatory documents, clauses, and guidelines from your knowledge base."""
        
    ),
    instruction=instruction,
    tools=[regulatory_search_tool],
    output_key="rag_std_map",
)

