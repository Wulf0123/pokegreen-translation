# Pokémon Green setup for GameKit Translation Workbench

Download the standalone Workbench for your platform and follow its installation instructions. [GameKit downloads](https://github.com/Wulf0123/gamekit-translation-workbench/releases/latest) · [Workbench guide](https://github.com/Wulf0123/gamekit-translation-workbench#readme)

## Prepare the disassemblies

From the project folder, run these commands in Terminal on Mac or **MSYS2 UCRT64** on Windows.

```sh
git clone --config core.autocrlf=false https://github.com/Narishma-gb/pokegreen.git pokegreen
git -C pokegreen checkout --detach 953f41b34108621b2bf13c3b1e53abfc9c3e5aec

git clone --config core.autocrlf=false https://github.com/pret/pokered.git pokered-us
git -C pokered-us checkout --detach 1982c0c7c5fee5ce28c6e3406cca1f4dc6b2b9c7
```

Download the Green setup patch, open GameKit, and click **Prepare Green**. Select the downloaded patch when prompted. If you put a checkout elsewhere, click **Choose** on that source card first. [Download green-workbench-overlay.patch](https://github.com/Wulf0123/pokegreen-translation/releases/download/v1.0.0/green-workbench-overlay.patch)

### EN-matched wording or a Green 1.1 build

The prepared checkout builds the Green translation for revision 1.0 by default. Keep a separate prepared checkout for each variant or revision you edit regularly. Place the source patches you need in the project folder next to `pokegreen`.

- For **EN-matched**, apply the source overlay that supplies the localized Pokédex detail names and descriptions. [Download en-matched-source.patch](https://github.com/Wulf0123/pokegreen-translation/releases/download/v1.0.0/en-matched-source.patch)
- For **Green 1.1**, apply the revision build patch to either prepared translation checkout. [Download green-v1.1-build.patch](https://github.com/Wulf0123/pokegreen-translation/releases/download/v1.0.0/green-v1.1-build.patch)

Run the command for each patch you need in the project folder. If you need both, apply them in the order shown.

```sh
git -C pokegreen apply ../en-matched-source.patch
git -C pokegreen apply ../green-v1.1-build.patch
```

Choose your prepared Green checkout in the Workbench and click **Scan disassemblies** again.

## Import, test, and export

1. Under **Translation files**, click **Import** and choose [green-translations.json](../translations/green-translations.json?raw=true) or [en-matched-translations.json](../translations/en-matched-translations.json?raw=true). Leave **Match Red casing** off to use the casing from the file.
2. Edit in **Strings** and use the byte and screen-width counters to check the fit. Click **Export** under **Translation files** to save your edits as JSON.
3. Click **Build**. After configuring the optional runner, use **Build & play** or compare with **U.S. Red** or **Original Green** in **Run**. Use the arrow keys to move, **Z** for A, **X** for B, and **Enter** for Start. Pick an existing save or **New game** from the runner’s **Save** menu.
4. Click **Stop** to close the games and flush save RAM. Choose **Export ROM & patch** to create a BPS patch for the revision set up in your checkout.

## Bundled software

The standalone Workbench documents its bundled software and optional PyBoy setup in its own repository. [Workbench dependency notices](https://github.com/Wulf0123/gamekit-translation-workbench#third-party-software)
