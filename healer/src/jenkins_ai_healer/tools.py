from pathlib import Path
from langchain.tools import tool

@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b

@tool
def read_jenkins_logs() -> str:
    """Read the latest Jenkins build log."""

    log_path = (
        Path(__file__).resolve().parents[2]
        / "sample_data"
        / "jenkins_build.log"
    )

    if not log_path.exists():
        return "Jenkins log file not found."

    return log_path.read_text(encoding="utf-8")


@tool
def get_pod_status(service_name: str) -> str:
    """Get Kubernetes pod statuses for a given service."""

    if service_name == "payment-service":
        return """
        Pod: payment-service-abc123
        Status: CrashLoopBackOff

        Pod: payment-service-def456
        Status: Running
        """

    return f"No pods found for service: {service_name}"


@tool
def get_pod_logs(pod_name: str) -> str:
    """Get application logs for a specific Kubernetes pod."""

    if pod_name == "payment-service-abc123":
        return """
        Connecting to database...
        ERROR: Connection refused by database server.
        Application startup failed.
        Container terminated.
        """

    return f"No logs available for pod: {pod_name}"