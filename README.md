# kushaj.com portfolio: how to update

Everything lives in one file: `index.html`. No build step.

## Add a new job
Find `EXPERIENCE` in index.html. Copy one `<div class="job">...</div>` block, paste it at the top, and edit the company, dates and bullets.

## Add a new case study
1. Find `CASE STUDY 1`. Copy the whole `<article ...> ... </article>` block and paste it after the last case study.
2. Give it a new `data-view` name, e.g. `data-view="new-project"` (letters, numbers, hyphens only).
3. Replace the text, the 3 "at a glance" boxes and the diagram.
4. Under `PROJECTS`, copy an `<a class="project">` block and set its link to `href="#new-project"`.
5. Update the "Next case study" links so they still loop.

## Add a small build
Under "Other builds" in the Projects section, copy an `<li>` and edit it.

## Update the intro
Search for `class="summary"` and edit the paragraph.

## Easiest option
Send the details to Claude with this file and ask for the update.

## Publish (GitHub Pages)
Live at https://kushajjee-tech.github.io from the repo `kushajjee-tech.github.io`.
To update: edit index.html, then commit and push (or ask Claude Code to "commit and push").

## Adding a domain later
Buy the domain, then in the repo go to Settings > Pages > Custom domain and follow GitHub's DNS steps.
