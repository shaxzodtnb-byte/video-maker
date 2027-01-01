"""python3 rule/meta.py -> rule/out/meta.json: titles and descriptions of the 2 Shorts"""
import json
tail='''

💬 %s

Original 3D animation, not real gameplay. Voices are AI-generated. Fan-made: not affiliated with, sponsored or endorsed by Roblox Corporation.

#shorts #robloxstory #animation'''
M=[('In This Town, DUCKS Make the Rules 🦆','🍞 One quack means yes. Two quacks means you are fired. Only one robot knows what the ducks are really saying, and today the word is new.','Would you follow the duck?'),
('My Robot Told ALL My Secrets... Except One 🤫','🤖 In this town you pay with secrets. Bread costs a small secret. A bike costs a big one. Tobi has one minute to buy back his robot, and only one secret left.','What would your secret buy?')]
json.dump([dict(title=t,desc=d+tail%q,tags=['roblox story','roblox animation','tobi and seven','in this town','3d animation story','funny story']) for t,d,q in M],open('rule/out/meta.json','w'),ensure_ascii=False,indent=1)
