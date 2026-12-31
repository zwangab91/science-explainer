import json
S=[
('h1',2.0,"You take a routine test for a rare disease. You feel fine. You've almost forgotten about it. And then, a second line. Positive."),
('h2',.5,"The test is ninety-nine percent accurate. So what are the chances that you're really sick?"),
('h3',.7,"Most people say ninety-nine percent. The answer can be nine."),
('d1',5.2,"If that sounds wrong, you're in good company. In nineteen seventy-eight, researchers gave a puzzle like this to sixty doctors and medical students at Harvard's hospitals. The most common answer was ninety-five percent. The right answer was two. Only eleven of the sixty got it."),
('a1',.9,"To see what's going on, stop thinking about percentages, and think about people. Here are ten thousand of them."),
('a2',1.2,"Say one in a thousand has the disease. That's ten people in this whole crowd. Here they are. But nobody can see that. Not even them."),
('a3',1.2,"So we test everyone. Ninety-nine percent accurate means it catches ninety-nine out of a hundred sick people, and it clears ninety-nine out of a hundred healthy ones."),
('a4',1.8,"The lanterns that light up are the positive tests. That's a lot more than ten."),
('a5',1.4,"Let's ask everyone with a lit lantern to step forward. A hundred and ten people. From the outside, they all look the same. And one of them is you."),
('a6',1.6,"Now, the truth. The ten sick people are here. The test found them. The other hundred are perfectly healthy. So your chance of being sick is ten in a hundred and ten. About nine percent."),
('b1',1.6,"The test didn't break. It was wrong about one healthy person in a hundred, just as promised. But nearly everyone here is healthy. And one percent of a huge crowd is more people than all of the sick put together."),
('b2',1.3,"The trap is that two different questions sound the same. If I'm sick, will the test say so? Ninety-nine percent. If the test says so, am I sick? Nine percent."),
('c1',1.2,"Think of a smoke alarm. If it's working, a real fire should set it off. But when it goes off, it's usually just somebody cooking. Not because the alarm is bad. Because cooking is common, and fires are rare."),
('e1',1.3,"So is the test useless? Not at all. Before it, you were one person in a thousand. Now you're one in eleven. Your risk just went up ninety times. And if your lantern had stayed dark? One in a hundred thousand."),
('e2',1.1,"That is Bayes' rule. Start with how likely something was before. Then let the new evidence move you from there. Don't jump straight to the end."),
('f1',1.5,"And you can move again. Give these hundred and ten people a second, different kind of test, just as accurate. The sick light up again. But of the hundred healthy people, only about one does. Now a positive means ninety-one percent."),
('f2',1.5,"But what if you went to the doctor because you had symptoms? Then you were never a random face in the crowd. Suppose one in ten people with your symptoms has the disease. Now the crowd looks like this. Same test, same positive result. But this time, it's right ninety-two percent of the time."),
('g1',1.5,"This happens in real life. In a study of American breast screening, out of every thousand mammograms, about a hundred and sixteen led to a call back. About five of those turned out to be cancer. Those five are why it's worth going back. The other hundred and eleven are why you shouldn't panic."),
('z1',1.6,"So the next time an alarm goes off, ask two questions. How often is it right? And how rare is the thing it's looking for?"),
('z2',.9,"Because when something is rare enough, even a very good test will mostly find people who don't have it."),
]
json.dump(S,open('script.json','w'));print(sum(len(s[2].split()) for s in S))
