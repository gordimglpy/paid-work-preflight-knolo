# Receiving note identity and duplicate detection
Fictional warehouse policy RI-3: receipt_id identifies a receiving event. Repeating an identical event is an idempotent replay and must not increase accepted units. Repeating an existing receipt_id with different contents holds for reconciliation; it must not overwrite or increment the posted quantity. Receipt identity is independent of shipment date and SKU.

Fictional warehouse policy RI-3 also applies to invoice event identity: a nonblank invoice_id cannot be applied twice. Same identifier and unchanged SKU/quantity means replay, changed SKU/quantity means hold. Blank receipt or invoice identities hold before ledger mutation.
