# teltam.github.io

Run `make` to rebuild the site or `make serve` to preview it at http://localhost:8000.

Write posts in `md/` and put images in `media/`. Use Markdown image links such as
`![](../media/example.png){width=700}` so Pandoc can render them. Include the
image files in the same commit as the post.

Rebuild from git will regenerate the html files and use git history to add the appropriate timestamp (see scripts file used).