# the plate and the hole
put(gust(2.2), 0.05, 0.22); put(clink(), 0.10, 0.34); put(tick(), 0.30, 0.30); DN = WD(0, "dinner", 1, 2.9) - 0.16; put(clink(), DN + 0.12, 0.44); put(clink(), DN + 0.20, 0.36); FALL = E("lid") - 0.62; put(slide(0.24), FALL, 0.24); put(clank(), FALL + 0.26, 0.50); put(thud(), FALL + 0.26, 0.44)
# the lid and the fall
for k in range(4): put(scrub(0.22), E("lid") + 0.12 + 0.19 * k, 0.42)
put(gust(2.4), E("lid") + 0.7, 0.24); put(creak(0.9), E("lid") + 1.7, 0.16); put(pop_(), E("lid") + L_("lid", 1, "far", 1, 2.3) - 0.08, 0.44); put(ding(1318), E("lid") + L_("lid", 1, "far", 1, 2.3) + 0.36, 0.22)
PG = E("plunge"); KM = L_("plunge", 1, "kilometres", 1, 1.8); put(slide(1.9), PG + 0.05, 0.22); put(gust(2.2), PG + 0.05, 0.50); put(rumble(1.9), PG + 0.1, 0.34); [put(tick(), PG + 0.1 + 0.075 * k, 0.22) for k in range(26)]; LD = PG + min(E("everest") - PG - 0.35, KM + 0.55); put(clank(), LD, 0.40); put(thud(), LD, 0.60); put(clink(), LD + 0.16, 0.24)
# everest
EVS = E("everest"); put(slide(0.8), EVS + 0.62, 0.26); put(gust(0.8), EVS + 0.6, 0.34); put(boom(1.2), EVS + 1.40, 0.48); put(gravel(), EVS + 1.42, 0.50); put(gravel(), EVS + 1.66, 0.36); put(ding(1568), EVS + L_("everest", 2, "three", 1, 3.2) - 0.08, 0.20); put(tick(), EVS + L_("everest", 2, "three", 1, 3.2) + 0.06, 0.3)
# 1970
put(slide(0.5, up=True), E("soviet") + 0.05, 0.22); put(thud(), E("soviet") + 0.42, 0.40); [put(clink(), E("soviet") + 0.62 + 0.24 * k, 0.16) for k in range(4)]; put(pop_(), E("soviet") + L_("soviet", 3, "1970", 1, 1.6) - 0.08, 0.50); put(crowd(0.8), E("soviet") + 0.7, 0.16)
OI = E("curious") + L_("curious", 3, "oil", 1, 0.5); put(buzz(0.24, 140), OI - 0.04, 0.24); put(clank(), OI + 0.06, 0.60); put(bubbles_fx(0.4), OI + 0.1, 0.2); put(slide(0.5, up=True), OI + 0.10, 0.18); put(click(), E("curious") + L_("curious", 3, "wanted", 1, 1.5), 0.50); put(pop_(), E("curious") + L_("curious", 3, "know", 1, 1.9) - 0.10, 0.50); put(ding(1046), E("curious") + L_("curious", 3, "know", 1, 1.9) - 0.06, 0.20); put(squeak(), E("curious") + 2.7, 0.24)
# the noodle
for k in range(7): put(creak(0.42), E("noodle") + 0.35 + 0.40 * k, 0.18 + 0.02 * k)
put(snore(0.9), E("noodle") + 1.6, 0.16); put(tick(), E("noodle") + L_("noodle", 4, "long", 1, 2.7) - 0.08, 0.36)
# the turbine
TB = E("turbine"); put(water_rush(1.4), TB + 0.10, 0.36); put(snore(1.0), TB + 0.7, 0.24); TI = TB + L_("turbine", 4, "tip", 1, 2.3) - 0.12; put(whir(1.2, 60, 190, 0.4), TI, 0.36); put(rumble(3.2), TI + 0.2, 0.30); [put(gravel(), TI + 0.4 + 0.36 * k, 0.16) for k in range(8)]; put(water_rush(2.6), TB + L_("turbine", 4, "mud", 1, 4.2) - 0.7, 0.26)
# fossils
put(scrape(0.5), E("fossil") + 0.12, 0.16); FO = E("fossil") + L_("fossil", 5, "fossils", 1, 2.1) - 0.10; [put(pop_(), FO - 0.03 + 0.07 * k, 0.34) for k in range(5)]; put(ding(1760), FO + 0.42, 0.18)
put(bubbles_fx(1.9), E("ancient") + 0.05, 0.36); TW = E("ancient") + L_("ancient", 5, "two", 1, 1.7) - 0.06; put(scrape(0.95), TW, 0.40); [put(gravel(), TW + 0.15 * k, 0.24) for k in range(6)]; put(thud(), TW + 0.95, 0.34)
# water
WA = E("water") + L_("water", 6, "water", 1, 0.9) - 0.08; put(pop_(), WA, 0.70); put(water_rush(2.6), WA, 0.62); put(clank(), WA + 0.62, 0.20); put(pop_(), WA + 0.78, 0.40); put(squeak(), WA + 1.5, 0.30); put(squeak(), WA + 1.9, 0.26); put(squeak(), E("water") + 0.3, 0.0)
# heat
put(magma(4.6), E("heat") + 0.1, 0.24); put(crackle(4.4), E("heat") + 0.3, 0.26); EX = E("heat") + L_("heat", 7, "100", 1, 2.3); put(ding(1046), EX - 0.10, 0.16); IT = E("heat") + L_("heat", 7, "180", 1, 3.8) - 0.10; put(slide(0.46, up=True), IT - 0.25, 0.30); put(bell(0.4), IT + 0.20, 0.16); put(kettle_w(0.7), IT + 0.15, 0.22); put(ding(1760), IT + 0.62, 0.32)
# soft, and the kiss
SO = E("soft") + L_("soft", 8, "soft", 1, 1.0) - 0.10; put(boing(0.7), SO, 0.40); put(squelch(), SO + 0.05, 0.44); PL = E("soft") + L_("soft", 8, "plastic", 1, 1.9) - 0.1; put(squelch(), PL, 0.50); put(creak(0.7), PL + 0.05, 0.26); put(squeak(), PL + 0.25, 0.34)
PU = E("closing") + L_("closing", 8, "pulled", 1, 0.7); put(slide(0.9, up=True), PU, 0.30); put(pop_(), PU + 0.9, 0.40); HO = E("closing") + L_("closing", 8, "hole", 1, 1.8); put(squelch(), HO, 0.40); put(creak(0.8), HO, 0.24); CL = E("closing") + L_("closing", 8, "close", 1, 2.7) - 0.05; put(pop_(), CL, 0.70); put(squeak(), CL - 0.05, 0.40); [put(music_box(f_), CL + 0.06 + 0.10 * k, 0.22) for k, f_ in enumerate((1318, 1661, 1976))]
# giving up
[put(tick(), E("giveup") + 0.12 + 0.12 * k, 0.34) for k in range(11)]; put(gust(1.2), E("giveup") + 0.2, 0.26); GU = E("giveup") + L_("giveup", 9, "gave", 1, 2.0) + 0.04; put(clank(), GU, 0.46); put(warble(0.6), GU + 0.02, 0.24); put(thud(), GU + 0.11, 0.60)
put(whir(0.9, 90, 150, 0.4), E("third") + 0.15, 0.22); TH = E("third") + L_("third", 9, "third", 1, 0.9) - 0.08; [put(ding(f_), TH + 0.10 * k, 0.22) for k, f_ in enumerate((1318, 988, 784))]; put(magma(1.2), E("third") + 1.4, 0.18)
# the apple
AP = E("apple") + L_("apple", 10, "apple", 1, 1.0) - 0.12; put(pop_(), AP, 0.60); put(boing(0.4), AP + 0.02, 0.26); SK = E("apple") + L_("apple", 10, "even", 1, 2.4) - 0.20; put(gust(0.7), SK, 0.34); put(whir(0.4, 120, 220, 0.4), SK + 0.5, 0.20); put(pop_(), SK + 0.78, 0.46); put(squeak(), SK + 0.92, 0.34)
# the screams (only ever a sound effect)
put(crackle(3.0), E("scream") + 0.05, 0.36); put(whir(1.2, 110, 80, 0.4), E("scream") + 0.2, 0.16); SC_ = E("scream") + L_("scream", 11, "screams", 1, 1.6) - 0.10
def wail(d=1.5, f0=520):
    n = int(d * SR); tt = np.arange(n) / SR; f = f0 * (1 + 0.30 * np.sin(np.pi * tt / d)) * (1 + 0.03 * np.sin(2 * np.pi * 7 * tt)); ph = np.cumsum(f / SR); return norm((bp(2 * (ph % 1) - 1, 500, 2600) + 0.3 * bp(rng.standard_normal(n), 700, 3200)) * env(n, 0.15, 0.5), 0.4)
