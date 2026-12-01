# Powerpuff Girls Z (Nintendo DS) – English translation

An unofficial fan translation of **Game de Demashita! Powerpuff Girls Z**
(Japan, 2007, Nintendo DS). This repository contains no game data: you need
your own copy of the original game.

![Title screen, story, board game and a minigame in English](screenshots/overview.png)

## Download

From the [latest release](../../releases/latest), pick either:

- **`ppgz-en-v1.1.bps`** (5 MB): a standard BPS patch for any BPS patcher,
  such as [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) in
  your browser, or Floating IPS.
- **`ppgz-en-v1.1.zip`** (0.3 MB): a much smaller patch with a Python script
  that applies it, plus a plain-text README.

Both give the same English ROM (SHA-1 `36fba2acb2d3bf277098f7f41375e8f4cad6fb85`).

## What you need

- The original ROM, unmodified:

  | | |
  |---|---|
  | File | `Game de Demashita! Powerpuff Girls Z (Japan).nds` |
  | Size | 16,777,216 bytes |
  | CRC32 | `99A6730A` |
  | MD5 | `782f68c865db471b918f3cf7efdae2c0` |
  | SHA-1 | `1cd2fdf0daf85c2aa0e0613a96a5168404652080` |

- A BPS patcher, or Python 3 for the small patch (any recent version;
  nothing else to install).

## How to apply

**BPS:** open the original ROM and `ppgz-en-v1.1.bps` in your patcher and
save the result.

**Python:**

```bash
python3 apply_ppgz_patch.py "original.nds" ppgz-en-v1.1.patch "english.nds"
```

The script checks that the ROM is the right one, applies the changes, and
verifies every changed file before writing the result. It never modifies
the original file.

**Why a script as well as the .bps?** The game keeps its
graphics in compressed archives, and changing one picture changes the whole
compressed archive. The .bps is therefore several megabytes,
made mostly of the game's own artwork. This patch stores only the bytes
that change once the archives are unpacked.

On some systems the output's checksum can differ from the reference build
(SHA-1 `36fba2acb2d3bf277098f7f41375e8f4cad6fb85`), because different zlib
versions pack the same data differently. The script verifies the unpacked
contents either way and says so.

## About this translation

This translation was made with AI: the Japanese text was translated, and the
graphics re-lettered, by an AI model (Anthropic's Claude), working under human
direction and with human testing. It has not been reviewed by a native
Japanese speaker, so some lines may be loose or wrong; corrections are
welcome.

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
- Tested in an emulator (DeSmuME) through the title, menus, a story
  introduction, board-game turns and the start of several minigames, and
  boots on a DSi with TWiLight Menu++. Party mode, the training menu, most
  minigames and the endings have not been played through.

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
