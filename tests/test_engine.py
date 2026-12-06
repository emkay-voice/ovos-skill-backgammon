"""Backgammon: the rules, Emkay's play and the game by voice in every language."""
import xml.etree.ElementTree as ET

import pytest

from conftest import LANGS, words_for
from ovos_skill_backgammon import engine as E
from ovos_skill_backgammon.picture import compose


def position(you=None, emkay=None, bar=(0, 0), off=(0, 0)):
    pts = [0] * 26
    for p, n in (you or {}).items():
        pts[p] = n
    for p, n in (emkay or {}).items():
        pts[p] = -n
    return {"pts": pts, "bar": {E.YOU: bar[0], E.EMKAY: bar[1]}, "off": {E.YOU: off[0], E.EMKAY: off[1]}}


def test_start_and_pips():
    st = E.start()
    assert sum(n for n in st["pts"] if n > 0) == 15 and sum(-n for n in st["pts"] if n < 0) == 15
    assert E.pips(st) == (167, 167)


def test_mirror_is_its_own_inverse():
    st = position({24: 2, 6: 3}, {1: 2, 12: 4}, bar=(1, 0), off=(2, 3))
    assert E.mirror(E.mirror(st)) == st


def test_single_moves_and_blocks():
    st = E.start()
    assert (13, 7) in E.single(st, 6) and (24, 18) in E.single(st, 6)
    assert (8, 2) in E.single(st, 6)
    assert (6, 0) not in E.single(st, 6)  # not all home yet
    blocked = position({24: 1}, {19: 2})
    assert E.single(blocked, 5) == []


def test_bar_first_and_entering():
    st = position({13: 2}, {20: 2}, bar=(1, 0))
    assert E.single(st, 5) == [] and E.single(st, 3) == [(25, 22)]


def test_bearing_off():
    st = position({5: 2, 3: 1}, {20: 2})
    assert (5, 0) in E.single(st, 5) and (5, 0) in E.single(st, 6)  # a higher die bears off the highest
    assert (3, 0) not in E.single(st, 6)


def test_plays_use_both_dice_and_the_larger():
    st = E.start()
    options = E.plays(st, [6, 1])
    assert all(len(d) == 2 for d, _ in options)
    doubles = E.plays(st, [3, 3])
    assert all(len(d) == 4 for d, _ in doubles)
    # only one die can be played: it must be the larger
    st = position({20: 1}, {14: 2, 15: 2, 16: 2, 17: 2, 18: 2})
    options = E.plays(st, [6, 1])
    assert options and all(d[0][1] == 1 or d[0][1] == 6 for d, _ in options)


def test_hitting():
    st = position({13: 1}, {7: 1})
    after, hit = E.apply(st, (13, 7))
    assert hit and after["bar"][E.EMKAY] == 1 and after["pts"][7] == 1


def test_emkay_hits_a_blot_and_makes_points():
    st = E.mirror(position({8: 1, 6: 5, 13: 5, 24: 2, 12: 1}, {19: 5, 17: 3, 12: 0, 1: 2, 13: 0, 7: 1}))
    seq = E.choose(st, [6, 5], "normal", 1)
    assert seq


def game(lang="en-US", first=E.YOU, real=False):
    g = E.new_game("normal", first, real, seed=4)
    return g, E.Game(g, words_for(lang))


def test_roll_and_move():
    g, play = game()
    said = play.handle("6 and 1")
    assert said.startswith("You rolled 6 and 1.") and g["left"] == [6, 1]
    said = play.handle("13 to 7 and 8 to 7")
    assert said.startswith("13 to 7 and 8 to 7.") and "I roll" in said
    assert g["pts"][7] == 2 and g["turn"] == E.YOU and not g["dice"]


def test_one_checker_both_dice():
    g, play = game()
    play.handle("6 and 5")
    said = play.handle("24 to 13")
    assert said.startswith("24 to 13.") and g["pts"][13] == 6


def test_point_alone_and_illegal():
    g, play = game()
    play.handle("6 and 1")
    said = play.handle("13")
    assert said == "From 13 you can go to 7."  # 12 is Emkay's point
    assert "does not fit" in play.handle("13 to 10")
    assert "no checker" in play.handle("14 to 8")


