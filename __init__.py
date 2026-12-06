# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Backgammon against Emkay, by voice.

"Play backgammon" - the points are numbered 1 to 24 from your side, so a
move is just "13 to 7"; "bar to 22", "6 off". Say roll, or the two numbers
you rolled on real dice. Emkay rolls its own dice on the screen and says
its moves in the same numbers - play on the screen, or on your own board
and move Emkay's checkers as it says. Easy, normal and hard. The game is
saved as you go - also for your other devices with My Emkay. Made for
Emkay, works on any OpenVoiceOS."""
from .boardgame import BoardGameSkill, normalize
from .engine import EMKAY, YOU, Game, new_game, pips, state
from .picture import compose


class BackgammonSkill(BoardGameSkill):
    WORDS = "backgammon.json"
    VOC = "backgammon_skill"
    BUS = "backgammon"
    URI = "backgammon:game"
    ICON = "https://raw.githubusercontent.com/emkay-voice/ovos-skill-backgammon/main/icon.png"
    BACKGROUND = "#12161c"
    DEFAULTS = {"pictures": True, "layout": "auto", "dice": "screen"}

    def _said(self, utterance, key):
        said = f" {normalize(utterance)} "
        return any(f" {normalize(w)} " in said for w in self._words().get(key, []))

    def _choice(self, utterance, key):
        said = f" {normalize(utterance)} "
        for name, spoken in self._words().get(key, {}).items():
            if any(f" {normalize(w)} " in said for w in spoken):
                return name
        return None

    def wants_new(self, utterance):
        return bool(utterance) and bool(self._choice(utterance, "levels") or self._said(utterance, "emkay_first")
                                         or self._said(utterance, "real_dice") or self._said(utterance, "screen_dice"))

    def new_game(self, utterance=""):
        real = self.setting("dice") == "real"
        if utterance and self._said(utterance, "real_dice"):
            real = True
        if utterance and self._said(utterance, "screen_dice"):
            real = False
        first = EMKAY if utterance and self._said(utterance, "emkay_first") else YOU
        return new_game(self._choice(utterance, "levels") or "normal", first, real)

    def make_game(self, g):
        return Game(g, self._words())

    def picture(self, game, portrait):
        return compose(game.g, game.words, game.words["title"], portrait=portrait)

    def panel_status(self, g):
        words = self._words()
        you, me = pips(state(g))
        return {"pips": f"{you} – {me}", "dice_kind": words.get("cp_dice", {}).get("real" if g.get("real") else "screen", "")}
