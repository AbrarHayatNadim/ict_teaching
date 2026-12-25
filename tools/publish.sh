#!/bin/bash
# usage: tools/publish.sh <src/xxx.py> "<commit message>"
set -e
SRC=$1; MSG=$2
REPO=/home/claude/ict_teaching; SITE=/home/claude/abrarhayatnadim.github.io
cd $REPO
read SLUG DIR TITLE < <(python3 -c "import runpy;c=runpy.run_path('$SRC')['CH'];print(c['slug'],c['repo'],c['title'])")
python3 tools/build_page.py $SRC $SITE/teaching
mkdir -p $DIR
python3 tools/page_to_md.py $SITE/teaching/$SLUG/index.html $DIR
node tools/videos_to_md.js $SITE/teaching/$SLUG/videos.js $DIR/videos.md "$TITLE"
git add -A && git -c user.name="Abrar Hayat Nadim" -c user.email="abrarnadim247@gmail.com" commit -qm "$MSG" && git push -q origin main 2>&1 | grep -v "^remote:" || true
echo "repo: $(git log --oneline -1)"
cd $SITE && git add teaching && git -c user.name="Abrar Hayat Nadim" -c user.email="abrarnadim247@gmail.com" commit -qm "Teaching: $MSG" && git fetch -q --depth=50 origin main && git rebase -q FETCH_HEAD && git -c push.negotiate=true push -q origin HEAD:main 2>&1 | grep -v "^remote:\|negotiat\|acknowledg" || true
echo "site: $(git log --oneline -1) remote $(git ls-remote origin main | cut -c1-7)"