put(wail(1.6, 470), SC_, 0.24); put(wail(1.4, 620), SC_ + 0.18, 0.18); put(tone(1250, 0.5) * env(int(0.5 * SR), 0.05, 0.2), SC_ + 0.05, 0.05)
FK = E("fake") + L_("fake", 11, "fake", 1, 0.4) - 0.10; put(click(), FK - 0.02, 0.9); put(scrape(0.28), FK, 0.44); put(boing(0.4), FK + 0.30, 0.24); LO = E("fake") + L_("fake", 11, "loop", 1, 2.6) - 0.15
for k in range(3): put(wail(0.42, 560), FK + 0.95 + 0.62 * k, 0.12); put(click(), FK + 0.92 + 0.62 * k, 0.40)
put(whir(1.0, 180, 260, 0.3), LO, 0.18); put(ding(1318), LO + 0.05, 0.20)
# the moon, and the hole
MN = E("moon"); [put(boing(0.5), MN + 0.05 + 1.389 * k, 0.16) for k in range(3)]; [put(thud(), MN + 1.36 + 1.389 * k, 0.24) for k in range(2)]; put(sonar(), MN + 0.2, 0.20); AL = MN + L_("moon", 12, "almost", 1, 1.7) - 0.12; [put(music_box(f_), AL + 0.10 * k, 0.14) for k, f_ in enumerate((784, 988, 1175, 1318, 1568))]
ST2 = E("down") + L_("down", 12, "straight", 1, 0.4); put(slide(0.5), ST2 + 0.1, 0.26); put(thud(), ST2 + 0.60, 0.44); put(gravel(), ST2 + 0.4, 0.34); TW2 = E("down") + L_("down", 12, "12", 1, 3.0) - 0.12; put(tone(262, 0.18) * env(int(0.18 * SR), 0.01, 0.08), TW2, 0.16); put(tone(196, 0.32) * env(int(0.32 * SR), 0.01, 0.16), TW2 + 0.22, 0.16)
# the washing up
WS = E("wash"); PLT = WS + L_("wash", 13, "plate", 1, 1.8); [put(scrub(0.22), WS + 0.10 + 0.24 * k, 0.36) for k in range(6)]; put(water_rush(1.5), WS + 0.05, 0.22); put(bubbles_fx(1.6), WS + 0.1, 0.18); put(squeak(), PLT - 0.12, 0.30); put(clink(), PLT, 0.24); put(warble(0.8), PLT + 0.25, 0.22); put(gust(1.6), PLT + 0.6, 0.30); put(rumble(1.2), PLT + 0.6, 0.26); put(gust(0.8), TOTAL - 0.85, 0.24)
