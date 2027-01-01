# (line, the picture it belongs to: from second, to second)
V = [("What really happens when you press this button?", 0, 3.8),
("A signal races down a wire, straight to the car's computer.", 3.8, 7.1),
("It checks three things. Fan running? Pressure okay? No ice? Go!", 7.1, 11.45),
("The engine speeds up a little, to get ready.", 11.45, 13.9),
("A tiny relay clicks, and a magnet grabs the spinning wheel. Snap! Now the compressor turns!", 13.9, 20.2),
("Inside, a tilted disc wobbles and pushes little pistons. They squeeze the gas so hard, it gets really hot!", 20.2, 27.3),
("That hot gas runs to the front of the car. A fan blows the heat away, and the gas turns into liquid!", 27.3, 34.9),
("Next, these little beads soak up water and catch dirt.", 34.9, 38.7),
("And a sensor watches the pressure.", 38.7, 40.9),
("Then, one tiny opening! The liquid sprays through, and suddenly, it's freezing cold!", 40.9, 46.4),
("Now it boils. Yes, boils, while it's cold! And that soaks up the heat.", 46.4, 51.8),
("A blower pulls in warm air, through a filter, past the cold fins, and out comes cold air!", 51.8, 57.8),
("Water from the air drips out under your car. Don't worry, that's normal!", 57.8, 62.2),
("Before the fins freeze, clutch off! Then, on again!", 62.2, 66.0),
("A flap mixes in warm air. And little doors send it to the window, your face, or your feet.", 66.0, 71.45),
("Recirculation? It just cools the same cool air again.", 71.45, 75.3),
("And in some cars, even the seats do it! Cold air comes up from below, through tiny little holes.", 75.3, 82.9),
("Then the gas goes home, and the oil rides along.", 82.9, 86.2),
("And all of this happens together. Round and round, the whole time your AC is on!", 86.2, 94.4),
("So your car never made cold. It just moved the heat outside!", 94.4, 98.7),
("Press again. Light off! The clutch lets go, the fan slows down, and, one last drop.", 98.7, 105.2)]
LINES = [v[0] for v in V]
if __name__ == "__main__": print(" <short pause> ".join(LINES))
