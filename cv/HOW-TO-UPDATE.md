# How to update the CV and resume

The academic CV and the resume on the website are both built from one text file: `cv.md` in this folder. You only need to edit that file. Both PDFs and the Publications list on the About page are updated for you.

- The academic CV (`CV_Yang.pdf`) includes everything in the file, but job-description bullets appear only on the resume. Appointments on the academic CV are one-line title, institution, and dates.
- The resume (`Resume_Yang.pdf`) includes only the items you mark.

## 1. Open the file on GitHub

1. Open the website’s GitHub page in your browser.
2. Go into the `cv` folder.
3. Click `cv.md`.
4. Click the pencil (edit) icon.

## 2. Make your changes

- Change dates, titles, or wording as needed.
- To add a job, award, or similar item, copy an existing item and leave a blank line before and after it.
- For a publication, keep this order: title, then authors, then the journal or meeting, then a web link if there is one. Put a * after the corresponding or presenting author.
- To include an item on the resume as well as the academic CV, add `{resume}` at the end of that item’s first line. For a long job, mark only three or four of the most important bullets; if any bullets are marked, only those bullets appear on the resume. To include a whole section such as Languages, add `{resume}` at the end of the section heading.
- If the original wording is too long for the resume, write a short version in the same mark, like this: `{resume: short text}`. The resume will use the short text, and the academic CV will keep the original wording.
- Items without `{resume}` or `{resume: ...}` appear only in the academic CV.
- The About page will pick up three groups: Peer-reviewed journal articles, Dissertation and thesis, and Manuscripts in preparation. Conference presentations and the rest of the CV appear in the PDFs only.

## 3. Save

1. Click “Commit changes”.
2. Add a short note if you like (for example, “Added 2026 poster”).
3. Confirm the commit.

## 4. Wait about a minute

GitHub will rebuild both PDFs and refresh the Publications list on the About page. The date on both PDFs is added automatically. After a minute or two, open the site and download the CV or resume to check that your change is there. If it is not, wait a little longer and refresh the page.

You do not need to edit the PDFs or the About page by hand.
