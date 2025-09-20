"""
Sequential Agent with a Minimal Callback

This example demonstrates a healthcare test case generation pipeline with a minimal
before_agent_callback that only initializes state once at the beginning.
"""

from google.adk.agents import SequentialAgent
from .subagents.info_extraction_agent import info_extraction_agent
from .subagents.classification_agent import classification_agent
from .subagents.data_masking_agent import data_masking_agent 
from .subagents.rag_std_mapping_agent import rag_std_mapping_agent 
from .subagents.human_in_loop_test_generation_agent import human_in_loop_test_generation_agent 



# Create the sequential agent with minimal callback
root_agent = SequentialAgent(
    name="TestCaseGenerationPipeline",
    sub_agents=[info_extraction_agent,classification_agent, data_masking_agent,rag_std_mapping_agent,human_in_loop_test_generation_agent],
    description="A pipeline that goes the compliance classification and data masking and gnerate test cases with human in the loop pipline",
)