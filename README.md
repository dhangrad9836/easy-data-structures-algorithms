# Python Project Lab

A static website for GitHub Pages. It teaches Python data structures and algorithms
through eight small, finished apps. Each project has:

- a browser demo you can click,
- the complete Python file,
- a step-by-step walkthrough,
- the real output of the program,
- ideas for changes.

## Projects

| # | Project | Topic |
|---|---------|-------|
| 1 | Undo history | Stack |
| 2 | Job print queue | Queue |
| 3 | Music playlist | Linked list |
| 4 | Word counter | Hash map |
| 5 | Leaderboard | Insertion sort, merge sort |
| 6 | Guess my number | Binary search |
| 7 | Autocomplete | Trie |
| 8 | Maze solver | Breadth-first search |

## Run the site locally

```bash
python3 -m http.server 3000
```

Then open <http://localhost:3000>.

## Run one project

```bash
python3 python/stack_history.py
```

All project files use the standard library only and need Python 3.8 or newer.

## Publish to GitHub Pages

1. Push this folder to a repository. The empty file `.nojekyll` must go too. It is a hidden file, so run `git add .nojekyll` if `git status` does not show it.
2. Open **Settings → Pages**.
3. Set **Source** to **Deploy from a branch**.
4. Set **Branch** to `main` and the folder to `/ (root)`. Save.
5. The site is live at `https://<user>.github.io/<repo>/` after a minute or two.

Every link is relative, so the site also works from a repository subpath.

There is no build step. The files in this folder are the site itself.
Keep the empty file `.nojekyll` at the root. It stops GitHub Pages from
running Jekyll, and it keeps the site fast and unchanged.

If the page looks plain after you turn Pages on, wait two minutes, then
reload. GitHub Pages builds the site once, and it can be slow the first time.

## Layout

```
index.html              home page and course map
projects/*.html         one walkthrough per project
python/*.py             the complete, runnable code
assets/css/style.css    all styling
assets/js/site.js       page shell, syntax highlight, demo helpers
```
