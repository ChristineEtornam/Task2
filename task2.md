# Task 2 — Branches

## What This Task Is About

A branch lets you work on something new without touching the main code.

You create a branch, do your work there, and when you are done you
merge it back. If something goes wrong on the branch the main code
is completely unaffected.

In this task every student creates their own branch, adds a new
function to `calculator.py`, pushes the branch to GitHub, and the
instructor can see everyone's work as separate branches.

---

## Your Task

### Step 1 — Make sure you are on main and up to date

```bash
git checkout main
git pull
```

Always start from an updated main branch before creating a new branch.

---

### Step 2 — Create your own branch

Name the branch using your first name:

```bash
git checkout -b feature/yourname-new-function
```

For example if your name is Victor:
```bash
git checkout -b feature/victor-new-function
```

Confirm you are on your new branch:
```bash
git branch
```

The branch with `*` next to it is where you are. It should show your branch name.

---

### Step 3 — Add a new function to calculator.py

Open `task2_branches/calculator.py` and add this function below the divide function:

```python
def power(base, exponent):
    return base ** exponent
```

Then add a print line at the bottom of the `if __name__ == "__main__":` block:

```python
print(f"2 ^ 8   = {power(2, 8)}")
```

Save the file.

---

### Step 4 — Run it to confirm it works

```bash
cd task2_branches
python calculator.py
cd ..
```

You should see `2 ^ 8 = 256` printed at the bottom.

---

### Step 5 — Stage and commit on your branch

```bash
git add task2_branches/calculator.py
git commit -m "feature/yourname: Add power function to calculator"
```

---

### Step 6 — Push your branch to GitHub

```bash
git push -u origin feature/yourname-new-function
```

Go to GitHub and look at the repository. Click on the branches dropdown
at the top left. You should see your branch there alongside everyone
else's branches.

---

### Step 7 — Switch back to main and confirm your change is not there

```bash
git checkout main
cat task2_branches/calculator.py
```

The `power` function you added should NOT be visible here. It only
exists on your branch. This is the whole point of branches.

---

### Step 8 — Switch back to your branch

```bash
git checkout feature/yourname-new-function
cat task2_branches/calculator.py
```

Now your changes are back. Switching branches changes the files on your laptop.

---

### Bonus — Merge your branch into main

Once you are happy with your work:

```bash
git checkout main
git merge feature/yourname-new-function
git push
```

Then clean up the branch:

```bash
git branch -d feature/yourname-new-function
```

---

## Branch Naming Tips

Use hyphens not spaces. Be descriptive.

```
feature/add-login        ← good
bugfix/fix-null-error    ← good
my branch                ← bad (spaces do not work)
branch1                  ← bad (tells you nothing)
```
