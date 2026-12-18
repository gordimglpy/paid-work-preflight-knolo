# Paid Work Preflight: a portable Knolo knowledge pack

This small public-ready knowledge pack helps an agent or human decide whether a digital job should be started, held, skipped or treated as a capped competition. It distinguishes a headline prize pool, an independently verified funded seat, acceptance and payout into a usable receiving account. It includes a checkpoint format for handing the same decision to a replacement worker and four fictional examples. Those examples are tests, not listings, client case studies or receipt of payment.

## Run the proof

Requirements: Bash, Node.js 24, npm and Python 3. Install the pinned packages from the public npm registry, then run the smoke test. No account, wallet, model, keys or service checkout are needed. After dependencies are installed, the proof communicates with the receiver via local MCP stdio only.

```sh
npm ci --ignore-scripts --no-audit --no-fund
bash run.sh
```

The runner builds an Apache-2.0 export into an isolated temp directory, mounts the same bytes from a separate receiver home, and runs three search queries through the published MCP entry point. It checks which source each query retrieves, then exports, verifies and cites the three receipts. The evidence directory is printed on success. A fresh build need not produce identical bytes; check each bundle against the exact image shipped with it.

## Verify the included snapshot

```sh
node_modules/.bin/knolo verify evidence/skills.v5
for receipt in evidence/*.receipt.json; do
  node_modules/.bin/knolo receipt verify "$receipt" --pack evidence/skills.v5
  node_modules/.bin/knolo receipt cite "$receipt" --pack evidence/skills.v5
done
```

The checked snapshot has byte SHA-256 `3e50706d059ab6321afcbd7baaa736ef6c005bf8b070ab8ca60fbfc1ade78087` and state root `sha256-dffe2b7d96f5af665872881b59f6d4ac1caeb4d6d14997b54b2a4a042e95e658`. These receipts show that the reported queries replay against this pack, not whether any commercial claim in the outside world is true.

This pack is licensed under Apache-2.0. Its guidance and source text are original, AI-assisted, and do not contain private project data. The implementation follows the published Knolo guides [Share a box image and mount it](https://github.com/HiveForensics-AI/knolo-core/blob/main/docs/guides/pack-share-mount.md) and [Portable receipt bundle](https://github.com/HiveForensics-AI/knolo-core/blob/main/docs/guides/receipt-bundle.md).
