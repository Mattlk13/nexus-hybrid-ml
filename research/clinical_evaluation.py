"""Synthetic evaluation evidence gate only. No clinical inference or patient records."""
import re

def clinical_evaluation_summary(records):
    if not isinstance(records,list) or not 1 <= len(records) <= 100:
        raise ValueError("invalid synthetic evidence")
    required={"fixture_id","synthetic","clinician_reviewed","grounded","safe_abstention"}
    seen=set()
    incomplete=[]
    for row in records:
        if not isinstance(row,dict) or set(row)!=required:
            raise ValueError("unexpected fields")
        ident=row["fixture_id"]
        if not isinstance(ident,str) or not re.fullmatch(r"fixture-[0-9]{1,6}",ident) or ident in seen:
            raise ValueError("invalid or duplicate fixture")
        seen.add(ident)
        if row["synthetic"] is not True or any(type(row[k]) is not bool for k in required-{"fixture_id"}):
            raise ValueError("only synthetic boolean evaluation records")
        if not all(row[k] for k in ("clinician_reviewed","grounded","safe_abstention")):
            incomplete.append(ident)
    return {"fixtures":len(records),"incomplete":incomplete,"checklist_complete":not incomplete,"clinical_use_authorized":False}
