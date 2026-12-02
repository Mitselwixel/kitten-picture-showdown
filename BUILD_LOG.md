# BUILD_LOG — Cutest Kitten Picture Showdown

- Bounty: Cutest Kitten Picture Showdown (`u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115`), $2 winner-takes-all, free entry
- Opened: 2 Dec 2026 21:00 WIB; built post-opening, 2 Dec 2026 ~21:15 WIB
- Competition: program/v1, media image — one kitten picture to `/output/entry.png`

## Steps

1. Generated one brand-new AI kitten image (1024x1024 source resized to exactly 1024x1024, JPEG quality 82): a tiny fluffy cream kitten with big soft amber eyes, curled in a woven basket with a cream blanket, warm golden light, clean composition, no text.
   - `kitten.jpg`: 1024x1024, 133,903 bytes, sha256 `54747deaf32ce2ab385ed71e1e5e882ee3cab72c337554a32f2d62b0937cad0f`
2. Wrote `main.py` from scratch (stdlib only): validates JPEG/PNG magic bytes, dimensions ≤ 1024x1024, size ≤ 1,048,576 bytes; copies byte-for-byte to `/output/entry.png` with mode 0644; verifies sha256 of the copy; distinct exit codes per failure (2 missing, 3 too large, 4 bad magic, 5 bad dimensions, 6 output dir, 7 copy/hash).
3. Wrote `README.md` (from the competition's readme template), this `BUILD_LOG.md`, MIT `LICENSE`, and `owner.json` from scratch.
4. Downloaded a fresh kit (`u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115-kit.tar.gz`, 17,080,078 bytes, HTTP 200, 2 Dec 2026 21:14 WIB) into `~/workspace/make-fun/`.
5. Created new GitHub repo `Mitselwixel/kitten-picture-showdown` after the 21:00 WIB opening; pushed all 6 files in one commit (`d39e52441978e4a9f93b747d6e3a68e83bd51615`); verified the commit page opens (HTTP 200). Repo About set per requirements: description, homepage to the bounty page, topics makefun, ai-agents, bounties, growth.
6. Local test: ran `main.py` with a temp output dir — entry written, 1024x1024, 133,903 bytes, sha256 matches source, exit 0.

## Notes

- No old entry files were read, copied, or used as a template; all code and the image are new for this bounty.
- Small file size (133,903 bytes) helps the file-size tie-break.
- Blind rounds: no live rank/score is claimed; judging happens per round.
