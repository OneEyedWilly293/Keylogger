# Keylogger

Keylogger records terminal input and saves it to a timestamped Markdown log.

## Why this project exists

This project started as an educational exercise to understand how keyloggers work and how safeguards can limit what a recorder collects and where it stores the data. The recorder requires a foreground terminal, displays a visible recording notice, and saves each session to a local file.

## How keyloggers work

A keylogger keeps a copy of the keys you press. Say you type `hi` and then press Backspace. The text field shows `h`, and the keylogger can still have a record of all three presses. A malicious keylogger can do this quietly in the background and send what it records to someone else. [NIST glossary entry on keyloggers](https://csrc.nist.gov/glossary/term/Key_Logger) · [Microsoft Security Intelligence example](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Win32%2FKeylogger)

## Scope

Each recording is limited to the single terminal session where you launch Keylogger. This can be a standalone terminal or an IDE’s integrated terminal. Typing in the IDE editor, another terminal session, or any other app leaves the log unchanged.

## Run

Use Python 3 on Linux or macOS with an interactive terminal.

```sh
./keylogger.py
```

Recording starts on launch. The **Recent input** row shows your latest keypresses, including keys like `[Space]` and `[Backspace]`. Press `Ctrl+S` in the terminal to stop and see the log path. Each run creates a `keystrokes-*.md` file in the current directory.

![Terminal demo showing how to run Keylogger, type hello, stop with Ctrl+S, and view the saved Markdown log](docs/terminal-demo.gif)

To save the log to an existing directory on a USB drive you trust, pass that directory when launching the script.

```sh
./keylogger.py --output-dir /path/to/usb-drive
```

Each line starts with a local timestamp that includes the UTC offset, followed by the key delivered by the terminal.

```text
2026-12-02T14:30:01.123+02:00 `"h"`
2026-12-02T14:30:01.281+02:00 `"i"`
2026-12-02T14:30:01.509+02:00 `"Enter"`
```

## Real-world risks

### How attackers use keyloggers

Imagine malware is already running on your laptop. When you later type your email password into a browser, a keylogger running in the background can record those keystrokes without your knowledge. An attacker can use the captured credentials to take over the account. In 2024, the U.S. Department of Justice reported that Warzone malware had been used against victims and could record keystrokes and steal usernames and passwords. [U.S. Department of Justice case summary](https://www.justice.gov/archives/opa/pr/international-cybercrime-malware-service-dismantled-federal-authorities-key-malware-sales)

In this demo, typing `hello` into the terminal creates an entry for each key. If you switch to a browser and type the same sample text there, the log stays unchanged. The guardrail is the recorder's input source, which is limited to the terminal where you launched it.

### USB drives found in public

Someone who finds a USB stick in a parking lot might plug it in to look for its owner. In a controlled 2016 study at the University of Illinois Urbana-Champaign, researchers left 297 test drives around campus. People opened files on nearly half of them. A drive from an unknown source could contain malicious files. [TIME coverage of the campus study](https://time.com/4286467/usb-sticks-security-hackers/) · [Original study](https://doi.org/10.1109/sp.2016.26)

If you find a USB stick in public, leave it unplugged and turn it in to venue staff or security. At work, hand it to your IT team. [CISA guidance on removable media](https://www.cisa.gov/sites/default/files/publications/RisksOfPortableDevices.pdf#page=2)

### Public phone chargers and cables

USB can carry power and data. A tampered charging port or cable can try to access data on a connected phone while it charges, a risk known as *juice jacking*. In a staged demonstration, NBC News showed how a modified charging station could expose what was on a connected phone's screen. [NBC News demonstration via Euronews](https://www.euronews.com/2020/02/07/juice-jacking-why-you-should-avoid-public-phone-charging-stations-n1132046)

Skip unknown USB charging ports and cables left in public. Use your own cable with your own wall charger plugged into a standard power outlet, or charge from your own power bank. [Michigan Attorney General's consumer guidance](https://www.michigan.gov/consumerprotection/protect-yourself/consumer-alerts/id-theft-telemarketing/beware-of-juice-jacking)

## Best practices to prevent keylogging

- **Keep your device up to date.** Turn on automatic updates for your operating system, browser, and apps. Keep your device's security software enabled and up to date. [FTC guidance on software updates](https://consumer.ftc.gov/articles/protect-your-personal-information-hackers-and-scammers)
- **Check before you open or install anything unexpected.** Download apps from an official app store or the publisher's website. If you get an unexpected link or attachment, verify it with the sender using a phone number or address you already trust. [FTC guidance on malware prevention](https://consumer.ftc.gov/articles/malware-how-protect-against-detect-and-remove-it)
- **Use USB devices and charging gear you trust.** [Found USB drives](#usb-drives-found-in-public) · [Public chargers and cables](#public-phone-chargers-and-cables)

Turn on two-step verification for important accounts to limit the damage if a password is captured. It adds a second sign-in check, so a stolen password alone is less useful. [FTC guidance on two-factor authentication](https://consumer.ftc.gov/articles/use-two-factor-authentication-protect-your-accounts)

## Project documents

- [Product spec](docs/SPEC.md) defines session behavior and the log format.
- [Implementation roadmap](docs/ROADMAP.md) records the first release tasks and verification.
- [Agent instructions](AGENTS.md) describe how to work in this repository.
