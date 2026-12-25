"""Failures that services and rules may raise. main.py turns them into HTTP responses."""


class AppError(Exception):
    status = 500


class Unauthenticated(AppError):
    status = 401


class Forbidden(AppError):
    status = 403


class NotFound(AppError):
    status = 404


class Conflict(AppError):
    """Valid input that the current state does not allow, such as too few remaining portions."""

    status = 409


class Invalid(AppError):
    """Input that breaks a business rule, such as a pickup deadline in the past."""

    status = 422
