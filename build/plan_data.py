"""Wochenplan: 26 Wochen ab 2.11.2026. Wird von build_plan.py (PDF) und build_dash.py (App) genutzt."""

import re


def kadenz(txt):
    """Kadenz-Empfehlung zu einer Radeinheit, aus der Beschreibung abgeleitet (höchste Zielleistung, Test, draußen)."""
    if "Kadenz" in txt:
        return ""
    if "FTP-Test" in txt or "FTP = " in txt:
        return "Kadenz: frei wählen, meist 90–100 U/min; im Test die Trittfrequenz, bei der du am gleichmäßigsten drückst."
    if "draußen" in txt or "Ausfahrt" in txt:
        return "Kadenz: in der Ebene 85–95 U/min, am Anstieg 70–85 U/min, früh runterschalten statt drücken."
    if "U/min" in txt:
        return "Kadenz sonst 85–95 U/min."
    w = [int(x) for x in re.findall(r"@ (\d{3}) ?W", txt)]
    hi = max([x for x in w if x > 125] or [0])
    if hi >= 250:
        return "Kadenz: 30-Sekunden-Stöße 100–110 U/min, sonst 85–95 U/min."
    if hi > 200:
        return "Kadenz: Intervalle 95–105 U/min (spart Kraft in den Beinen, fordert Herz und Lunge), Pausen und Z2 85–95 U/min."
    if hi > 145:
        return "Kadenz: 85–95 U/min, auch in den Blöcken."
    return "Kadenz: 85–95 U/min, rund und locker treten."


def mit_kadenz(txt):
    k = kadenz(txt)
    if not k:
        return txt
    txt = txt.rstrip()
    end = re.sub(r"<[^>]+>", "", txt).rstrip()
    return txt + ("" if end.endswith((".", "!", ")")) else ".") + " " + k


