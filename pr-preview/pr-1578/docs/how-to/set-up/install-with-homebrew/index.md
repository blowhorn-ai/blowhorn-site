# Install the command line with Homebrew


> Install, upgrade and remove the Blowhorn command line on a Mac with brew install blowhorn-ai/tap/blowhorn.


Install the `blowhorn` command line on a Mac with Homebrew. This installs
the command line only. The desktop app stays the signed download in
[Install the app](/docs/how-to/set-up/install-the-app/), and the two can sit side by side.

Use Homebrew when you want the command line without the app, or you
want `brew upgrade` to keep it current. If you install the app, it already
writes a `blowhorn` command into `~/.local/bin`
(see [The `blowhorn` command](/docs/how-to/set-up/install-the-app/#the-blowhorn-command)).

## Install

```bash
brew install blowhorn-ai/tap/blowhorn
blowhorn setup
```

Homebrew 7 refuses a tap it does not trust yet. If `brew install` says so,
trust the tap once, then install again:

```bash
brew tap blowhorn-ai/tap
brew trust blowhorn-ai/tap
```

`brew install` adds the tap `blowhorn-ai/tap` on its first run. It installs a
Homebrew cask, not a formula: the cask unpacks the same Developer ID signed
binaries that ship inside the app, so their signatures stay valid. It holds no
Python, and it downloads no browser. Blowhorn drives the Google Chrome you
already have.

Check the install:

```bash
blowhorn --version
```

`blowhorn setup` finishes configuration; see
[Finish setup on this computer](/docs/how-to/set-up/finish-setup/). It needs Google Chrome 142 or
newer and macOS 13 or newer, on Apple silicon or Intel
([System requirements](/docs/reference/requirements/)).

## Upgrade

```bash
brew upgrade blowhorn
```

Each desktop release updates the cask, so `brew update` then
`brew upgrade blowhorn` picks up the new version. You do not need to run
`blowhorn setup` again.

The Chrome extension connects through a small launcher. Homebrew keeps each
version in its own folder and removes the old one on upgrade, so `blowhorn
setup` writes the launcher with the version left open: it starts the newest
installed version, and only one, even while Homebrew still holds the old
version's folder during an upgrade. A launcher written by an earlier release
still names one version. Run `blowhorn setup` once after upgrading from such a
release, and the launcher is rewritten. If the extension still does not connect, see
[Fix the Chrome extension connection](/docs/how-to/troubleshoot/extension-connection/).

## If `blowhorn` does not answer after an install or upgrade

This applies to Blowhorn 3.2.2 and earlier; later versions start without
asking, whatever starts them. macOS checks a newly installed or upgraded
`blowhorn` the first time it starts. When that first start comes from the terminal you ran `brew` in,
it runs at once. When something else starts it first, such as Chrome, a
scheduled job, an SSH session or an agent, macOS asks you to confirm in a
dialog on the Mac's screen, and `blowhorn` waits, printing nothing, until
you answer.

1. Look at the Mac's own screen, through Screen Sharing if it is a remote
   Mac, and confirm the dialog about `blowhorn` or `blowhorn-host`. Each
   is asked about once per version.
2. To skip the dialog for the `blowhorn` command, run it once in the
   terminal you ran `brew` in, right after each install or upgrade:

   ```bash
   blowhorn --version
   ```

## Uninstall

```bash
brew uninstall blowhorn
```

Your settings and data stay where they were. To remove everything, see
[Uninstall Blowhorn](/docs/how-to/manage/uninstall/).

## Related

- [Install the app](/docs/how-to/set-up/install-the-app/) - the signed desktop app.
- [Update Blowhorn](/docs/how-to/manage/update-blowhorn/) - updating the app.

