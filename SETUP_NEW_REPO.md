# Set Up A Separate GitHub Repo

This folder is the ISRA version derived from the original `misaelr5/mycode-os` project.

The original Git remote was removed after cloning so this working copy cannot accidentally push to the CS50x/portfolio repository.

## Recommended New Repository

Create one new GitHub repository:

- `isra`

Keep it separate from `misaelr5/mycode-os`.

## Verify Remotes

```bash
git remote -v
```

If the command prints nothing, the clone is currently safe and detached from the original remote.

## Connect The New Repo

After creating the empty GitHub repository, run one of these:

```bash
git remote add origin https://github.com/misaelr5/isra.git
git branch -M main
git push -u origin main
```

Before pushing, run:

```bash
git status
git remote -v
```

Confirm `origin` points to the new business repository, not to `misaelr5/mycode-os`.