# ---------------------------------------------------------------- Wochen
# (Woche, Datum, Pflicht-Rolleneinheiten, A (optional), B, Typ)  Typ: "" | "d" (Entlastung) | "t" (FTP-Test)
# Dienstag: Spinning-Kurs; ab Woche 15 (8.2.) Rolle C. Donnerstag ab Woche 15 Rolle D (Berg), Montag frei
# Rolle C (Dienstag, Intervalle statt Spinning) ab Woche 15
C_TXT = {
    15: "60 min: 15' einfahren, 5×3' @ 215 W, <b>Pause 3' @ 110 W</b>, Rest Z2.",
    16: "50 min: 15' einfahren, 3×3' @ 210 W, <b>Pause 3' @ 110 W</b>, Rest Z2.",
    17: "65 min: 15' einfahren, 5×4' @ 215 W, <b>Pause 4' @ 110 W</b>, Rest Z2.",
    18: "60 min: 15' einfahren, 3 Sätze 8× 30\" @ 270 W / 30\" @ 110 W, <b>Satzpause 5' @ 110 W</b>, Rest Z2.",
    19: "65 min: 15' einfahren, 4×5' @ 210 W, <b>Pause 4' @ 110 W</b>, Rest Z2.",
    20: "50 min: 15' einfahren, 3×3' @ 215 W, <b>Pause 3' @ 110 W</b>, Rest Z2.",
    21: "70 min: 15' einfahren, 4×6' im Wechsel 2' @ 205 W / 1' @ 175 W, <b>Pause 4' @ 110 W</b>, Rest Z2. Übt Tempowechsel am Anstieg.",
    22: "70 min: 15' einfahren, 5×4' @ 220 W, <b>Pause 3' @ 110 W</b>, Rest Z2.",
    23: "65 min: 15' einfahren, 6×3' @ 220 W, <b>Pause 3' @ 110 W</b>, Rest Z2.",
    24: "50 min: 15' einfahren, 3×2' @ 215 W, <b>Pause 3' @ 110 W</b>, Rest Z2. Kurz vor dem Trainingslager.",
}
# Rolle D (Donnerstag) ab Woche 15: Bergeinheit. Das Rennen (Taunus Express, 92 km, ca. 1.230 hm laut Komoot) hat
# EINEN Hauptanstieg: km 31–47,5, 16 km, +630 hm, ab km 37 rund 5 %, oben kurz 6 %, im Renntempo ca. 60 min.
# Danach nur zwei kurze Gegenanstiege (km 52–54 +50 hm, km 57–61 +120 hm). Rolle D führt deshalb auf einen langen
# Block von 60 min bei 175–190 W hin (die zweite Hälfte etwas härter, weil es oben steiler wird).
# Schwimmen gibt es ab 6.2. nicht mehr.
D_TXT = {
    15: "75 min: 15' einfahren, 3×10' @ 172 W bei 70–75 U/min, <b>Pause 4' @ 120 W</b>, Rest Z2. Bergtempo: so fährst du im Rennen den Hauptanstieg.",
    16: "60 min: 15' einfahren, 2×10' @ 170 W bei 75 U/min, <b>Pause 4' @ 120 W</b>, Rest Z2.",
    17: "80 min: 15' einfahren, 2×15' @ 175 W bei 75 U/min, <b>Pause 5' @ 120 W</b>, Rest Z2.",
    18: "85 min: 15' einfahren, 2×20' @ 175 W bei 75 U/min, <b>Pause 5' @ 120 W</b>, Rest Z2. Der Hauptanstieg in zwei Hälften.",
    19: "90 min: 15' einfahren, 30' @ 175 W am Stück bei 75 U/min, <b>Pause 8' @ 120 W</b>, 12' @ 180 W, Rest Z2.",
    20: "60 min: 15' einfahren, 20' @ 175 W am Stück bei 75 U/min, Rest Z2.",
    21: "95 min: 15' einfahren, <b>Anstieg 40' am Stück</b>: 25' @ 175 W, dann 15' @ 185 W (ab km 37 wird es steiler), <b>Pause 8' @ 125 W</b> (Abfahrt), 10' @ 180 W (Gegenanstieg), Rest Z2.",
    22: "105 min: 15' einfahren, <b>Hauptanstieg 60' am Stück</b>: 25' @ 175 W, 25' @ 183 W, 10' @ 190 W (Schlussrampe), <b>Pause 10' @ 125 W</b> (Abfahrt), 8' @ 180 W (Gegenanstieg), Rest Z2. Genau so lang wie im Rennen.",
    23: "85 min: 15' einfahren, 45' @ 180 W am Stück bei 75 U/min, die letzten 5' @ 190 W, Rest Z2.",
    24: "50 min: 15' einfahren, 2×8' @ 175 W bei 75 U/min, <b>Pause 4' @ 120 W</b>, Rest Z2. Kurz vor dem Trainingslager.",
}
MO_FREI = "Frei. Ab 8.2. fährst du dreimal pro Woche: Di Rolle C, Do Rolle D (Berg), Sa Rolle B."


# 24.12.2026 – 6.1.2027: kein Spinning und kein Schwimmen. Stattdessen Rolle: Di Intervalle (die harte Einheit),
# Do locker (optional). Fr 1.1. (Neujahr) und So 3.1. (Geburtstag) kein Training.
HOL_DI = {
    9: "60 min: 15' einfahren, 4×4' @ 210 W, <b>Pause 4' @ 110 W</b>, Rest Z2. Statt Spinning: die harte Einheit der Woche.",
    10: "65 min: 15' einfahren, 3×6' @ 200 W, <b>Pause 4' @ 110 W</b>, Rest Z2. Statt Spinning, letzte Einheit vor dem Kursstart.",
}
HOL_DO = {
    9: "45 min ganz locker, Z1–Z2 (100–130 W). Statt Schwimmen, optional. Fr 1.1. ist frei, am Samstag kommt Rolle B.",
}

DI = {2: "<b>Spinning · FTP-Test</b>: Stufentest, alle 4 min +25 W bis zur Erschöpfung",
      8: "Frei: kein Spinning. Mo 21.12. Intervalle im Gym (siehe links), Do 24.12. 45 min locker im Gym (optional), 25./26.12. frei",
      9: "<b>Kein Spinning, Rolle</b>: " + HOL_DI[9] + "<br/><b>Do 31.12. statt Schwimmen</b>: " + HOL_DO[9]
         + "<br/><b>Fr 1.1. Neujahr und So 3.1. Geburtstag: kein Training</b>, Kraft 2 entfällt",
      10: "<b>Kein Spinning, Rolle</b>: " + HOL_DI[10] + " Ab Do 7.1. wieder Schwimmen, ab 12.1. Spinning."}

