# narration: [id, pause before (s), text]
import json
S=[
["h1",0.9,"Twenty-four metronomes, all set to the same speed, and all started at random."],
["h2",5.2,"What a racket. Now wait. Nobody is going to touch them."],
["h3",9.5,"Half a minute later, one beat."],
["h4",2.6,"There are no wires. No magnets. No leader. So why do metronomes fall into step?"],
["a1",0.9,"Here's a clue. Take away the cans under the board, and start again."],
["a2",1.6,"Ten minutes later, still a racket. So the secret isn't only in the metronomes. It's in the board."],
["b1",0.9,"Look inside one. Below the pivot hides a heavy weight. The rod you normally see is just its other end."],
["b2",0.7,"Now watch the board. When the weight swings right, the board rolls left. When it swings left, the board rolls right."],
["b3",0.7,"So put a second metronome on the same board, and it feels every shove from the first. And the first feels every shove from the second. They're talking, through the floor."],
["c1",0.9,"Say one of them is a little ahead. The way the timing works out, the moving board pushes the one in front along, and its swing grows. It holds the one behind back, and its swing shrinks."],
["c2",0.8,"And here is the key. A big swing takes longer than a small one."],
["c3",3.4,"It's only a few percent. But look at what it does. The one in front has the bigger swing, so it runs slow. The one behind has the smaller swing, so it runs fast. And the gap closes."],
["c4",1.6,"Once they're in step, the board pushes them both the same way at the same time. Neither one gains on the other."],
["d1",0.9,"With twenty-four of them, the effect grows like a snowball. At first the shoves come at random, and mostly cancel. The board just shivers."],
["d2",0.4,"Then a few happen to line up. The board starts to move with them, and that pulls in a few more, which moves the board more. Until the whole crowd is pulling on every straggler."],
["d3",0.8,"There are limits. Set one metronome much faster than the rest, and it never joins in."],
["e1",1.0,"The first person known to notice this was Christiaan Huygens, in sixteen sixty-five. Stuck in his room for a few days, he was watching two pendulum clocks that hung side by side."],
["e2",0.5,"However he started them, within half an hour they were swinging in perfect time. But in opposite directions. He called it an odd kind of sympathy."],
["e3",0.7,"Why opposite? He had built his clocks so that big swings and small swings take the same time, so our trick is gone. Something else decides."],
["e4",0.4,"Swinging together would rock the heavy frame that holds them, and that drains their energy. Swinging opposite, the two shoves cancel. The frame stays still, and almost nothing is wasted."],
["f1",1.1,"And you don't even need a board. In a swamp forest in South Carolina, for a few weeks each spring, fireflies flash in unison. What they share isn't a floor. It's light."],
["f2",0.8,"Scientists took them one at a time into a dark tent, and showed them a blinking light. When it blinked just before the firefly was due, the firefly hurried. When it blinked just after, the firefly waited a little longer."],
["f3",0.8,"Now give that one rule to a thousand simulated fireflies, each seeing only a few of its neighbors, and let them go."],
["g1",9.0,"Something like this is happening in your chest. Each heartbeat starts in a cluster of about ten thousand cells. Many can beat on their own. But they nudge their neighbors, and so they beat as one."],
["z1",1.0,"So, why do things fall into step? It takes two ingredients. Things that each keep their own beat. And something that lets each one feel the others."],
["z2",0.8,"No leader. No plan. Just a lot of tiny nudges, adding up."]]
json.dump(S,open('script.json','w'),indent=0);json.dump({},open('say.json','w')) if 0 else None
print(sum(len(s[2].split()) for s in S))
