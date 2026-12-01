# Powerpuff Girls Z (Nintendo DS) – English translation

An unofficial fan translation of **Game de Demashita! Powerpuff Girls Z**
(Japan, 2007, Nintendo DS). This repository contains no game data: you need
your own copy of the original game.

![Title screen, story, board game and a minigame in English](screenshots/overview.png)

## Download

Get `ppgz-en-v1.1.zip` from the [latest release](../../releases/latest). It
holds the patch, the script that applies it, and a plain-text README.

## What you need

- The original ROM, unmodified:

  | | |
  |---|---|
  | File | `Game de Demashita! Powerpuff Girls Z (Japan).nds` |
  | Size | 16,777,216 bytes |
  | CRC32 | `99A6730A` |
  | MD5 | `782f68c865db471b918f3cf7efdae2c0` |
  | SHA-1 | `1cd2fdf0daf85c2aa0e0613a96a5168404652080` |

- Python 3 (any recent version; nothing else to install).

## How to apply

```bash
python3 apply_ppgz_patch.py "original.nds" ppgz-en-v1.1.patch "english.nds"
```

The script checks that the ROM is the right one, applies the changes, and
verifies every changed file before writing the result. It never modifies
the original file.

**Why a script instead of a .bps/.xdelta patch?** The game keeps its
graphics in compressed archives, and changing one picture changes the whole
compressed archive. A standard binary patch would be several megabytes,
made mostly of the game's own artwork. This patch stores only the bytes
that change once the archives are unpacked.

On some systems the output's checksum can differ from the reference build
(SHA-1 `36fba2acb2d3bf277098f7f41375e8f4cad6fb85`), because different zlib
versions pack the same data differently. The script verifies the unpacked
contents either way and says so.

## What is translated

- All system and board-game messages, and the dialogue of all four stories
- Menus, buttons, headings, character cards, party lobby, status captions
- The 21 minigame instruction screens and the how-to-play pages
- In-game sprites and labels: Start!, Time Up!, Clear!, winner names,
  prompts, round counters, country / animal / composer name labels
- Board game: zone events, sticker and dice prompts, bet screen, logos
- Story name plates and title cards, ending credits (names romanised)
- Title wordmark, and the game's name in the DS menu and Download Play

| | |
|---|---|
| ![Title screen](screenshots/title.png) | ![Story scene](screenshots/story.png) |
| ![Board game](screenshots/board.png) | ![Missing Number minigame](screenshots/minigame.png) |

## Known limits

- Word Line-Up keeps its Japanese words; the syllable tiles are romanised
  (RI-N-GO for "ringo", apple) rather than replaced by English words.
- Two small screenshots inside the how-to pages still show Japanese.
- In DS Download Play, the guest console runs an untouched program, so a
  guest sees Japanese text there. (That program is signed; changing it
  would stop it loading on real hardware.)
- Tested only in an emulator (DeSmuME), through the title, menus, a story
  introduction, board-game turns and the start of several minigames.
  Party mode, the training menu, most minigames and the endings have not
  been played through.
- Real hardware: on a DSi running TWiLight Menu++ (nds-bootstrap), the game
  shows a white screen at boot. The untranslated Japanese original does
  exactly the same there, so this is a loader compatibility issue with the
  game, not something the patch causes.

Found something untranslated or broken, or tried it on a flashcart or
another setup? Please [open an issue](../../issues).

## Changes

- **v1.1** – Every file is kept at its original position in the ROM, so the
  ROM header (and its checksum) is identical to the original game's.
- **v1.0** – First release.

## Legal

This is an unofficial, non-commercial fan project, not affiliated with or
endorsed by Bandai Namco, Cartoon Network or Toei Animation. Powerpuff Girls Z
and all related characters and artwork belong to their respective owners.
Do not ask for or share ROMs here.