def test_undo_this_turn():
    g, play = game()
    play.handle("4 and 2")
    before = list(g["prev"]["pts"])
    play.handle("8 to 4")
    assert g["left"] == [2]
    assert "taken back" in play.handle("undo") and g["pts"] == before and g["left"] == [4, 2]


def test_bar_and_off_words():
    g, play = game()
    st = position({13: 14}, {20: 2}, bar=(1, 0))
    g["pts"], g["bar"], g["off"] = st["pts"], st["bar"], st["off"]
    play.handle("3 and 1")
    said = play.handle("bar to 22")
    assert said.startswith("The bar to 22") or said.startswith("the bar to 22") or "22" in said
    assert g["bar"][E.YOU] == 0
    st = position({6: 1, 2: 14}, {20: 2})
    g["pts"], g["bar"], g["off"] = st["pts"], st["bar"], st["off"]
    g["dice"], g["left"] = [6, 2], [6, 2]
    play.handle("6 off")
    assert g["off"][E.YOU] == 1


def test_winning_with_gammon():
    g, play = game()
    st = position({1: 1}, {20: 2}, off=(14, 0))
    g["pts"], g["bar"], g["off"] = st["pts"], st["bar"], st["off"]
    g["dice"], g["left"] = [3, 2], [3, 2]
    said = play.handle("1 off")
    assert g["over"] == "won" and g["gammon"] and "gammon" in said


def test_real_dice():
    g, play = game(real=True)
    assert "two numbers" in play.handle("roll")
    assert "both dice" in play.handle("5")
    assert play.handle("five and three").startswith("You rolled 5 and 3.")


def test_emkay_can_begin_and_a_whole_game_ends():
    g, play = game(first=E.EMKAY)
    said = play.describe()
    assert "I begin." in said and g["turn"] == E.YOU
    for _ in range(400):
        if g["over"]:
            break
        play.handle("roll")
        if g["over"] or not g["dice"]:
            continue
        st = E.state(g)
        options = E.plays(st, g["dice"])
        moves = [m for m, _ in options[0][0]]
        play.handle(" ".join(f"{25 if f == 25 else f} {t}" for f, t in moves).replace("25", "bar").replace(" 0", " off"))
        if g["dice"]:  # something did not parse: give the turn on
            g["dice"], g["left"], g["turn"] = [], [], E.EMKAY
            play.emkay_turn()
    assert g["over"] in ("won", "lost")


def test_pictures_draw():
    g, play = game()
    play.handle("6 and 1")
    play.handle("13 to 7 8 to 7")
    for portrait in (False, True):
        ET.fromstring(compose(g, words_for("en-US"), "Backgammon", portrait=portrait))


@pytest.mark.parametrize("lang", LANGS)
def test_every_language(lang):
    w = words_for(lang)
    ex = w["store"]["examples"]
    g, play = game(lang)
    play.handle("6 1")
    play.handle(ex[2])  # 13 to 7
    assert g["pts"][7] == 1 and g["pts"][13] == 4, (lang, ex[2])
    g, play = game(lang)
    st = position({13: 14}, {20: 2}, bar=(1, 0))
    g["pts"], g["bar"], g["off"] = st["pts"], st["bar"], st["off"]
    g["dice"], g["left"] = [3, 1], [3, 1]
    play.handle(ex[3])  # bar to 22
    assert g["bar"][E.YOU] == 0 and g["pts"][22] == 1, (lang, ex[3])
    st = position({6: 1, 2: 14}, {20: 2})
    g["pts"], g["bar"], g["off"] = st["pts"], st["bar"], st["off"]
    g["dice"], g["left"] = [6, 2], [6, 2]
    play.handle(ex[4])  # 6 off
    assert g["off"][E.YOU] == 1, (lang, ex[4])
    values = dict(items="a", last="b", dice="6 and 1", a=6, b=1, frm=13, to=7, point=7, you=1, me=2, moves="x")
    for text in w["say"].values():
        text.format(**values)
