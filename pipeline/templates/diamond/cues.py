# the press
HIT = WD(0, "not", 1, 0.9); XX = WD(0, "coal", 1, 1.6)
put(whir(1.15, 60, 95, 0.4), 0.02, 0.34); put(creak(0.9), 0.15, 0.16); put(squeak(), 0.35, 0.24); put(squeak(), 0.75, 0.30); put(thud(), HIT - 0.02, 0.85); put(gravel(), HIT, 0.50); put(gravel(), HIT + 0.12, 0.34); put(boom(0.9), HIT - 0.01, 0.42); put(hiss(0.7), HIT + 0.40, 0.24); put(clank(), XX - 0.02, 0.34); put(buzz(0.26, 140), XX + 0.02, 0.20)
# dead plants
put(birds(0.5), E("swamp") + 0.02, 0.14); put(creak(0.7), E("swamp") + 0.42, 0.26); put(thud(), E("swamp") + 0.94, 0.40); put(rumble(0.6), E("swamp") + 0.50, 0.30); put(pop_(), E("swamp") + 0.92, 0.40); put(squeak(), E("swamp") + 1.05, 0.26)
# the old crystal and the first plant
for k in range(3): put(creak(0.7), E("old") + 0.25 + 1.25 * k, 0.13)
put(pop_(), E("old") + L_("old", 1, "diamonds", 1, 0.5), 0.26); PL = E("old") + L_("old", 1, "plant", 1, 2.0) - 0.30; put(pop_(), PL + 0.06, 0.50); put(slide(0.32, up=True), PL, 0.20); put(squeak(), PL + 0.34, 0.26); put(ding(1568), PL + 0.48, 0.18)
# the cake
for k in range(10): put(click(), E("cake") + 0.12 + 0.05 * k, 0.24)
put(crackle(2.2), E("cake") + 0.4, 0.30); BL = E("cake") + L_("cake", 2, "billion", 1, 1.1); steps(BL - 0.15, BL + 0.2, 0.09, 0.22); put(hiss(1.0), BL + 0.36, 0.52)
# straight down
GO = E("dive") + L_("dive", 3, "go", 1, 1.6)
for q_ in (GO - 1.55, GO - 1.05, GO - 0.52): put(tone(880, 0.12) * env(int(0.12 * SR), 0.004, 0.05), q_, 0.20)
put(tone(1320, 0.30) * env(int(0.30 * SR), 0.004, 0.12), GO, 0.20); put(whir(1.5, 90, 170, 0.4), GO + 0.1, 0.30); put(gravel(), GO + 0.42, 0.40); put(rumble(1.4), GO + 0.3, 0.30)
CO = E("dive") + L_("dive", 3, "coal", 1, 3.0); [put(squeak(), CO + 0.02 + 0.13 * k, 0.22) for k in range(3)]; MI = E("dive") + L_("dive", 3, "mine", 1, 4.6); put(clank(), MI - 0.25, 0.22); put(bell(0.4), MI - 0.10, 0.10); KE = E("dive") + L_("dive", 3, "keep", 1, 5.3); put(whir(2.3, 110, 420, 0.4), KE + 0.05, 0.26); put(gust(2.0), KE + 0.2, 0.30); put(thud(), E("dive") + L_("dive", 3, "kilometres", 1, 7.3) + 0.12, 0.55)
# hot
put(crackle(2.2), E("mantle") + 0.1, 0.30); put(magma(2.2), E("mantle"), 0.22); put(kettle_w(0.8), E("mantle") + L_("mantle", 4, "hot", 1, 1.3) - 0.1, 0.12)
# forty five oceans
SQ = E("squeeze") + L_("squeeze", 4, "squeeze", 1, 0.3)
for k in range(45): put(pop_() if k % 3 else click(), SQ + 0.26 + 0.047 * k, 0.24 + 0.004 * k); put(thud(), SQ + 0.26 + 0.047 * k, 0.10) if k % 5 == 4 else None
put(creak(1.2), SQ + 1.0, 0.30); put(bubbles_fx(1.2), SQ + 2.4, 0.20); put(creak(0.7), SQ + 2.7, 0.22)
# the lock
LK = E("lattice") + L_("lattice", 5, "locks", 1, 1.0); put(rumble(0.95), LK - 0.95, 0.34); put(clank(), LK, 0.44); put(thud(), LK, 0.38); put(ding(2093), LK + 0.04, 0.26); DI = E("lattice") + L_("lattice", 5, "diamond", 1, 2.3); [put(ding(f_), DI + 0.07 * k, 0.15) for k, f_ in enumerate((1568, 1976, 2349, 3136))]
put(pop_(), E("pencil") + 0.06, 0.40); PE = E("pencil") + L_("pencil", 5, "pencil", 1, 1.4) - 0.12; put(pop_(), PE - 0.04, 0.42); put(boing(0.4), PE, 0.22); [put(scrub(0.13), E("pencil") + 0.35 + 0.17 * k, 0.16) for k in range(4)]
# the wait
for k in range(18): put(tick(), E("wait") + 0.10 + 0.27 * k, 0.36)
for w_, n_ in (("billion", 1), ("two", 1), ("three", 1)): put(pop_(), E("wait") + L_("wait", 6, w_, n_, 2.5), 0.44); put(boing(0.4), E("wait") + L_("wait", 6, w_, n_, 2.5) + 0.02, 0.16)
put(snore(1.0), E("wait") + L_("wait", 6, "three", 1, 4.2) + 0.30, 0.26)
# the crack, the fizz, the ride
CR = E("fizz") + L_("fizz", 7, "crack", 1, 0.7) - 0.10; put(gravel(), CR, 0.70); put(creak(0.6), CR, 0.44); put(thud(), CR + 0.42, 0.44); put(squeak(), CR + 0.16, 0.30); FI = E("fizz") + L_("fizz", 7, "fizzy", 1, 2.4); put(fizz(1.6), FI - 0.35, 0.52); put(bubbles_fx(1.5), FI - 0.3, 0.34); SH = E("fizz") + L_("fizz", 7, "shoots", 1, 3.4) - 0.04; put(boom(1.2), SH, 0.62); put(gust(2.6), SH + 0.05, 0.40); put(fizz(2.7), SH, 0.34); put(magma(2.7), SH, 0.24)
GR = E("fizz") + L_("fizz", 7, "grabs", 1, 4.3)
for k in range(3): put(pop_(), GR + 0.06 + 0.52 * k, 0.56); put(slide(0.28, up=True), GR + 0.04 + 0.52 * k, 0.24)
# the race
put(engine(3.0, 58), E("race") + 0.02, 0.34); put(gust(2.6), E("race") + 0.1, 0.24); put(fizz(3.0), E("race") + 0.05, 0.22); put(ding(1760), E("race") + L_("race", 8, "car", 1, 1.4) - 0.12, 0.14)
put(slide(0.7), E("slow") + 0.05, 0.24); put(creak(0.8), E("slow") + 0.6, 0.20); PC = E("slow") + L_("slow", 8, "pencil", 1, 1.3); put(pop_(), PC, 0.62); put(warble(0.6), PC + 0.02, 0.20); put(tone(262, 0.26) * env(int(0.26 * SR), 0.01, 0.12), PC + 0.55, 0.12); put(tone(208, 0.34) * env(int(0.34 * SR), 0.01, 0.16), PC + 0.80, 0.12)
# nobody saw it
BW = E("boom") + L_("boom", 9, "blows", 1, 0.5); put(rumble(0.5), BW - 0.46, 0.50); put(boom(2.0), BW, 0.80); put(gravel(), BW + 0.05, 0.60); put(gravel(), BW + 0.25, 0.44); put(magma(4.2), BW + 0.1, 0.34); put(roar(0.9, 118, 0.6), E("seats") + 0.35, 0.22)
for k in range(7): put(click(), E("seats") + 0.5 + 0.31 * k, 0.24)
HU = E("seats") + L_("seats", 9, "human", 1, 1.4) - 0.28; put(pop_(), HU + 0.02, 0.50); put(cricket(0.4), HU + 0.75, 0.30); put(cricket(0.4), HU + 1.30, 0.30)
# the carrot
put(slide(0.32, up=True), E("carrot") + 0.02, 0.26); put(boing(0.4), E("carrot") + 0.2, 0.26); put(squeak(), E("carrot") + 0.7, 0.22); BU = E("carrot") + L_("carrot", 10, "blue", 1, 1.8) - 0.10; put(scrape(0.5), BU, 0.40); put(gravel(), BU + 0.1, 0.44); [put(ding(f_), BU + 0.36 + 0.09 * k, 0.12) for k, f_ in enumerate((2093, 2637, 3136))]
for k in range(8): put(clink(), E("pit") + 0.22 + 0.40 * k, 0.22); put(gravel(), E("pit") + 0.26 + 0.40 * k, 0.18)
# the scales
RK = E("scales") + L_("scales", 10, "million", 1, 0.9) - 0.20; put(slide(0.24), RK, 0.24); put(thud(), RK + 0.24, 0.48); put(gravel(), RK + 0.26, 0.40); put(boom(0.9), RK + 0.24, 0.20); put(creak(0.9), RK + 0.34, 0.24); put(gust(0.7), E("scales") + L_("scales", 10, "less", 1, 2.6) - 0.10, 0.20); [put(ding(f_), E("scales") + L_("scales", 10, "diamonds", 1, 3.5) - 0.12 + 0.08 * k, 0.16) for k, f_ in enumerate((1568, 2093, 2637, 3136))]
# not forever
put(hum(1.0, 100), E("forever") + 0.02, 0.24); NT = E("forever") + L_("forever", 11, "not", 1, 1.0) - 0.04; put(zap(), NT, 0.80); put(clank(), NT + 0.05, 0.40); put(zap(), NT + 0.30, 0.44); put(creak(0.6), NT + 0.35, 0.30); put(zap(), NT + 0.80, 0.30)
for k in range(20): put(tick(), E("slowly") + 0.10 + 0.255 * k, 0.26)
TU = E("slowly") + L_("slowly", 11, "turning", 1, 3.4); put(scrape(1.3), TU, 0.22); [put(gravel(), TU + 0.2 + 0.34 * k, 0.16) for k in range(4)]
SW = E("bones") + L_("bones", 11, "not", 3, 1.4) - 0.06; put(ding(1568), E("bones") + 0.25, 0.14); put(pop_(), SW, 0.50); put(gust(0.5), SW, 0.40); [put(clink(), SW + 0.18 + 0.08 * k, 0.24) for k in range(5)]; put(creak(0.7), SW + 0.6, 0.20); put(ding(2349), SW + 0.95, 0.16)
# tell them
put(crowd(2.4, 0.3), E("tell") + 0.02, 0.24); put(pop_(), E("tell") + L_("tell", 12, "diamond", 1, 1.4) - 0.06, 0.40); put(buzz(0.24, 140), E("tell") + L_("tell", 12, "coal", 1, 2.7) - 0.24, 0.16); steps(E("tell") + L_("tell", 12, "coal", 1, 2.7) - 0.34, E("again") - 0.05, 0.12, 0.22)
put(whir(2.2, 95, 60, 0.4), E("again") + 0.05, 0.32); put(creak(0.9), E("again") + 0.6, 0.20); put(squeak(), E("again") + 0.9, 0.22); put(squeak(), E("again") + 1.6, 0.26)
