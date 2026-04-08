from strands.models.bedrock import BedrockModel

DEFAULT_MODEL = "eu.anthropic.claude-3-5-sonnet-20240620-v1:0"


def load_model() -> BedrockModel:
    """Get Bedrock model client using IAM credentials."""
    return BedrockModel(model_id=DEFAULT_MODEL)
