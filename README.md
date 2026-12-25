# Pokémon Green Translation

Three English translations for the Japanese Game Boy release of Pokémon Green. Each has patches for cartridge revisions 1.0 and 1.1.

## Choose a translation

- [Green translation](translations/green-translations.json) follows the Japanese style, names, and wording, including Green’s original Pokédex descriptions.
- [EN-matched translation](translations/en-matched-translations.json) takes its names, dialogue, and Pokédex wording from the later official English releases, primarily U.S. Pokémon Red.
- [Parity translation](translations/parity-translations.json) adapts the Green wording to the original Japanese ROM layout. It keeps code, pointer targets, and bank layouts at their original addresses. [Parity notes](translator/parity.md)

## Play with a patch

Use a BPS patcher with your clean Japanese Pokémon Green cartridge dump. Choose the patch for your translation and cartridge revision, and open the patched copy in your emulator.

| Translation | Green 1.0 | Green 1.1 |
| --- | --- | --- |
| Green | [green-translations-v1.0.bps](patches/green-translations-v1.0.bps?raw=true) | [green-translations-v1.1.bps](patches/green-translations-v1.1.bps?raw=true) |
| EN-matched | [en-matched-translations-v1.0.bps](patches/en-matched-translations-v1.0.bps?raw=true) | [en-matched-translations-v1.1.bps](patches/en-matched-translations-v1.1.bps?raw=true) |
| Parity with Japanese kana | [green-parity-kana-v1.0-status-evolution-fix.bps](patches/green-parity-kana-v1.0-status-evolution-fix.bps?raw=true) | [green-parity-kana-v1.1-status-evolution-fix.bps](patches/green-parity-kana-v1.1-status-evolution-fix.bps?raw=true) |
| Parity (original strict build) | [parity-translations-v1.0.bps](patches/parity-translations-v1.0.bps?raw=true) | [parity-translations-v1.1.bps](patches/parity-translations-v1.1.bps?raw=true) |

Parity with Japanese kana restores the credits and original NPC trade nicknames. The current patches fix the EXP panel and evolution message spacing, and include the earlier fixes for move-learning messages and battle endings. [Parity notes](translator/parity.md#status-and-evolution)

If you’re unsure which revision you have, check your clean dump’s SHA-1.

| Cartridge revision | SHA-1 |
| --- | --- |
| Green 1.0 | `82c0eef40a5e2423699d9fd8ba15dfaa8b51d196` |
| Green 1.1 | `4b97cd44aa3f0dd290bfe7b3ac17b7bd8270897b` |

## Download the translation tool

Use the Workbench to edit the Green and EN-matched translations, compare them with U.S. Red or original Green, and export your own patch. Parity uses a fixed-address manifest with a separate builder.

[Download GameKit Translation Workbench](https://github.com/Wulf0123/gamekit-translation-workbench/releases/latest) · [Green setup instructions](translator/README.md)

## Credits and rights

This is an independent, noncommercial fan translation. Pokémon, its trademarks, and the original game material belong to their respective rights holders. Any rights claimed by this project are limited to its original contributions. Use the patches with a lawfully obtained copy of Japanese Pokémon Green.

The Workbench uses the Japanese Green and U.S. Red disassemblies maintained by their respective contributors. [Narishma-gb/pokegreen](https://github.com/Narishma-gb/pokegreen) · [pret/pokered](https://github.com/pret/pokered) · [Workbench dependency notices](translator/README.md#bundled-software)

Pokémon Legacy and other fan projects provide examples of distributing patches for copies supplied by players. [Yellow Legacy](https://pokemonlegacy.com/yellow-legacy/download) · [Crystal Legacy](https://pokemonlegacy.com/crystal-legacy/download) · [Emerald Legacy](https://pokemonlegacy.com/emerald-legacy/download) · [pokejp](https://github.com/digita-LUNA/pokejp#downloading-and-playing) · [Shin Pokémon](https://github.com/jojobear13/shinpokered#legal-mumbo-jumbo)

U.S. copyright law treats translations as derivative works. GitHub handles copyright complaints through its DMCA process. [U.S. Copyright Office guide](https://www.copyright.gov/circs/circ14.pdf) · [Pokémon Support’s guidance](https://support.pokemon.com/hc/en-us/articles/360000634094-Can-I-use-Pok%C3%A9mon-images-or-materials) · [GitHub’s DMCA policy](https://docs.github.com/en/site-policy/content-removal-policies/dmca-takedown-policy)
