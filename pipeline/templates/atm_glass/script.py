SAY = ["This little gold square can make a machine give you money.",
"And it doesn't even have a battery! Right now, your card is fast asleep.",
"So you push it in, tiny metal pins land on the gold, and... zap! The machine wakes it up.",
"Because that's not just gold. Under it sits a real little computer. And it has to prove your card is not a copy.",
"So it makes a secret code that only works once. Steal it, use it again, and nothing happens!",
"Now, your PIN. The keypad scrambles it right under your fingers. And if a thief breaks the keypad open? It wipes its own secrets!",
"The bank says yes. And inside a steel safe, the fun part starts.",
"Rubber cups suck up one note. Just one!",
"But notes love to stick together. So every note runs past a sensor that feels how thick it is.",
"Too thick? That's two notes! Straight into the reject box, and it tries again.",
"The good ones pile up, the little door opens, and there's your money!",
"Forget to take it? Many machines just swallow it again.",
"So, your card has no money inside. Only a really good secret."]
LINES = SAY
if __name__ == "__main__": print(" ".join(SAY)); print(sum(len(s.split()) for s in SAY))
