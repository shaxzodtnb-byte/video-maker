"""python3 dumb/vmeta.py -> dumb/out/vmeta.json, titles and descriptions of the 3 Shorts"""
import json
tail='''

🎬 Full story: https://youtu.be/8xKwQFzdwEg
💬 %s

Original 3D animation, not real gameplay. Voices are AI-generated. Fan-made: not affiliated with, sponsored or endorsed by Roblox Corporation.

#shorts #robloxstory #animation'''
M=[('I Scored 100... and the Whole Town Stopped Smiling 😨','🐟 In this town the baker wears bread and 2 + 2 is fish. Then Tobi gets one answer right.','What is 2 + 2?'),
('They Warned Me for 2 Years... I Fixed Their Spelling 🤦','🥖 Everybody here climbs in through the window and wears bread. Tobi thinks they are dumb. They were trying to save him.','Which clue did you catch first?'),
('My Robot Cannot Lie... Until This Question 🐟','🤖 The mind-reading tower asks one question. The mayor does not know the answer, so he asks the only one who never lies.','What would you answer?'),
('Our Plan Was Perfect... Then 9 Ducks Ate It 🦆','🍞 A hat made of bread, a trail of crumbs, a whole town ready to follow. Nobody thought about the ducks.','What would you use instead of bread?'),
('The Door Says PULL... He Never Learned 🚪','🎩 Mayor Goldwin says he invents everything by himself. He cannot even open a door.','Have you ever pushed a PULL door?'),
('My Sister Sent 24 Postcards... I Missed the Clue 🐟','💌 School is great, and one little fish in the corner. Two years later, Tobi learns what the fish means.','When did you understand the fish?')]
tags=['roblox story','roblox animation','tobi and seven','in this town','3d animation story','funny story']
json.dump([dict(title=t,desc=d+tail%q,tags=tags) for t,d,q in M],open('dumb/out/vmeta.json','w'),ensure_ascii=False,indent=1);print([len(t) for t,_,_ in M])
