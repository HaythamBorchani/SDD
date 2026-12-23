"""Errors the pilot raises; the CLI turns them into one-line messages."""


class PilotError(Exception):
    """A problem with a task, an arm or a run that stops the command."""
