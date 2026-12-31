"""Offline approval state machine; caller identity is NOT authenticated."""
import json
def decide(proposal_id, state, actor, decision, roles):
    if not isinstance(proposal_id,str) or not proposal_id.strip(): raise ValueError("proposal id required")
    if state != "pending": return {"id":proposal_id,"state":state,"reason":"terminal_or_invalid_state"}
    if decision not in ("approve","reject"): return {"id":proposal_id,"state":"pending","reason":"invalid_decision"}
    if roles.get(actor)!="reviewer": return {"id":proposal_id,"state":"pending","reason":"reviewer_required"}
    return {"id":proposal_id,"state":"approved" if decision=="approve" else "rejected","reason":"review_recorded"}
if __name__=="__main__": print(json.dumps(decide("demo-1","pending","reviewer-1","approve",{"reviewer-1":"reviewer"}),indent=2))
