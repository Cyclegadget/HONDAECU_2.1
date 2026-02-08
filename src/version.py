"""Version information for HondaECU."""
import os

__VERSION__ = "3.0.0"

try:
    import git
    repo = git.Repo(search_parent_directories=True)
    __VERSION__ = repo.git.describe("--tags")
except (ImportError, git.InvalidGitRepositoryError, git.GitCommandError):
    # Fallback to static version if git not available or not a git repo
    pass
