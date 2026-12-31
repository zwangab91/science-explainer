import json
S=[
("h1",1.6,"In 1797, in a garden near London, a man shut a wooden arm inside a dark little building."),
("h2",.45,"Then he stayed outside, put his eye to a telescope, and weighed the planet."),
("a1",5.2,"How would you even try? A scale tells you how hard the Earth pulls on something. But put the Earth itself on the scale, and there is no bigger planet underneath to pull it down. The needle sits at zero."),
("a2",.6,"Isaac Newton had left a clue, though. Gravity isn't something only planets do. Everything pulls on everything. The teapot pulls on the chair. The chair pulls on the lamp. And you pull on all of them, far too gently to notice."),
("a3",.7,"So here's the plan. Take one small ball of lead. The Earth pulls it down. Now put a big ball of lead beside it. That pulls it too, sideways."),
("a4",.4,"And the big ball, you can weigh. So if you could compare those two pulls, you could work out the Earth."),
("b1",.7,"There's a catch. The big ball weighs as much as two people. But its pull on the little one is about the weight of a single grain of fine sand."),
("b2",.5,"Newton thought it was hopeless. Even a whole mountain, he reckoned, would pull too weakly to notice."),
("c1",.8,"But a clergyman named John Michell saw a way. And when he died, his machine came to Henry Cavendish, who was shy, rich, and fantastically careful."),
("c2",.5,"Hang a six foot wooden arm from one thin wire, with a small lead ball at each end. The two balls balance, so the Earth's pull can't turn it. All that holds the arm in place now is the stiffness of the wire. And a long, thin wire twists at the slightest touch."),
("c3",.5,"Now bring in two big balls, on opposite sides. Each one tugs on its little neighbor, and both tugs turn the arm the same way."),
("d1",.7,"It was so delicate that the faintest warm draft could spoil it. So Cavendish closed the arm in a box, shut the room, and ran everything from outside. A rope to swing the big balls. A lamp to light a tiny ruler. And a telescope, through the wall."),
("d2",.6,"He pulls the rope. The big balls swing in. And in the telescope, the arm begins to move."),
("d3",1.2,"Slowly. Each swing takes seven minutes. But the middle of the swing has shifted. Then he moves the big balls to the other side, and it shifts back the other way."),
("d4",.6,"It's only about eight millimeters, from one side to the other. But that is lead, pulling on lead."),
("d5",.5,"The walls pull on the arm too, of course. But the walls stay put. Only the big balls move, so any change must come from them."),
("e1",.8,"So how strong is that pull? The slow swing gives it away. A stiff wire would snap the arm straight back. This one takes seven minutes, so it must be incredibly weak. Work out how weak, and you know the force that twisted it."),
("e2",.5,"The answer: if the big ball's pull is one grain of sand, the Earth's pull is a whole mug of it. 47 million times stronger."),
("e3",.7,"So is the Earth just 47 million big balls? No, because the big ball has an unfair advantage. It's right there, 22 centimeters away. The Earth pulls as if all of it were gathered at its center, more than 6000 kilometers down. That's 28 million times farther."),
("e4",.5,"And distance hurts twice over. Go twice as far, and the pull drops to a quarter. Go 28 million times as far, and it drops by 28 million, times 28 million."),
("e5",.5,"To win by that much, from that far away, the Earth must be colossal. Multiply it all together, and you get about 6 million billion billion kilograms."),
("f1",.8,"Cavendish gave his answer another way. The Earth is about five and a half times heavier than a ball of water the same size. Today's best measurements agree with him to about one percent."),
("f2",.5,"And that number held a surprise. Ordinary rock is less than three times as heavy as water. So something much heavier must be hiding down below. Without digging a hole, he had felt the weight of the Earth's iron core."),
("f3",.5,"It was a master key, too. Weigh the Earth, and the same law gives you the Moon, the Sun, and Jupiter."),
("z1",.9,"So how do you weigh a planet in a shed? You hold a tug of war over one little ball. On one side, the Earth. On the other, a lump of lead you can weigh."),
("z2",.5,"And then you wait, very quietly, in the dark, to see who's winning, and by how much."),
]
P={"In 1797":"In seventeen ninety-seven"," 47 million":" forty-seven million","47 million times":"Forty-seven million times"," 22 cent":" twenty-two cent"," 6000 ":" six thousand "," 28 million":" twenty-eight million"," 6 million":" six million"}
json.dump(S,open('script.json','w'));json.dump(P,open('say.json','w'))
print(sum(len(s[2].split()) for s in S))
