from dataclasses import dataclass
@dataclass(frozen=True)
class Receipt:
    rid:str
    sku:str
    cases:int
    damaged_units:int
class Ledger:
    def __init__(self,ordered,units):
        if not ordered or any(not isinstance(k,str) or not k.strip() or type(v)!=int or v<=0 for k,v in ordered.items()): raise ValueError("invalid PO quantity")
        self.ordered=ordered.copy(); self.units=units.copy(); self.events={}; self.invoice_events={}; self.accepted={k:0 for k in ordered};self.invoiced={k:0 for k in ordered}
    def receive(self,r):
        if not isinstance(r.rid,str) or not r.rid.strip():return ("HOLD","RI-3")
        if r.rid in self.events:
            return ("REPLAY","RI-3") if self.events[r.rid]==r else ("HOLD","RI-3")
        u=self.units.get(r.sku,0)
        if r.sku not in self.ordered or type(u)!=int or u<=0 or type(r.cases)!=int or r.cases<=0:
            return ("HOLD","RU-1")
        physical=r.cases*u
        if type(r.damaged_units)!=int or not 0<=r.damaged_units<=physical:
            return ("HOLD","RD-2")
        accepted=physical-r.damaged_units
        # Outstanding accepted quantities; a physical short may arrive as follow-up.
        if physical>self.ordered[r.sku]-self.accepted[r.sku]:
            return ("HOLD","RU-1")
        self.events[r.rid]=r; self.accepted[r.sku]+=accepted
        return ("POST","RD-2")
    def invoice(self,iid,sku,qty):
        if not isinstance(iid,str) or not iid.strip():return ("HOLD","RI-3")
        if iid in self.invoice_events:
            return ("REPLAY","RI-3") if self.invoice_events[iid]==(sku,qty) else ("HOLD","RI-3")
        if sku not in self.accepted or type(qty)!=int or qty<=0 or qty>self.accepted[sku]-self.invoiced[sku]:
            return ("HOLD","RD-2")
        self.invoice_events[iid]=(sku,qty);self.invoiced[sku]+=qty;return ("PAYABLE","RD-2")
