# Photos

Every photo spot on the site looks for a file in this folder with a specific name.
Upload a picture with that exact name (lowercase, ending in `.jpg`) and it appears on the site
within a minute or two. No code changes needed. Until then the spot shows "Photo coming soon".

How to upload: on github.com open this `photos` folder → **Add file** → **Upload files** → drag the
photo in (renamed first) → **Commit changes**.

Tips: iPhone photos are often `.HEIC`. Export or share them as JPG first. Keep each photo under ~1 MB
(resize to about 1600px wide) so the site stays fast.

| File name | Where it shows |
|---|---|
| `nina.jpg` | Home page, next to "Hi, I'm Nina" (portrait, tall photo works best) |
| `gallery-1.jpg` | Home gallery, Hospitality & work (large tile) |
| `gallery-2.jpg` | Home gallery, McGill |
| `gallery-3.jpg` | Home gallery, Travel |
| `gallery-4.jpg` | Home gallery, Volunteering |
| `gallery-5.jpg` | Home gallery, Hospitality & work |
| `gallery-6.jpg` | Home gallery, McGill (large tile) |
| `gallery-7.jpg` | Home gallery, Travel |
| `gallery-8.jpg` | Home gallery, Volunteering |
| `kyma-1.jpg`, `kyma-2.jpg` | Work experience, Kyma |
| `auzaatar-1.jpg`, `auzaatar-2.jpg` | Work experience, Au Za'atar |
| `wstc-1.jpg` | Work experience, West Side Tennis Club |
| `enactus-1.jpg`, `enactus-2.jpg` | Leadership, Enactus McGill |
| `volunteering-1.jpg` | Volunteering, Enactus |
| `reach-1.jpg` | Volunteering, REACH Community Service Club |
| `deca-1.jpg` | Leadership, DECA |
| `kent-1.jpg` | Leadership, Kent School social media team |
| `yearbook-1.jpg` | Leadership, Kew-Forest yearbook |

To change captions, add more spots, or rename the gallery categories, edit `_source/build.py`
(look for `photo(`) and run `python3 _source/build.py`.

More spots on the Education page: `kewforest-1.jpg`, `yearbook-2.jpg`, `kent-2.jpg`, `kent-3.jpg`, `volleyball-1.jpg`, `deca-2.jpg`.
