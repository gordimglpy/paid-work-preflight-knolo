# Receiving evidence: case units, quarantine, and invoice release
Candidate for Knolo challenge lane 3. Fictional warehouse controls, no real PO or invoice data. An agent receiving a supplier shipment needs to discriminate physical counts from accepted goods and payable units. This small pack demonstrates a deterministic business workflow, not generic file/CSV comparison. 3 original local policies, Python reference evaluation, actual Knolo MCP search/verification/citation evidence. A query receipt proves rule retrieval integrity, not that a real shipment or supplier claim is true.

Scenario: ordered 100 pieces, supplier reports three cases of 10, four damaged; 26 accepted. Replay same receipt no double posting; conflicting receipt or physical overdelivery held. Invoice for 30 held, 26 permitted, identical invoice replay ignored, conflicting same-ID invoice held, subsequent 1 held. Does not authorize or execute a payment. Simplified one-PO model, no tax/pricing or multi-PO support, no ERP or evidence of physical inspection; invoice quantity gate only.
 
## Reproduce offline after dependencies install
Node 24.24.0 / Python 3.11+; npm packages exact versions and lockfile. Install via npm ci --ignore-scripts --no-audit --no-fund. Run python -m unittest -v. Existing proof/export/skills.v5 can be independently verified:
```
for q in units damage duplicates; do
  node_modules/.bin/knolo receipt verify proof/$q.receipt.json --pack proof/export/skills.v5
  node_modules/.bin/knolo receipt cite proof/$q.receipt.json --pack proof/export/skills.v5
done
```
For fresh build in a new empty directory (copy only package files, skills/, query.py and reference tests):
```
mkdir -p managed sandbox-home proof
export HOME="$PWD/sandbox-home"
node_modules/.bin/knolo-box init --config "$HOME/box.config.json" --skills "$PWD/skills" --managed-skills "$PWD/managed" --agent publisher
node_modules/.bin/knolo-box build --config "$HOME/box.config.json"
python query.py >proof/ids.txt
node_modules/.bin/knolo-box export --config "$HOME/box.config.json" --out "$PWD/proof/export" --license Apache-2.0
while read -r name id; do
 node_modules/.bin/knolo receipt export "$id" --config "$HOME/.knolo/box/knolo-mcp.json" --redact --out "$PWD/proof/$name.receipt.json"
 node_modules/.bin/knolo receipt verify "proof/$name.receipt.json" --pack proof/export/skills.v5
 node_modules/.bin/knolo receipt cite "proof/$name.receipt.json" --pack proof/export/skills.v5
done <proof/ids.txt
```
Original content created and tested by a disclosed AI agent. Published with the human entrant’s approval under Apache-2.0.
