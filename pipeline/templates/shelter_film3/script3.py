SAY = ["It's night. The power goes out. And the hole for your bunker is filling up with water.",
"This is what really goes wrong when you build a modern bunker. Eight problems. And how they get fixed.",
"Problem one, the water. The pump had no power. So now, wells around the hole pull the water down, before it can get in. Two pumps, one sensor, and a battery for the night.",
"Problem two. This wall looks perfect. But an ultrasound scan can look inside. And there were holes in it.",
"So a robot cuts out the bad part with nothing but water. The steel stays. And they fill it again.",
"Problem three. The walls are sweating. New concrete gives off water, and down here it has nowhere to go. So they add insulation, fresh air, and a machine that pulls the water out of the air.",
"Problem four. No phone, no internet, no GPS. The soil eats the signal. So the antenna goes outside, and one cable comes down.",
"But that's problem five. Every cable needs a hole. And every hole can leak.",
"So each cable gets a tight rubber seal. And to find the last leak, they play a sound you can't hear. Then a camera shows where it gets out.",
"Problem six. The batteries. If one fails, it can fill the room with gas. And that gas can explode.",
"So they get their own room. A fireproof door, a gas sensor, and a fan that blows it all outside.",
"Problem seven. A nuclear blast high in the sky sends out a pulse that can kill electronics far away.",
"So this room gets a skin of steel. Every gap is closed. Even the air comes in through a metal honeycomb.",
"Problem eight. You close the door, and you breathe. The CO2 goes up. First, you get a headache. Then it gets worse.",
"So a sensor calls for fresh air, through the filters. And if the power dies? There's still the hand pump.",
"Now, the real test. A storm. And no power.",
"The battery wakes up. The pumps start. The air starts. And the floor stays dry.",
"Eight problems. Which one would have got you?"]
LINES = SAY
if __name__ == "__main__":
    print(" ".join("<breath> " * (i in (2, 3, 5, 6, 7, 9, 11, 13, 15, 17)) + s for i, s in enumerate(SAY))); print(sum(len(s.split()) for s in SAY))
