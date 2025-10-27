#!/usr/bin/env python3
import argparse, json, os, sys, glob
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
HANDOFF_DIR = ROOT / ".zencoder" / "handoffs"
INPUT_DIR = ROOT / ".zencoder" / "input-requests"
HANDOFF_DIR.mkdir(parents=True, exist_ok=True)
INPUT_DIR.mkdir(parents=True, exist_ok=True)

def write_handoff(args):
    now = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
    name = f"{now}__Phase_{args.phase.replace('.', '')}__agent-{args.agent}.json"
    doc = {
        "handoff_id": f"{now}-Phase_{args.phase}-agent_{args.agent}",
        "phase": args.phase,
        "title": args.title,
        "agent": args.agent,
        "started_at": datetime.utcnow().isoformat()+"Z",
        "ended_at": datetime.utcnow().isoformat()+"Z",
        "actions": args.actions or [],
        "decisions": args.decisions or [],
        "artifacts": args.artifacts or [],
        "status": args.status,
        "next_phase": args.next_phase,
        "next_actions": args.next_actions or [],
        "risks": args.risks or [],
        "links": {
            "registry": ".zencoder/phase-registry/REGISTRY_INDEX.md",
            "truth_doc": f".zencoder/phase-registry/Phase_{args.phase.replace('.', '')}.md"
        }
    }
    out = HANDOFF_DIR / name
    out.write_text(json.dumps(doc, indent=2))
    print(str(out))

def latest_handoff(args):
    files = sorted(HANDOFF_DIR.glob("*.json"))
    if not files:
        print("No handoffs found.", file=sys.stderr)
        sys.exit(1)
    print(files[-1].read_text())

def input_request(args):
    now = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")
    slug = args.title.lower().strip().replace(" ", "_")
    name = f"{now}-Phase_{args.phase.replace('.', '')}-{slug}.json"
    doc = {
        "request_id": f"{now}-Phase_{args.phase}-{slug}",
        "phase": args.phase,
        "title": args.title,
        "requested_by": args.requested_by,
        "requested_at": datetime.utcnow().isoformat()+"Z",
        "input_type": args.input_type,
        "details": args.details,
        "expected_path": args.expected_path,
        "status": "pending",
        "provided_at": None,
        "provided_by": None,
        "notes": ""
    }
    out = INPUT_DIR / name
    out.write_text(json.dumps(doc, indent=2))
    print(str(out))

def input_list(args):
    files = sorted(INPUT_DIR.glob("*.json"))
    rows = []
    for f in files:
        try:
            data = json.loads(f.read_text())
        except Exception:
            continue
        if args.status and data.get("status") != args.status:
            continue
        if args.phase and data.get("phase") != args.phase:
            continue
        rows.append({
            "file": str(f),
            "phase": data.get("phase"),
            "title": data.get("title"),
            "status": data.get("status"),
            "expected_path": data.get("expected_path"),
            "requested_by": data.get("requested_by"),
            "requested_at": data.get("requested_at"),
            "provided_by": data.get("provided_by"),
            "provided_at": data.get("provided_at"),
        })
    print(json.dumps(rows, indent=2))

def main():
    p = argparse.ArgumentParser(prog="zencoder-handoff")
    sub = p.add_subparsers(dest="cmd", required=True)

    # handoff write
    w = sub.add_parser("write", help="write a new handoff capsule")
    w.add_argument("--phase", required=True)
    w.add_argument("--title", default="")
    w.add_argument("--agent", default="agent_cli")
    w.add_argument("--status", default="in_progress")
    w.add_argument("--next-phase", dest="next_phase", default="")
    w.add_argument("--actions", nargs="*", default=[])
    w.add_argument("--decisions", nargs="*", default=[])
    w.add_argument("--next-actions", dest="next_actions", nargs="*", default=[])
    w.add_argument("--artifacts", nargs="*", default=[])
    w.add_argument("--risks", nargs="*", default=[])
    w.set_defaults(func=write_handoff)

    # handoff latest
    l = sub.add_parser("latest", help="print the latest handoff capsule")
    l.set_defaults(func=latest_handoff)

    # input-request
    ir = sub.add_parser("input-request", help="create a new external input request")
    ir.add_argument("--phase", required=True)
    ir.add_argument("--title", required=True)
    ir.add_argument("--input-type", choices=["file","text","config","decision"], required=True)
    ir.add_argument("--details", default="")
    ir.add_argument("--expected-path", dest="expected_path", default="")
    ir.add_argument("--requested-by", dest="requested_by", default="agent_cli")
    ir.set_defaults(func=input_request)

    # input-list
    il = sub.add_parser("input-list", help="list input requests (optionally filtered)")
    il.add_argument("--status", choices=["pending","provided","obsolete"], default=None)
    il.add_argument("--phase", default=None)
    il.set_defaults(func=input_list)

    args = p.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()