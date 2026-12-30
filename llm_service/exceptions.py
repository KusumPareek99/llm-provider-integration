
class LLMServiceError(Exception):
    """Base class for every error raised by the LLM service."""


class ProviderTimeoutError(LLMServiceError):
    """The LLM service did not respond in time."""


class RateLimitError(LLMServiceError):
    """HTTP 429: Too many requests. Retry after a pause."""

    def __init__(self, message: str, retry_after: float | None = None) -> None:
        super().__init__(message)
        self.retry_after = retry_after


class AuthenticationError(LLMServiceError):
    """HTTP 401 or 403: Authentication failed. Retrying will not help."""


class ServerError(LLMServiceError):
    """HTTP 5xx: Server-side error. Worth retrying."""


class InvalidRequestError(LLMServiceError):
    """The request was invalid. Retrying without changes will not help."""


class InvalidResponseError(LLMServiceError):
    """The response was unexpected or malformed. Retrying will not help."""


# Retryable exceptions:
# - TimeoutError: The request may succeed on retry.
# - RateLimitError: Retry after the specified retry_after delay.
# - ServerError: Temporary server-side failure.
#
# AuthenticationError, InvalidRequestError, and InvalidResponseError
# are not retryable because retrying the same request will not resolve them.

RETRYABLE = (TimeoutError, RateLimitError, ServerError,)
