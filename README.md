# Mandeep Maparu • Portfolio

This folder contains the source and the ready-to-host website. You can publish the existing pages immediately. Python is only needed to use the included local preview or regenerate pages. All Python modules use the standard library. The website runs in a browser with plain HTML, CSS and JavaScript.

## Start on Windows

1. Extract the whole ZIP. Open the Mandeep-Portfolio folder.
2. With Python 3 installed, double-click `START-WINDOWS.cmd`. Alternatively, open a terminal in the folder and run `py -3 preview.py`.
3. Open [the local site](http://127.0.0.1:8000/) if your browser does not open automatically. Press Ctrl+C in the terminal to stop.

On macOS or Linux, run `python3 preview.py`. If port 8000 is busy, append `--port 8080`. For a preview without Python, open **dist** as the workspace folder in VS Code and use a local static web server such as Live Server.

The pages use root-relative links. Opening HTML by double-clicking or serving the parent folder will break styles, navigation and pictures.

## Where to edit

| What to change | File or folder |
| --- | --- |
| Shared header, footer, contact links, About page and project detail pages | src/build.py |
| Home page sections, numbers, timeline and featured QuizMind section | src/scroll_home.py |
| Technology strip, animated scene and interactive demo markup | src/landing.py |
| Skills and linked project examples | src/expertise.py |
| 16 GitHub project entries and live URLs | src/projects.json |
| Four WordPress entries | src/wordpress.json |
| Project spotlight order, slides and Quick view | src/directory.py |
| Shared icons | src/icons.svg |
| Colors, typography, spacing and responsive layouts | dist/*.css |
| Navigation, theme, project filters, batches of eight and contact drafts | dist/portfolio.js |
| Homepage effects and interactive samples | dist/studio.js |
| Skills tabs | dist/expertise.js |
| Spotlight timing, gallery controls and Quick view | dist/directory.js and dist/directory.css |
| Portrait, CV and branding | dist/mandeep-angle.webp, dist/Mandeep-Maparu-CV.pdf, dist/mark.svg and dist/favicon.svg |

**Keep the dist folder.** It contains original CSS, JavaScript, images, font licenses and the CV as well as generated HTML. The build only writes HTML. To change an image or the CV, replace it under its existing name or update the corresponding paths.

## Rebuild after editing src

Stop the preview before restarting it with a build. From the extracted folder run one of the following.

- Windows — `py -3 preview.py --build`
- macOS or Linux — `python3 preview.py --build`

To regenerate HTML without starting a server, run `py -3 -X utf8 src/build.py` on Windows or `python3 -X utf8 src/build.py` on macOS or Linux. Keep text files in UTF-8. Changes made directly to HTML in dist will be overwritten by the next rebuild. CSS and JavaScript changes only need a browser refresh.

## Change the project catalog

For example, update the live address in the QuizMind entry in src/projects.json, save the JSON and rebuild. Each optional `live` field provides the View live button. The Live filter uses this field. The catalog is stored locally and does not sync automatically with GitHub.

Keep the current index values and the order of the JSON entries when editing existing projects. Other sections use those indices. The four Spotlight projects are GestureDrive, Manu AI, QuizMind and Fast Credit Solution. To change the playback speed, update the 8000 millisecond duration in dist/directory.js and the matching 8 second slide-time animation in dist/directory.css.

Adding projects requires updating the related entries in the records list and the length check in src/build.py. Update the totals in the templates, the filters and pagination limits in dist/portfolio.js as needed. The existing gallery.webp and wordpress.webp files are grids of thumbnails. For a new project, you can add a separate image under dist and give it a dedicated case in the cover function in src/build.py.

## Publish on your own hosting

1. Review your personal details, public email and CV. Replace the original site domain in the og:image line of src/build.py with your new domain and rebuild to use your own social preview URL.
2. Use **dist** as the public directory on a static host. When uploading manually, copy everything inside dist to your domain's web root, including the projects and fonts folders. The homepage should be served at /index.html.
3. For repository-based hosting, keep dist committed and select dist as the publish directory. The prebuilt pages need no install or build command. On a host supporting Python, you can alternatively run `python3 -X utf8 src/build.py` before publishing dist.
4. Use a domain or subdomain root. A subfolder such as /portfolio/ requires rewriting root-relative asset, navigation and script URLs.
5. Test the CV, contact draft, project search, the four spotlight slides and both live project links on your domain.

## Scope

The package contains all 25 portfolio pages, its embedded interactive samples and all portfolio assets. Full standalone apps and third-party sites linked from the portfolio remain external. The Contact form opens an email draft in the visitor's mail app and supports copying the draft. Sending or storing messages on a server would require a separate backend.

The source and public files match the portfolio release e76e545. The export omits hosting-account configuration, credentials and Git history. The preview helper and this guide are provided separately from the public website.
