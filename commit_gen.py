import git
def get_diff(): repo = git.Repo('.'); return repo.git.diff('--staged')
