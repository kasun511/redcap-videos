# the hook: they pop out and wave
A_ = WD(0, "animals", 1, 0.5); put(pop_(), 0.10, 0.34); put(squeak(), 0.22, 0.34); put(boing(0.4), A_ - 0.02, 0.26); put(pop_(), 0.99, 0.50); put(squeak(), 1.06, 0.30); put(pop_(), 1.46, 0.50); put(squeak(), 1.53, 0.30); put(slide(0.30, up=True), WD(0, "face", 1, 1.8), 0.16); put(gust(0.6), E("legs") - 0.55, 0.30)
# not germs, eight legs
G = E("legs") + L_("legs", 1, "germs", 1, 0.4)
for k in range(4): put(thud(), G + 0.03 * k, 0.30); put(pop_(), G + 0.24 + 0.05 * k, 0.40)
put(boing(0.5), E("legs") + L_("legs", 1, "animals", 1, 1.4), 0.26); put(slide(0.4), E("legs") + L_("legs", 1, "animals", 1, 1.4) + 0.10, 0.14)
for k in range(8): put(tone(660 * 2 ** (k * 2 / 12), 0.085) * env(int(0.085 * SR), 0.004, 0.05), E("legs") + L_("legs", 1, "eight", 1, 2.5) - 0.10 + 0.085 * k, 0.20); put(tick(), E("legs") + L_("legs", 1, "eight", 1, 2.5) - 0.10 + 0.085 * k, 0.26)
# the scanner
steps(E("queue") + 0.05, E("nobody") - 0.1, 0.24, 0.12, soft=True)
for i in range(4, 9): t_ = E("queue") + (-770 + 214 * i) / 330; put(tone(1320, 0.10) * env(int(0.10 * SR), 0.004, 0.04), t_, 0.18); put(pop_(), t_ + 0.05, 0.26)
put(crowd(0.8), E("nobody"), 0.20); put(gust(0.5), E("nobody") + 0.62, 0.16)
for k in range(3): put(cricket(0.32), E("nobody") + 1.32 + 0.44 * k, 0.34)
# shrink
SH = E("shrink") + L_("shrink", 3, "shrink", 1, 0.5) - 0.04; put(click(), SH - 0.06, 0.5); put(slide(1.5), SH, 0.24); put(warble(1.3), SH + 0.1, 0.14)
# the forest and the hole
for k in range(6): put(gravel(), E("forest") + 0.12 + 0.40 * k, 0.09)
put(creak(1.1), E("forest") + 0.7, 0.14); put(gust(1.6), E("forest") + 0.3, 0.12); put(pop_(), E("pit") + 0.42, 0.44); put(pop_(), E("pit") + 0.52, 0.40); put(squeak(), E("pit") + 0.72, 0.32); put(slide(0.4), E("oil") - 0.42, 0.18)
# dinner in the oil
for k in range(9): put(bubbles_fx(0.34), E("oil") + 0.5 + 0.55 * k, 0.16)
for k in range(5): put(squelch(), E("oil") + L_("oil", 5, "eating", 1, 3.2) + 0.10 + 0.40 * k, 0.14)
# five on a pin
F5 = E("pin") + L_("pin", 6, "five", 1, 2.0) - 0.12; put(clink(), E("pin") + 0.04, 0.24); put(squeak(), E("pin") + 0.5, 0.26)
for k in range(1, 5): put(clink(), F5 + 0.30 * k + 0.20, 0.16); put(squeak(), F5 + 0.30 * k + 0.10, 0.24)
put(ding(1318), E("pin") + L_("pin", 6, "cross", 1, 4.2) + 0.05, 0.16); put(ding(1760), E("pin") + L_("pin", 6, "cross", 1, 4.2) + 0.22, 0.16)
# vampires, then the wait
put(pop_(), E("sun") + 0.10, 0.40); put(hiss(0.8), E("sun") + 0.50, 0.40); put(crackle(0.8), E("sun") + 0.50, 0.30); put(squeak(), E("sun") + 0.52, 0.40); put(squeak(), E("sun") + 0.70, 0.34); put(slide(0.3), E("wait") - 0.44, 0.22); put(thud(), E("wait") - 0.16, 0.30)
for k in range(9): put(tick(), E("wait") + 0.08 + 0.23 * k, 0.40)
put(snore(1.1), E("wait") + 0.75, 0.20)
# the hormone
R_ = np.random.default_rng(4)
for k in range(9): put(music_box([784, 988, 1175, 1318, 1568][k % 5]), E("hormone") + 0.25 + 0.31 * k, 0.13)
put(yawn(1.1), E("tellyou") + 0.18, 0.30); put(thud(), E("tellyou") + L_("tellyou", 8, "bed", 1, 1.06) - 0.18, 0.20)
UP = E("tellthem") + L_("tellthem", 8, "get", 1, 1.14) - 0.10; put(slide(0.32), E("tellthem") + 0.02, 0.12); put(bell(UP - E("tellthem") + 0.10), E("tellthem") + 0.36, 0.20); put(boing(0.5), UP, 0.36); put(squeak(), UP + 0.08, 0.34); put(squeak(), UP + 0.18, 0.30)
# across the face at night
for k in range(6): put(cricket(0.40, 4100 + 150 * (k % 2)), E("walk") + 0.15 + 0.80 * k, 0.24)
for k in range(5): put(pop_(), E("walk") + L_("walk", 9, "climb", 1, 0.5) + 0.08 * k, 0.26)
for k in range(20): put(tick(), E("walk") + L_("walk", 9, "walk", 1, 1.5) + 0.13 * k, 0.14)
DT = E("walk") + L_("walk", 9, "date", 1, 4.2); put(music_box(1318), DT, 0.26); put(music_box(1661), DT + 0.14, 0.26); put(music_box(1976), DT + 0.28, 0.26)
# dinner for two, and the eye
for k, f_ in enumerate((659, 831, 988, 1319, 988, 831)): put(music_box(f_), E("date") + 0.10 + 0.34 * k, 0.22)
put(snore(0.9), E("date") + 0.9, 0.12); WH = E("date") + L_("date", 10, "while", 1, 2.5) - 0.05; put(scrape(0.25), WH + 0.02, 0.34); put(boing(0.4), WH + 0.14, 0.24); put(squeak(), WH + 0.40, 0.30)
# the toilet
put(creak(0.9), E("loo") + 0.10, 0.18)
for k in range(6): put(squeak(), E("loo") + 0.18 + 0.349 * k, 0.24); put(gravel(), E("loo") + 0.34 + 0.349 * k, 0.09)
AG = E("scope") + L_("scope", 11, "again", 1, 2.4) - 0.10; put(whir(1.3, 200, 330, 0.3), E("scope") + 0.5, 0.12); put(click(), E("scope") + 0.35, 0.4); put(ding(1175), AG, 0.24); put(ding(1568), AG + 0.42, 0.24)
put(creak(0.5), E("flush") + 0.02, 0.24); put(flushfx(1.5), E("flush") + 0.10, 0.34); SO = E("flush") + L_("flush", 11, "sorry", 1, 1.4); put(tone(330, 0.16) * env(int(0.16 * SR), 0.01, 0.08), SO + 0.34, 0.14); put(tone(262, 0.30) * env(int(0.30 * SR), 0.01, 0.16), SO + 0.54, 0.14)
# soap, then mother
for k in range(6): put(scrub(0.24), E("wash") + 0.06 + 0.26 * k, 0.40)
put(bubbles_fx(1.4), E("wash") + 0.1, 0.18); [put(tick(), E("mum") + 0.05 + 0.12 * k, 0.16) for k in range(9)]
for k, f_ in enumerate((523, 659, 784, 659, 523, 784, 1047)): put(music_box(f_), E("mum") + 0.55 + 0.36 * k, 0.24)
# not guilty
for q_ in (0.55, 0.95, 1.65): put(flashfx(), E("free") + q_ - 0.03, 0.46)
put(clank(), E("free") + 0.12, 0.16); NO = E("free") + L_("free", 13, "no", 1, 3.2) - 0.06; put(clank(), NO + 0.12, 0.30); put(clink(), NO + 0.22, 0.24); STP_ = E("free") + L_("free", 13, "harm", 1, 3.3) + 0.10; put(thud(), STP_ + 0.10, 0.52); put(crowd(1.0), STP_ + 0.20, 0.24); [put(ding(f_), STP_ + 0.18 + 0.09 * k, 0.16) for k, f_ in enumerate((1047, 1319, 1568, 2093))]
# the cleaners
for k in range(6): put(scrub(0.26), E("mop") + 0.10 + 0.393 * k, 0.30)
put(pop_(), E("mop") + 0.92, 0.60); [put(ding(f_), E("mop") + 1.25 + 0.17 * k, 0.12) for k, f_ in enumerate((1568, 1976, 2349, 2637))]
# nowhere else
for k in range(3): put(pop_(), E("nowhere") + 0.18 + 0.16 * k, 0.36); put(buzz(0.17), E("nowhere") + L_("nowhere", 14, "cannot", 1, 2.0) + 0.12 + 0.24 * k, 0.24)
put(gust(1.2), E("planet") + 0.02, 0.30); put(sonar(), E("planet") + 0.9, 0.24); put(music_box(1047), E("planet") + 1.2, 0.18); put(music_box(1568), E("planet") + 1.42, 0.18)
# lights off
LI = E("bed") + L_("bed", 15, "light", 1, 1.9) + 0.06; put(click(), LI - 0.03, 0.9); put(clank(), LI, 0.10); put(cricket(0.4), LI + 0.3, 0.24)
for k in range(len(S1.EYES)): put(pop_(), LI + 0.42 + 0.075 * k, 0.30)
for k in range(3): put(squeak(), LI + 1.85 + 0.22 * k, 0.22)
