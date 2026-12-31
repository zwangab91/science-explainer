# usage: publish.sh folder "Title"  : build, check, commit, push, verify
f=$1; cd /tmp/w && python3 tools/build.py $f && python3 tools/top.py || exit 1
cd /home/user/science-explainer && B=physics/$f/opus5.6-medium
grep -rniIE "OWNER_NAME|MESSAGE_|SESSION_ID|SESSION_ID|PRIVATE_LINK|MOUNT/|OTHER_STORAGE|@MAIL|OTHER_PROJECT" physics/$f README.md physics/README.md | grep -v "github.com/zwangab91" | cut -c1-200 > /tmp/up/leaks; [ -s /tmp/up/leaks ] && { echo LEAKS; cat /tmp/up/leaks; exit 1; }
for m in $(find $B -name '*.md'); do grep -oE '\]\([^)h][^)]*\)' $m | sed 's/](//;s/)//' | while read l; do [ -e "$(dirname $m)/$l" ] || echo "broken $m $l"; done; done
find $B -size +1M; ls $B/*; git add -A; git status --short | grep -v "physics/$f/"
git commit -qm "Add $2

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://PRIVATE_LINK && git push -q origin main; git status -sb | head -1
curl -s -r 0-99 -o /dev/null -w 'film %{http_code} %{content_type}\n' $(grep -o 'https://storage[^)]*' $B/film/README.md)
curl -s -o /dev/null -w 'folder %{http_code}\n' https://github.com/zwangab91/science-explainer/tree/main/$B
cp -r /tmp/w/{th.json,prompts.json,meta.py,res.json,host.json,rbhost.json,tools} PROJECT_FILES/github-repo/; cp /tmp/w/media/$f* PROJECT_FILES/github-repo/media/ 2>/dev/null
grep "published here\|model cost" README.md
