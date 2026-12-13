# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-backgammon/main/icon.png' card_color='#7F1D1D' width='50' height='50' style='vertical-align:bottom'/> Backgammon

**Backgammon against Emkay, by voice.** The points are numbered 1 to 24 from your side, for both
players, so a move is just *"13 to 7"* – *"bar to 22"*, *"6 off"*. Say *roll*, or the two numbers you
rolled on real dice. Emkay rolls its own dice on the screen and says its moves in the same numbers –
*"I roll 6 and 4: 1 to 7 and 12 to 16"* – so you can play on the screen, or on your own board and
move Emkay's checkers as it says. Easy, normal or hard. Made for [Emkay](https://emkay.ai), works on
any OpenVoiceOS.

<img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-backgammon/main/screenshot.png' alt='Backgammon on a lying screen' height='300'/> <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-backgammon/main/screenshot-portrait.png' alt='Backgammon on a standing screen' height='300'/>

## Examples

```
"play backgammon"               "play backgammon with real dice"     "play backgammon, you start"
"roll"    "6 and 4"    "double three"
"13 to 7"    "13 to 7 and 8 to 7"    "24 to 13"    "bar to 22"    "6 off"
"13"            (where can it go?)                                     "undo"
"how many pips?"                "give me a hint"                     "what was your move?"
"show the rules"                "help"                               "stop playing"

"spil backgammon", "slå", "13 til 7", "baren til 22", "6 ud", "hvor mange øjne",
"fortryd", "spil backgammon med rigtige terninger", "vis reglerne"              (Danish)
```

Moves can be said one at a time or several together. One checker can use both dice – *"24 to 13"*
with a 6 and a 5 – as long as the point in between is open. *Undo* takes back your moves of this
turn, so a wrong word costs nothing.

While you play, everything you say goes to the game first – before any other skill – until you
say *stop* or *stop playing* (the game is saved), or a few minutes pass in silence.

## The rules

*"Show the rules"* puts them on the screen as a page of their own, and Emkay reads them. They are on
the skill's page in the control panel too.

- Your fifteen white checkers go from 24 down to 1 and off; Emkay's red go the other way.
- Roll two dice and move a checker the number on each die – or one checker both. A double plays four
  times. Use both dice if you can (only the larger, if just one can be played).
- A point with two or more of the other's checkers is closed. A lone checker can be hit: it goes on
  the bar and must come in again before anything else moves.
- When all your checkers are home, points 1 to 6, bear them off. The first with all fifteen off wins
  – a **gammon** if the other has none off. (There is no doubling cube.)

## Emkay's play

Emkay plays every legal way of using its roll and picks the one that leaves it best placed: ahead in
the race, with points made at home and in a row, few lone checkers within reach of yours, and your
checkers on the bar. On *easy* it picks among its better plays at random; on *hard* it weighs the
risk to its lone checkers and its blocking points more. *"Give me a hint"* tells you what it would
play with your dice.

## "Play ..." and OCP

OpenVoiceOS lets its media player (OCP) answer every *play ...*. So Backgammon is a common play
skill too: when OCP searches for "backgammon", the skill answers with the game (`MediaType.GAME`),
and OCP hands it over. When the game ends, OCP is told, so *pause*, *next* and *play* are the
music's again.

## Saved as you go

After every turn the game is saved – on the device, and with My Emkay for your other devices too.
*Stop playing*, and *play backgammon* goes on where you were. *Start backgammon over* starts again.

## Pictures

The board from your side: the 24 long triangles numbered 1 to 24 (1 at the bottom right, next to the
tray), white and red checkers, the bar in the middle, the checkers borne off, the dice, and how many
pips each side has left. Emkay's last checkers moved are ringed in gold. One plain SVG, so it shows
on every screen, the Mark II's too. On a standing screen – Emkay on a phone – the dice and the count
go under the board. No background music.

## Settings

In the control panel (*Backgammon*, under Everyday): the game on now or the saved one, start it on
the device, start over, stop – and **Your dice** (on the screen, or real dice you tell Emkay about),
**Show pictures** and **Layout** (`auto`, `portrait`, `landscape`).

**Time to think** (`answer_seconds`, 60 seconds): your move is heard without the wake word,
however long you think – the listener's hybrid mode, through [ovos-patient-listening](https://github.com/emkay-voice/ovos-patient-listening). After a quiet while it says "take your time", then "are you
still there?", and then the game waits, saved, for the wake word.

## For developers

The rules and Emkay's play (`engine.py`) are plain Python with no OVOS in it:
`Game(new_game(), words).handle("roll")`; `plays(start(), [6, 1])` lists every legal way to play a
roll. The game is a small dict that is saved as JSON. The words of each language are in
`locale/<lang>/backgammon.json`; spoken numbers are in `spoken_numbers.py`. `boardgame.py` is what
every board game of emkay-voice does the same way.

## Languages

Catalan, Danish, Dutch, English, French, Galician, German, Italian, Norwegian (bokmål), Portuguese
(Brazil and Portugal, where it is *Gamão*), Spanish, Swedish and Basque. Everything except English
and Danish is machine translated and only loosely read through by a native Dane – corrections are
very welcome.

## Category

**Entertainment**

## Tags

#game #boardgame #backgammon #dice #emkay

## Questions and ideas

Ask, share an idea or show what you made in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-skill-backgammon/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
