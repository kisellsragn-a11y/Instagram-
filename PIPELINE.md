# Instagram content pipeline — @whatawaste49

GitHub is the central content warehouse, not merely a backup.

## Read before creating
- README.md
- brand/content-style.md
- calendar/posting-plan.md
- Existing posts in content/ (avoid repetition)

## Creative direction
Architecture and visual design · mathematics and patterns · the human mind ·
randomness and unexpected connections · interesting observations about everyday life.
Original ideas, strong visual storytelling, intellectual curiosity.
Avoid generic motivational posts, lazy slogan graphics, repetitive AI imagery.

## Production
Each post: research an original concept, create visuals, write caption + hashtags,
cover image where appropriate, record concept/media/caption/metadata.
Structure: content/drafts/post-XXX/ with caption.md, post.json, image-01.jpg (or video), cover.jpg when needed.

## Approval
Never publish automatically. Move completed work to content/ready-to-post/post-XXX/,
present visual + caption + format, wait for explicit approval.

## Publishing
Only after approval, only if the Instagram integration supports the format.
After Instagram confirms success: record URL + date/time, move/copy package to
content/published/, update calendar/posting-plan.md. Never mark published without confirmation.

## GitHub discipline
Commit every completed package. Consistent filenames. Never overwrite existing posts.
Do not delete historical content. Drafts separate from approved content.
Report GitHub permission/integration failures honestly.
Note: the Muse GitHub connector pushes UTF-8 files; binary JPGs are kept locally for
posting and committed as SVG source versions until a binary-capable route is available.
