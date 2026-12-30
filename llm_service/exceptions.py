class ApiError(Exception):
    """Base class for every error our API client raises."""


class ApiTimeoutError(ApiError):
    """The API did not answer in time (worth retrying)."""


class RateLimitError(ApiError):
    """HTTP 429: too many requests (retry after a pause)."""

    def __init__(self, message: str, retry_after: float | None = None) -> None:
        super().__init__(message)
        self.retry_after = retry_after


class AuthenticationError(ApiError):
    """HTTP 401 or 403 (retrying won't help)."""


class InvalidResponseError(ApiError):
    """The reply was not what we expected (retrying won't help)."""

class ServerError(ApiError):
  """HTTP 5xx (worth retrying)"""

class ApiConnectionError(ApiError):
  """Network failure other than timeout (worth retrying)."""


class ConfigError(Exception):
    """A required setting is missing or invalid."""

RETRYABLE = (ApiTimeoutError, RateLimitError, ServerError, ApiConnectionError)