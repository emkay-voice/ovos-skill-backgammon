"""Backgammon in 14 languages. English and Danish are written by hand, the
rest machine translated (in tools/i18n_more.py)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAY = ["intro", "welcome_back", "bye", "list", "none", "intro_rules", "intro_real", "i_start", "your_roll",
       "your_roll_real", "your_move", "you_rolled", "i_roll", "i_rolled", "dice_pair", "doubles", "move", "the_bar",
       "off", "you_hit", "i_hit", "you_cannot", "i_cannot", "status", "borne_off", "say_roll", "say_roll_real",
       "two_dice", "say_move", "cannot_from", "can_go", "bar_first", "no_checker", "illegal", "hint", "undone",
       "nothing_to_undo", "you_win", "you_win_gammon", "i_win", "i_win_gammon", "help", "help_real"]
CP = ["title", "game", "none", "playing", "play", "started", "reset", "was_reset", "confirm_reset", "stop", "settings",
      "pictures", "layout", "layout_auto", "layout_portrait", "layout_landscape", "pips", "dice_kind"]
PANEL = ["you", "emkay", "your_roll", "your_move", "off_n", "won", "lost"]


def lang(code, title, names, easy, hard, first, real, screen, help_, status, repeat, hint, undo, roll, bar, off, quit_,
         restart, rules_q, heading, rules, say, panel, desc, examples, cp, cp_dice, intent, voc):
    assert len(say) == len(SAY) and len(cp) == len(CP) and len(panel) == len(PANEL), (code, len(say), len(cp), len(panel))
    return dict(lang=code, title=title, names=names, levels={"easy": easy, "hard": hard}, emkay_first=first,
                real_dice=real, screen_dice=screen, help=help_, status_q=status, repeat=repeat, hint=hint, undo=undo,
                roll=roll, bar=bar, off=off, quit=quit_, restart=restart, rules_q=rules_q, rules_heading=heading,
                rules_page=rules, say=dict(zip(SAY, say)), panel=dict(zip(PANEL, panel)),
                store={"name": title, "description": desc, "examples": examples}, cp=dict(zip(CP, cp)),
                cp_dice=dict(zip(["label", "screen", "real"], cp_dice)), intent=intent, voc=voc)


L = {}

L["en-US"] = lang(
    "en", "Backgammon", ["backgammon", "a game of backgammon"], ["easy", "an easy", "for kids"], ["hard", "difficult", "a hard"],
    ["you start", "you begin", "emkay starts"], ["with real dice", "real dice", "my own dice", "with my dice"],
    ["with screen dice", "on the screen", "you roll for me"],
    ["help", "how do i play", "what do i say"], ["score", "how many pips", "status", "how am i doing", "pip count"],
    ["repeat", "say that again", "what did you do", "what was your move", "your move"],
    ["hint", "a hint", "help me", "what should i move", "suggest a move"], ["undo", "take back", "take that back", "go back"],
    ["roll", "roll the dice", "roll for me", "throw", "my turn"], ["bar", "the bar", "from the bar"], ["off", "bear off", "home"],
    ["stop playing", "quit the game", "i want to stop", "pause the game", "stop the game"], ["start over", "from the beginning", "new game"],
    ["show the rules", "what are the rules", "the rules", "rules"], "Rules", [
        "The points are numbered 1 to 24 from your side. Your white checkers go from 24 down to 1 and off; Emkay's red go the other way. Say a move as from and to: 13 to 7.",
        "Roll two dice and move a checker the number on each die - or one checker both. A double plays four times. Use both dice if you can.",
        "A point with two or more of Emkay's checkers is closed. A lone checker can be hit: it goes on the bar and must come in again - bar to 22 - before anything else moves.",
        "When all your checkers are in your home, points 1 to 6, bear them off: 6 off. The first with all fifteen off wins - a gammon if the other has none off.",
        "Say roll, or the two numbers on real dice. On a real board: move Emkay's checkers as it says. Say undo to take back this turn's moves."],
    ["Welcome to Backgammon!", "Welcome back to Backgammon.", "The game is saved. Say play backgammon to go on.", "{items} and {last}", "none",
     "You play white, I play red. The points are numbered 1 to 24 from your side: your checkers go down to 1 and off, mine go up. Say roll, and a move as from and to - 13 to 7. Playing on a real board? Then move my checkers as I say.",
     "You play white with your own dice, I play red and roll mine on the screen. The points are numbered 1 to 24 from your side. Roll, tell me the two numbers, and say a move as from and to - 13 to 7. Move my checkers as I say.",
     "I begin.", "Your roll - say roll.", "Your roll - roll your dice and tell me the numbers.", "Your move - {dice} to play.",
     "You rolled {dice}.", "I roll {dice}:", "I rolled {dice}:", "{a} and {b}", "double {a}", "{frm} to {to}", "the bar", "off",
     "You hit me on {point} - my checker goes on the bar.", "I hit you on {point} - put your checker on the bar.",
     "You cannot move.", "I cannot move.", "You have {you} pips to go, I have {me}.", "Borne off: you {you}, me {me}.",
     "Say roll.", "Roll your dice and tell me the two numbers, for example 6 and 4.", "I need both dice - tell me the two numbers.",
     "Say a move as from and to, for example 13 to 7 - or bar to 22, or 6 off.", "No checker of yours on {frm} can move.",
     "From {frm} you can go to {to}.", "You have a checker on the bar - bring it in first: bar to a point.",
     "You have no checker on {frm}.", "{frm} to {to} does not fit what is left to play: {dice}.", "Try {moves}.",
     "Your moves this turn are taken back.", "There is nothing to take back.",
     "All fifteen off - you win! Well played! Say new game for another.", "All fifteen off before I bore off any - a gammon! You win! Say new game for another.",
     "All fifteen off - I win. Good game! Say new game for another.", "All fifteen off before you bore off any - a gammon for me. Say new game for another.",
     "Say roll, then each move as from and to - 13 to 7, bar to 22, 6 off. Say a point alone to hear where it can go. Ask for the pip count, a hint, or what my move was; say undo to take back this turn.",
     "Roll your dice and tell me the two numbers - 6 and 4 - then each move as from and to - 13 to 7, bar to 22, 6 off. Ask for the pip count, a hint, or what my move was; say undo to take back this turn."],
    ["You", "Emkay", "Your roll", "Your move", "off: {n}", "You won!", "Emkay won"],
    "Backgammon against Emkay, by voice. The points are numbered 1 to 24 from your side, so a move is just \"13 to 7\" - \"bar to 22\", \"6 off\". Say roll, or the numbers on your own dice. Emkay rolls its own dice and says its moves in the same numbers - play on the screen or on your own board. Say \"play backgammon\".",
    ["play backgammon", "roll", "13 to 7", "bar to 22", "6 off", "how many pips", "undo", "play backgammon with real dice", "show the rules"],
    ["Backgammon", "The game", "No saved game – say play to start one.", "The game is on now.", "Play on the device", "It starts on the device.", "Start over", "The saved game is gone.", "Throw away the saved game?", "Stop the game", "Settings", "Show pictures", "Screen layout", "As the screen stands", "Portrait", "Landscape", "Pips to go (you – Emkay)", "Dice"],
    ["Your dice", "On the screen", "Real dice - you tell Emkay"],
    ["play backgammon", "let's play backgammon", "start backgammon", "start backgammon over", "continue backgammon",
     "play (an easy|a hard) backgammon", "play backgammon (with real dice|on the screen)", "play backgammon (you start|emkay starts)", "backgammon"],
    ["backgammon"])

L["da-DK"] = lang(
    "da", "Backgammon", ["backgammon", "et spil backgammon"], ["let", "nem", "nemt", "for børn"], ["svær", "svært", "hård"],
    ["du starter", "du begynder", "emkay starter"], ["med rigtige terninger", "rigtige terninger", "mine egne terninger", "med mine terninger"],
    ["med terninger på skærmen", "på skærmen", "du slår for mig"],
    ["hjælp", "hvordan spiller man", "hvad skal jeg sige"], ["stillingen", "hvor mange øjne", "status", "hvordan går det", "øjental"],
    ["gentag", "sig det igen", "hvad gjorde du", "hvad var dit træk", "dit træk"],
    ["et tip", "giv mig et tip", "hjælp mig", "hvad skal jeg flytte", "foreslå et træk"], ["fortryd", "tag det tilbage", "tag trækket tilbage", "gå tilbage"],
    ["slå", "slå med terningerne", "slå for mig", "kast", "min tur"], ["baren", "bar", "fra baren"], ["ud", "af brættet", "hjem", "spil ud"],
    ["stop med at spille", "stop spillet", "jeg vil stoppe", "sæt spillet på pause", "afslut spillet"], ["start forfra", "fra begyndelsen", "nyt spil"],
    ["vis reglerne", "hvad er reglerne", "reglerne", "regler"], "Regler", [
        "Felterne har numrene 1 til 24 fra din side. Dine hvide brikker går fra 24 ned til 1 og ud; Emkays røde går den anden vej. Sig et træk som fra og til: 13 til 7.",
        "Slå med to terninger og flyt en brik det antal øjne, hver terning viser - eller én brik begge. En dobbelt spilles fire gange. Brug begge terninger, hvis du kan.",
        "Et felt med to eller flere af Emkays brikker er lukket. En enlig brik kan slås: den kommer på baren og skal ind igen - baren til 22 - før noget andet flytter.",
        "Når alle dine brikker er i dit hjem, felt 1 til 6, spiller du dem ud: 6 ud. Den første med alle femten ude vinder - en gammon, hvis den anden ikke har nogen ude.",
        "Sig slå, eller de to tal på rigtige terninger. På et rigtigt bræt: flyt Emkays brikker, som den siger. Sig fortryd for at tage turens træk tilbage."],
    ["Velkommen til Backgammon!", "Velkommen tilbage til Backgammon.", "Spillet er gemt. Sig spil backgammon for at fortsætte.", "{items} og {last}", "ingen",
     "Du spiller hvid, jeg spiller rød. Felterne har numrene 1 til 24 fra din side: dine brikker går ned mod 1 og ud, mine går op. Sig slå, og et træk som fra og til - 13 til 7. Spiller du på et rigtigt bræt? Så flyt mine brikker, som jeg siger.",
     "Du spiller hvid med dine egne terninger, jeg spiller rød og slår mine på skærmen. Felterne har numrene 1 til 24 fra din side. Slå, sig de to tal, og sig et træk som fra og til - 13 til 7. Flyt mine brikker, som jeg siger.",
     "Jeg begynder.", "Din tur til at slå - sig slå.", "Din tur til at slå - slå med dine terninger og sig tallene.", "Dit træk - {dice} tilbage.",
     "Du slog {dice}.", "Jeg slår {dice}:", "Jeg slog {dice}:", "{a} og {b}", "dobbelt {a}", "{frm} til {to}", "baren", "ud",
     "Du slår mig på {point} - min brik kommer på baren.", "Jeg slår dig på {point} - sæt din brik på baren.",
     "Du kan ikke flytte.", "Jeg kan ikke flytte.", "Du har {you} øjne tilbage, jeg har {me}.", "Spillet ud: dig {you}, mig {me}.",
     "Sig slå.", "Slå med dine terninger og sig de to tal, for eksempel 6 og 4.", "Jeg skal have begge terninger - sig de to tal.",
     "Sig et træk som fra og til, for eksempel 13 til 7 - eller baren til 22, eller 6 ud.", "Ingen af dine brikker på {frm} kan flytte.",
     "Fra {frm} kan du gå til {to}.", "Du har en brik på baren - få den ind først: baren til et felt.",
     "Du har ingen brik på {frm}.", "{frm} til {to} passer ikke med det, du har tilbage: {dice}.", "Prøv {moves}.",
     "Dine træk i denne tur er taget tilbage.", "Der er ikke noget at tage tilbage.",
     "Alle femten ude - du vinder! Godt spillet! Sig nyt spil for et til.", "Alle femten ude, før jeg fik nogen ud - en gammon! Du vinder! Sig nyt spil for et til.",
     "Alle femten ude - jeg vinder. Godt spil! Sig nyt spil for et til.", "Alle femten ude, før du fik nogen ud - en gammon til mig. Sig nyt spil for et til.",
     "Sig slå, og så hvert træk som fra og til - 13 til 7, baren til 22, 6 ud. Sig et felt alene for at høre, hvor brikken kan gå hen. Spørg om øjentallet, et tip, eller hvad mit træk var; sig fortryd for at tage turen tilbage.",
     "Slå med dine terninger og sig de to tal - 6 og 4 - og så hvert træk som fra og til - 13 til 7, baren til 22, 6 ud. Spørg om øjentallet, et tip, eller hvad mit træk var; sig fortryd for at tage turen tilbage."],
    ["Dig", "Emkay", "Din tur til at slå", "Dit træk", "ude: {n}", "Du vandt!", "Emkay vandt"],
    "Backgammon mod Emkay med stemmen. Felterne har numrene 1 til 24 fra din side, så et træk er bare \"13 til 7\" - \"baren til 22\", \"6 ud\". Sig slå, eller tallene på dine egne terninger. Emkay slår sine egne terninger og siger sine træk med de samme tal - spil på skærmen eller på dit eget bræt. Sig \"spil backgammon\".",
    ["spil backgammon", "slå", "13 til 7", "baren til 22", "6 ud", "hvor mange øjne", "fortryd", "spil backgammon med rigtige terninger", "vis reglerne"],
    ["Backgammon", "Spillet", "Intet gemt spil – sig spil for at starte et.", "Spillet er i gang nu.", "Spil på enheden", "Det starter på enheden.", "Start forfra", "Det gemte spil er væk.", "Smid det gemte spil væk?", "Stop spillet", "Indstillinger", "Vis billeder", "Skærmens retning", "Som skærmen står", "Stående", "Liggende", "Øjne tilbage (dig – Emkay)", "Terninger"],
    ["Dine terninger", "På skærmen", "Rigtige terninger - du siger til Emkay"],
    ["spil backgammon", "lad os spille backgammon", "start backgammon", "start backgammon forfra", "fortsæt backgammon",
     "spil (et let|et svært) backgammon", "spil backgammon (med rigtige terninger|på skærmen)", "spil backgammon (du starter|emkay starter)", "backgammon"],
    ["backgammon"])


def write_lang(code, data):
    folder = ROOT / "locale" / code
    folder.mkdir(parents=True, exist_ok=True)
    words = {k: v for k, v in data.items() if k not in ("intent", "voc")}
    (folder / "backgammon.json").write_text(json.dumps(words, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (folder / "play.intent").write_text("\n".join(data["intent"]) + "\n", encoding="utf-8")
    (folder / "backgammon_skill.voc").write_text("\n".join(data["voc"]) + "\n", encoding="utf-8")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(ROOT / "tools"))
    try:
        from i18n_more import MORE
        L.update(MORE)
    except ImportError:
        pass
    for code, data in L.items():
        write_lang(code, data)
    print("wrote", len(L), "languages")