phases = []

phases.append(('Phase 1: Grundlage (2.11. – 13.12.)', [
    (1, '2.11.', 1, '60 min Z2 (115–140 W) durchgehend, ruhig rollen. Optional; am Dienstag ist Spinning.', '60 min Z2 (115–140 W) durchgehend', ''),
    (2, '9.11.', 1, "45 min locker mit 3×1' @ 175 W, <b>Pause 2' @ 110 W</b>: Beine frisch halten für den FTP-Test am Dienstag.", '75 min Z2 (115–140 W) durchgehend', ''),
    (3, '16.11.', 1, '60 min Z2 (115–140 W) durchgehend, ruhig rollen. Optional; am Dienstag ist Spinning.', '80 min Z2 (115–140 W) durchgehend', ''),
    (4, '23.11.', 1, '45 min ganz locker, Z1–Z2 (100–130 W). Optional.', "60 min: 10' einfahren, 2×8' @ 170 W, <b>Pause 5' @ 120 W</b>, Rest Z2", 'd'),
    (5, '30.11.', 1, '60 min Z2 (115–140 W) durchgehend, ruhig rollen. Optional; am Dienstag ist Spinning.', '90 min Z2 (115–140 W) durchgehend', ''),
    (6, '7.12.', 1, '60 min Z2 (115–140 W) durchgehend, ruhig rollen. Optional; am Dienstag ist Spinning.', "90 min Z2 mit 4×5' @ 135 W bei 95–100 U/min, <b>Pause 5' locker</b> @ 110 W / 85 U/min", ''),
]))

phases.append(('Phase 2: Aufbau (14.12. – 24.1.)', [
    (7, '14.12.', 1, '75 min Z2 (115–140 W) durchgehend, ruhig rollen. Optional; am Dienstag ist Spinning.', "90 min Z2 mit 3×5' @ 154 W, <b>Pause 5' @ 120 W</b>", ''),
    (8, '21.12.', 1, "Im Gym statt Rolle B: 70 min, 10' einfahren, 2×10' @ 170 W, <b>Pause 5' @ 120 W</b>, Rest Z2", 'Frei (Weihnachten). Rolle B ist auf Montag gewandert.', 'd'),
    (9, '28.12.', 1, '70 min Z2 (115–140 W) durchgehend, ruhig rollen. Optional; am Dienstag kommen Intervalle auf der Rolle.', "90 min Z2 mit 3×5' @ 154 W, <b>Pause 5' @ 120 W</b>", ''),
    (10, '4.1.', 1, '70 min Z2 (115–140 W) durchgehend, ruhig rollen. Optional; am Dienstag kommen Intervalle auf der Rolle.',"90 min: 15' einfahren, 2×15' @ 159 W, <b>Pause 5' @ 120 W</b>, Rest Z2", ''),
    (11, '11.1.', 1, '70 min Z2 (115–140 W) durchgehend, ruhig rollen. Optional; am Dienstag ist Spinning.', "90 min Z2 mit 3×6' @ 157 W, <b>Pause 5' @ 120 W</b>", ''),
    (12, '18.1.', 1, '45 min ganz locker, Z1–Z2 (100–130 W). Optional.', "75 min: 10' einfahren, 2×12' @ 174 W, <b>Pause 5' @ 120 W</b>, Rest Z2", 'd'),
]))

