# Parity translation

Parity adapts the Green translation to the original ROM layout of Japanese Pokémon Green 1.0 and 1.1. The original strict build confines its changes to original text and font allocations and the global cartridge checksum. Code, pointer targets, bank boundaries, and the save layout keep their original locations.

## Play or rebuild

Apply the BPS for your clean Japanese cartridge revision. [Patch downloads and base checksums](../README.md#play-with-a-patch)

The [Parity manifest](../translations/parity-translations.json) and Python 3 builder reproduce the original strict build for either revision. The builder selects the revision from the base ROM’s SHA-1. [Download the latest kana patches](../README.md#play-with-a-patch)

```sh
python3 translator/build-parity.py /path/to/japanese-green.gb translations/parity-translations.json green-parity.gb
```

The original five-character name fields also apply on Pokédex detail pages. The original text areas require shorter wording and some item and move abbreviations. On gym statues and in the Japanese credits, some stock kana tiles can display as Latin glyphs.

## Japanese credits and trade nicknames

The kana patches preserve the original ROM and save layouts and use a small set of rendering hooks in existing ROM space. They show the original Japanese credits and NPC trade nicknames in the party and status screens, Bill’s PC, and battles. Apply the patch directly to the clean Japanese dump for your cartridge revision. [Patch downloads](../README.md#play-with-a-patch)

For each revision, the kana build matched Japanese Green on 34 gameplay checks and all 26 credits screens. All nine NPC trade nicknames passed party, status, PC deposit and withdrawal, wild battle, and save reload checks.

## Player name selection

The current kana patches spell the player preset “Green” in the menu and in-game. The player menu uses “New” for custom names to fit the existing text space. All four player-name options were tested on revisions 1.0 and 1.1, including the full five-letter name after selection. [Earlier kana release](https://github.com/Wulf0123/pokegreen-translation/releases/tag/parity-kana-v1)

## Dialogue and battle endings

The current kana patches correct move-learning and send-out spacing, reflow dialogue around the prompt arrow, and account for the speaker names that the game adds to trainer results. They also clean up several Gym rewards and League closing scenes. The latest edits occupy existing text slots and preserve the original ROM and save layouts.

Emulator fixtures ran all 348 trainer result scripts on each revision with an eight-character speaker name, and checked 26 Gym, League, and Hall of Fame closing scenes per revision. All 26 credits screens matched the earlier verified Japanese kana build pixel for pixel. [Earlier name-selection release](https://github.com/Wulf0123/pokegreen-translation/releases/tag/parity-kana-v2)

## Status and evolution

The EXP panel clears the stray tiles next to the experience totals. Evolution messages give the original name and the evolved name their own lines, including when a Pokémon has a custom nickname. These fixes stay within the existing ROM and save layouts.

Emulator checks on each revision covered the EXP panel for all 151 species at levels 16, 99, and 100, and all 72 evolution paths. This included 52 level-up, 16 stone, and four trade evolutions, plus three additional custom nickname cases. [Earlier dialogue and battle endings release](https://github.com/Wulf0123/pokegreen-translation/releases/tag/parity-kana-v3)

## Verification

Ordinary emulator play on both Japanese revisions and both Parity builds covered starting a new game, choosing a starter, completing the first rival battle, Route 1 encounters, delivering Oak's parcel, opening the Pokédex, and buying a Monster Ball for 200 yen. The same events, inventory changes, and purchase totals were observed. Pokédex heights and weights retain the Japanese metric units.

Parity also matched each Japanese revision on 34 targeted regression checks, including the GoldBadge shop behavior in 1.0 and the original Whirlwind border overflow. The checks cover the scenarios tested. A complete playthrough remains open.
