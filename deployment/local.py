import os
import sys

import vertexai
from dotenv import load_dotenv
from vertexai.preview import reasoning_engines

from adk_test_genration_multiagents.agent import root_agent
from vertexai import agent_engines

import asyncio

async def run_session(app):
    print("Creating session...")
    session = await app.async_create_session(user_id="test_user")
    print("Session created:")
    print(f"  Session ID: {session.id}")
    print(f"  User ID: {session.user_id}")
    print(f"  App name: {session.app_name}")

    print("\nSending test query...")
    test_message = "System shall encrypt patient data at rest and in transit. Based on this, generate test case"
    print(f"Message: {test_message}")
    print("\nResponse:")
    async for event in app.async_stream_query(
        user_id="test_user",
        session_id=session.id,
        message=test_message,
    ):
        print(event)

def main():
    load_dotenv()
    project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
    location = os.getenv("GOOGLE_CLOUD_LOCATION")

    if not project_id or not location:
        print("Missing required environment variables.")
        sys.exit(1)

    vertexai.init(project=project_id, location=location)

    app = agent_engines.AdkApp(agent=root_agent, enable_tracing=False)#True)
    asyncio.run(run_session(app))

if __name__ == "__main__":
    main()
# def main():
#     # Load environment variables
#     load_dotenv()

#     project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
#     location = os.getenv("GOOGLE_CLOUD_LOCATION")

#     if not project_id:
#         print("Missing required environment variable: GOOGLE_CLOUD_PROJECT")
#         sys.exit(1)
#     elif not location:
#         print("Missing required environment variable: GOOGLE_CLOUD_LOCATION")
#         sys.exit(1)

#     # Initialize Vertex AI
#     print(f"Initializing Vertex AI with project={project_id}, location={location}")
#     vertexai.init(
#         project=project_id,
#         location=location,
#     )

#     # Create the app
#     print("Creating local app instance...")
#     app = agent_engines.AdkApp(
#         agent=root_agent,
#         enable_tracing=True,
#     )

#     # Create a session
#     print("Creating session...")
#     session = app.create_session(user_id="test_user")
#     print("Session created:")
#     print(f"  Session ID: {session.id}")
#     print(f"  User ID: {session.user_id}")
#     print(f"  App name: {session.app_name}")

#     # List sessions
#     print("\nListing sessions...")
#     sessions = app.list_sessions(user_id="test_user")
#     if hasattr(sessions, "sessions"):
#         print(f"Found sessions: {sessions.sessions}")
#     elif hasattr(sessions, "session_ids"):
#         print(f"Found session IDs: {sessions.session_ids}")
#     else:
#         print(f"Sessions response: {sessions}")

#     # Send a test query
#     print("\nSending test query...")
#     test_message = (
#         "System shall encrypt patient data at rest and in transit.based on this genrate test case"
#     )
#     print(f"Message: {test_message}")
#     print("\nResponse:")
#     for event in app.stream_query(
#         user_id="test_user",
#         session_id=session.id,
#         message=test_message,
#     ):
#         print(event)


# if __name__ == "__main__":
#     main()