phases.append(('Phase 3: Build (25.1. – 21.3.)', [
    (13, '25.1.', 1, '75 min Z2 (115–140 W) durchgehend, ruhig rollen. Optional; am Dienstag ist Spinning.', "90 min: 15' einfahren, 3×8' @ 180 W bei 60–70 U/min, <b>Pause 5' @ 120 W</b> (90 U/min), Rest Z2", ''),
    (14, '1.2.', 1, '75 min Z2 (115–140 W) durchgehend, ruhig rollen. Optional; am Dienstag ist Spinning.', "90 min: 15' einfahren, 2×20' @ 160 W, <b>Pause 5' @ 120 W</b>, Rest Z2", ''),
    (15, '8.2.', 1, MO_FREI, "90 min: 15' einfahren, 3×10' @ 175 W, <b>Pause 5' @ 120 W</b>, Rest Z2. Die Bergarbeit mit niedriger Kadenz kommt jetzt am Donnerstag.", ''),
    (16, '15.2.', 1, MO_FREI, "75 min: 10' einfahren, 2×10' @ 188 W, <b>Pause 5' @ 120 W</b>, Rest Z2", 'd'),
    (17, '22.2.', 1, MO_FREI, "90 min: 15' einfahren, 4×10' @ 183 W (Kadenz im Wechsel 65 / 90 U/min), <b>Pause 4' @ 120 W</b>, Rest Z2", ''),
    (18, '1.3.', 1, MO_FREI, "90 min: 15' einfahren, 3×12' @ 183 W, <b>Pause 5' @ 120 W</b>, Rest Z2", ''),
    (19, '8.3.', 1, MO_FREI, "90 min: 15' einfahren, 3×15' @ 175 W, <b>Pause 5' @ 120 W</b>, Rest Z2. Bei gutem Wetter lieber 2–2,5 h draußen mit einem längeren Anstieg (die Blöcke dann bergauf)", ''),
    (20, '15.3.', 1, MO_FREI, "75 min: 10' einfahren, 2×10' @ 190 W, <b>Pause 5' @ 120 W</b>, Rest Z2", 'd'),
]))

phases.append(('Phase 4: Rennspezifisch (22.3. – 25.4.)', [
    (21, '22.3.', 1, MO_FREI, "2 h (bei gutem Wetter draußen und hügelig): Z2, im letzten Drittel 3×10' @ 174 W, <b>Pause 5' @ 120 W</b>", ''),
    (22, '29.3.', 1, MO_FREI, "2 h (besser draußen und hügelig, die Blöcke dann an Anstiegen): 20' Z2, 3×12' @ 183 W, <b>Pause 5' @ 120 W</b>, Rest Z2", ''),
    (23, '5.4.', 1, MO_FREI, 'Ausfahrt draußen, 2,5–3 h mit möglichst 1.000 hm, am besten über den Hauptanstieg der Rennstrecke (km 31–47, 16 km, +630 hm): erst 30 km flach einrollen, den Anstieg gleichmäßig 175–185 W, oben nicht abreißen lassen, bergab erholen. Verpflegung 60–80 g KH/h', ''),
    (24, '12.4.', 1, MO_FREI, "<b>Sa 17.4. Anreise ins Trainingslager</b>, keine Rolle B: frei oder 30–60 min ganz locker ausrollen. <b>So 18.4.</b> 2 h einrollen, Z2, Anstiege locker", 'd'),
    (25, '19.4.', 1, "<b>Trainingslager</b> Sa 17.4. – Fr 23.4. (Rad So, Mo, Di, Do, Fr): Mo 2,5–3 h mit Anstiegen im Renntempo, Di bis 110 km Z2, Mi Ruhetag, Do Generalprobe ca. 90 km mit einem langen Anstieg (45–60 min @ 175–185 W) wie im Rennen, Fr locker", "Rückreise oder frei, keine Rolle", ''),
]))



# ---------------------------------------------------------------- Z2-Dauer (ab Woche 3)
# Progressive Steigerung um etwa 10 % pro Woche, jede 4. Woche Entlastung (rund 25–30 % kürzer).
# Rolle höchstens 2 h; Rolle A (Montag, optional, bis Woche 14) bis 90 min. Danach wächst der Reiz über die Blöcke in B
# und über längere Ausfahrten draußen.
A_MIN = {3: 65, 5: 70, 6: 75, 7: 75, 9: 75, 10: 80, 11: 85, 13: 85, 14: 90}
B_MIN = {3: 90, 5: 100, 6: 105, 7: 110, 9: 120, 10: 120, 11: 120, 12: 90, 13: 120, 14: 120, 15: 120, 16: 90,
         17: 120, 18: 120, 19: 120, 20: 90}


def _dauer(txt, m):
    new, n = re.subn(r"^\d+ min", "%d min" % m, txt, count=1)
    assert n == 1, txt
    return new


phases = [(title, [(w, d, n, _dauer(a, A_MIN[w]) if w in A_MIN else a, _dauer(b, B_MIN[w]) if w in B_MIN else b, typ)
                   for (w, d, n, a, b, typ) in rows]) for title, rows in phases]
