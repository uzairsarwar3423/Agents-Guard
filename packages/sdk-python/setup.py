from setuptools import setup, find_packages

setup(
    name="agentguard",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "requests",
    ],
    author="AgentGuards Team",
    description="Python SDK for AgentGuards observability platform",
)
