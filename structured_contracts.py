"""Independent opt-in contract checks; original attributed evaluator is unchanged."""
import hashlib
import json
import math

TYPES = {"string": str, "integer": int, "number": (int,float), "boolean": bool, "object": dict, "array": list}


def strict_loads(text):
    def unique(pairs):
        result = {}
        for k,v in pairs:
            if k in result:
                raise ValueError("duplicate key")
            result[k] = v
        return result

    def reject(value):
        raise ValueError("nonfinite constant")
    obj = json.loads(text, object_pairs_hook=unique, parse_constant=reject)
    json.dumps(obj, allow_nan=False)
    return obj


def score_contract(contract, response):
    """Check a flat object contract, not full JSON Schema or semantic correctness."""
    if not isinstance(contract, dict) or any(not isinstance(k,str) or not isinstance(v,str) or v not in TYPES for k,v in contract.items()):
        raise ValueError("Invalid contract")
    if response is None:
        return {"status":"missing"}
    if not isinstance(response,str):
        return {"status":"invalid_response"}
    if len(response)>50000:
        return {"status":"oversized_response"}
    try:
        obj = strict_loads(response)
    except (ValueError,TypeError,RecursionError):
        return {"status":"invalid_json"}
    if not isinstance(obj,dict):
        return {"status":"not_object"}
    missing = sorted(set(contract)-set(obj))
    extra = sorted(set(obj)-set(contract))
    wrong = []
    for key in sorted(set(contract)&set(obj)):
        expected = TYPES[contract[key]]
        valid = type(obj[key]) in expected if isinstance(expected,tuple) else type(obj[key]) is expected
        if not valid:
            wrong.append(key)
    return {"status":"pass" if not (missing or extra or wrong) else "contract_mismatch",
            "missing_fields":missing,"extra_fields":extra,"wrong_types":wrong}


def evaluate_contracts(contracts, responses):
    if not isinstance(contracts,dict) or not isinstance(responses,dict) or set(responses)-set(contracts):
        raise ValueError("Expected matching ID-keyed objects")
    rows = [{"id":cid,**score_contract(spec,responses.get(cid))} for cid,spec in sorted(contracts.items())]
    fingerprint = hashlib.sha256(json.dumps(contracts,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()
    return {"contract_version":"flat-object-v1","contracts_sha256":fingerprint,
            "total":len(rows),"passed":sum(r["status"]=="pass" for r in rows),"cases":rows,
            "source":"supplied responses; provenance unverified"}


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--contracts",type=Path,required=True)
    p.add_argument("--responses",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    report=evaluate_contracts(strict_loads(a.contracts.read_text(encoding="utf-8")),
                              strict_loads(a.responses.read_text(encoding="utf-8")))
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n",encoding="utf-8")
