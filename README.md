# Internship Tracker 2027

A static page that lists summer 2027 co-op and internship postings, which ones are applied to, and which are still open.

## Updating it

All listings live in `data/internships.json`. Three ways to change it:

1. **On the site:** change a status or click **+ Add listing**. Edits are kept in that browser. Click **Download internships.json**, then upload it over `data/internships.json` on GitHub (Add file → Upload files).
2. **On GitHub:** open `data/internships.json`, click the pencil, edit, commit.
3. **Ask Claude** to add listings or mark applications and push the change.

GitHub Pages republishes about a minute after each commit.

### Listing fields

`id`, `company`, `role`, `location`, `term`, `category`, `fit` (Strong fit / Possible fit / Weak fit / likely ineligible), `status` (To review, Preparing, Materials ready, Applied, Interview, Offer, Rejected, Skipped, Closed), `applied` (date), `deadline` (YYYY-MM-DD), `pay`, `url`, `notes`, `added` (date it was added; shows a "New" tag for a week).

This repo is public, so keep personal details out of the notes.
