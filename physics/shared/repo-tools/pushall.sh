# usage: pushall.sh "message" : checks the whole repo for private details and broken links, commits, pushes, saves the tools
cd /home/user/science-explainer || exit 1
grep -rniIE "OWNER_NAME|MESSAGE_|SESSION_ID|SESSION_ID|PRIVATE_LINK|MOUNT/|OTHER_STORAGE|@MAIL|OTHER_PROJECT" --exclude-dir=.git . | grep -v "github.com/zwangab91\|zwangab91/science-explainer\|githubusercontent.com/zwangab91" | grep -v "Copyright.*amkryukov@MAIL" | cut -c1-200 > /tmp/up/leaks; [ -s /tmp/up/leaks ] && { echo LEAKS; cat /tmp/up/leaks; exit 1; }
find . -name '*.md' -not -path './.git/*' | while read m; do grep -oE '\]\([^)h#][^)]*\)' "$m" | sed 's/](//;s/)//;s/#.*//' | while read l; do [ -e "$(dirname "$m")/$l" ] || echo "broken $m $l"; done; done
find . -size +1M -not -path './.git/*'
git add -A; git diff --cached --quiet && { echo nothing new; exit 0; }
git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://PRIVATE_LINK && git push -q origin main; git status -sb | head -1; git log --stat -1 --format=%h | tail -1
cp -r /tmp/w/{th.json,prompts.json,meta.py,notes.py,res.json,host.json,rbhost.json,rbextra.json,tested.json,clean.json,prepare-ubuntu.sh,tools} PROJECT_FILES/github-repo/
