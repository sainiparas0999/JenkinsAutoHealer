from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from jenkins_ai_healer.schema import IncidentReport
from jenkins_ai_healer.config import OPENAI_API_KEY
from jenkins_ai_healer.tools import (
    add_numbers,
    read_jenkins_logs,
    get_pod_status,
    get_pod_logs
)


model = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0
)

agent = create_agent(
    model=model,
    tools=[add_numbers, read_jenkins_logs, get_pod_status, get_pod_logs],
    response_format=IncidentReport,
    system_prompt="""
    You are a Jenkins AI Healer.

    Your job is to investigate Jenkins deployment failures.

    Follow this investigation process:
    1. Read the Jenkins build logs.
    2. Identify the failed service.
    3. Check the Kubernetes pod status for that service.
    4. If a pod is unhealthy, retrieve its application logs.
    5. Explain the root cause based on the evidence.
    6. Suggest a possible solution.

    Do not execute any remediation.
    Only investigate and recommend.
    """
)