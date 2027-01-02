"""python3 rule/meta.py -> rule/out/meta.json: titles and descriptions by episode"""
import json
tail='''

💬 %s

Original 3D animation, not real gameplay. Voices are AI-generated. Fan-made: not affiliated with, sponsored or endorsed by Roblox Corporation.

#shorts #robloxstory #animation'''
M={1:('In This Town, DUCKS Make the Rules 🦆','🍞 One quack means yes. Two quacks means you are fired. Only one robot knows what the ducks are really saying, and today the word is new.','Would you follow the duck?'),
2:('My Robot Told ALL My Secrets... Except One 🤫','🤖 In this town you pay with secrets. Bread costs a small secret. A bike costs a big one. Tobi has one minute to buy back his robot, and only one secret left.','What would your secret buy?'),
3:('Our Sun Is a BALLOON... and I Let Go 🎈','☀️ If somebody lets go of the string, it is night forever. Today it is Tobi\'s turn to hold the sun. Then his best friend slips.','The sun or your best friend: who do you hold?'),
4:('Jokes Are ILLEGAL Because a GIANT Sleeps Under Us 🤫','🍌 If the giant laughs, every house falls down. So nobody is funny here. But one robot knows one joke, and tonight the ground is shaking.','Knock, knock. Who is there?')}
json.dump({k:dict(title=t,desc=d+tail%q,tags=['roblox story','roblox animation','tobi and seven','in this town','3d animation story','funny story']) for k,(t,d,q) in M.items()},open('rule/out/meta.json','w'),ensure_ascii=False,indent=1)
