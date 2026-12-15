# philschmidd/veyra-wallet

来源: https://github.com/philschmidd/veyra-wallet

---

Veyra — A cryptocurrency wallet prototype featuring post-quantum ML-DSA-65 signatures, AES-256 encryption, and a privacy-focused architecture.

## README 摘录

<p align="center"><img src="brand/mark.svg" width="68" alt="Veyra logo"></p>

# Veyra

**A local wallet simulator with post-quantum transaction signatures.** Explore a six-asset portfolio, sign a simulated transfer, and verify the resulting receipt with ML-DSA-65.

> [!WARNING]
> This is an unaudited prototype. All balances, prices, addresses and transfers are simulated. Never send real funds or enter an existing wallet secret.

![Veyra dashboard showing the simulated portfolio, post-quantum signing status, assets and activity](docs/overview.png)

## Try it

Open the standalone `index.html` from a completed build in a modern browser. A fresh temporary wallet opens with demo assets. No account, API key or network connection is needed for the built file.

1. Choose **Send**, enter `0.01` BTC and select a demo contact.
2. Review the recipient and amount, then select **Sign & confirm**. Choose **Verify signature** in the receipt.
3. Try **Swap** for a fixed-price conversion or **Receive** for a simulated 100 USDC credit. Only your own local ledger changes.
4. Choose **Save wallet** to keep this wallet after reloading. Set a new demo-only password, then open **Security → Download backup**.
5. Choose **Lock wallet** to end the session. Unlock with the same password. **Restore from backup** replaces the current wallet after confirmation.

The portfolio chart is illustrative. The four entries marked **Sample** do not affect balances. New entries marked **Signed** include verifiable receipts.

## Build from source

Use Node.js 22.12 or newer and npm.

```sh
npm ci
npm run dev
```

Open the local URL printed by Vite. For a single portable HTML file, run the checks and build.

```sh
npm run check
```

Open `dist/index.html` directly or use `npm run preview`. Browser storage is scoped to where you open the wallet. Back up before switching locations.

## Test

```sh
npm test
npm run build
npx playwright install chromium
npm run test:e2e
```

Unit tests cover amounts, transaction rules, signing, replay, and encrypted snapshots. Browser tests exercise the built file, including mobile layouts. GitHub Actions also builds the standalone app as a workflow artifact.

## Project guide

| Path | Contents |
| --- | --- |
| [src/core](src/core) | Ledger, fixed quotes, signatures and vault |
| [src/ui](src/ui) | Responsive React screens, charts and dialogs |
| [brand](brand) | Logo, wordmark and color palette |
| [docs/architecture.md](docs/architecture.md) | Data model and command-line receipt verification |
| [SECURITY.md](SECURITY.md) | Security assumptions and limitations |
| [Mobile preview](docs/mobile.png) | Narrow screen layout |

Built with TypeScript, React, Vite, [noble post-quantum](https://github.com/paulmillr/noble-post-quantum), Lucide, Inter and qrcode.react. The offline build includes third-party notices.

