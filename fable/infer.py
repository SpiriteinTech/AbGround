"""Zero-shot VHH developability scoring with the AbGround prompts.

Examples (Python 3.9+, standard library only)
  python infer.py --example VHH_001 --task tm1 --prompt P1
  python infer.py --sequence "$VHH_SEQUENCE" --task bvp --prompt all
  python infer.py --example VHH_002 --task tagg --prompt P2 --send

Each score estimates a relative assay value on a 0-100 scale. Higher scores
indicate higher temperatures or stronger nonspecific binding in the BVP assay.
Each wording is sent independently. The examples contain historical scores.

By default, each line is a local preview of one Messages API request, including
the sequence. With --send, each line is a new prediction. Live calls may incur
charges and return different scores from the archived examples.

The study used claude-fable-5-2 through OneFast with the default sampling
parameters. For that route, use --base-url https://api.onefast.ai and set
FABLE_API_KEY. All custom API roots use FABLE_API_KEY. For the default
Anthropic endpoint, set ANTHROPIC_API_KEY.
Use --model to select a model available on your endpoint.
"""

import argparse
import http.client
import json
import os
from pathlib import Path
from urllib.parse import urlsplit


HERE = Path(__file__).resolve().parent
MODEL = "claude-fable-5-2"
API_ROOT = "https://api.anthropic.com"
WORDINGS = ("P1", "P2", "P3")
AMINO_ACIDS = frozenset("ACDEFGHIKLMNPQRSTVWY")


def example_sequence(sample_id):
    """Use only the sequence from the archived example."""
    with (HERE / "examples.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if row["sample_id"] == sample_id:
                return row["sequence"]
    raise ValueError("Unknown example. Choose VHH_001 or VHH_002.")


def normalize_sequence(sequence):
    compact = "".join(sequence.split())
    if not compact or not compact.isascii() or not AMINO_ACIDS.issuperset(compact.upper()):
        raise ValueError("Provide a VHH sequence using the 20 standard amino acid letters.")
    return compact.upper()


def build_request(templates, sequence, task, prompt, model=MODEL):
    """Render one independent question with the original message boundaries."""
    assay = templates["tasks"][task]
    instructions = templates["scoring_instructions"].replace(
        "{vhh_sequence}", normalize_sequence(sequence)
    )
    user = "\n\n".join((assay["questions"][prompt], assay["definition"], instructions))
    return {
        "model": model,
        "max_tokens": 4096,
        "system": templates["system"],
        "messages": [{"role": "user", "content": user}],
    }


def parse_score(response, expected_model):
    """Accept only a complete final JSON response containing one integer score."""
    if not isinstance(response, dict) or response.get("error"):
        raise ValueError("Invalid Messages API response.")
    if response.get("model", expected_model) != expected_model:
        raise ValueError("The returned model differs from the requested model.")
    if response.get("stop_reason") not in (None, "end_turn", "stop_sequence"):
        raise ValueError("The model did not complete the answer. No score was recorded.")
    blocks = response.get("content")
    if not isinstance(blocks, list):
        raise ValueError("Missing response content.")
    texts = []
    for block in blocks:
        if not isinstance(block, dict):
            raise ValueError("Invalid response block.")
        if block.get("type") in ("thinking", "redacted_thinking"):
            continue
        if block.get("type") != "text" or not isinstance(block.get("text"), str):
            raise ValueError("Unexpected response content.")
        texts.append(block["text"])

    # Check the pairs before converting to a dictionary so duplicate keys fail.
    def score_object(pairs):
        if len(pairs) != 1 or pairs[0][0] != "score":
            raise ValueError("Expected a single score field.")
        return dict(pairs)

    answer = json.loads("\n".join(texts), object_pairs_hook=score_object)
    score = answer.get("score") if isinstance(answer, dict) else None
    if type(score) is not int or not 0 <= score <= 100:
        raise ValueError("Expected an integer score from 0 to 100.")
    return score


def send_request(body, base_url):
    """Send a single HTTPS request without redirects or automatic retries."""
    url = urlsplit(base_url)
    if (url.scheme != "https" or not url.hostname or url.username is not None
            or url.query or url.fragment):
        raise ValueError("Use an HTTPS base URL without credentials, query or fragment.")
    key_name = "ANTHROPIC_API_KEY" if base_url.rstrip("/") == API_ROOT else "FABLE_API_KEY"
    key = os.environ.get(key_name, "").strip()
    if not key or not key.isascii() or any(not 33 <= ord(c) <= 126 for c in key):
        raise ValueError(f"Set a valid {key_name} for this endpoint.")
    path = url.path.rstrip("/")
    path += "/messages" if path.endswith("/v1") else "/v1/messages"
    headers = {
        "x-api-key": key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }
    conn = http.client.HTTPSConnection(url.hostname, url.port, timeout=240)
    try:
        conn.request("POST", path, json.dumps(body).encode("utf-8"), headers)
        reply = conn.getresponse()
        if not 200 <= reply.status < 300:
            raise ValueError(f"Messages API returned HTTP {reply.status}.")
        response = json.loads(reply.read())
    finally:
        conn.close()
    return parse_score(response, body["model"])


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--sequence", help="VHH amino acid sequence in one-letter notation")
    inputs.add_argument("--example", help="Use the sequence of VHH_001 or VHH_002")
    parser.add_argument("--task", required=True, choices=("tm1", "tagg", "tonset", "bvp"))
    parser.add_argument("--prompt", default="P1", choices=(*WORDINGS, "all"),
                        help="One wording (default P1) or three independent requests")
    parser.add_argument("--model", default=MODEL, help=f"Model identifier (default {MODEL})")
    parser.add_argument("--base-url", default=API_ROOT, help=f"API root (default {API_ROOT})")
    parser.add_argument("--send", action="store_true", help="Submit the sequence for live scoring")
    args = parser.parse_args()
    prompts = WORDINGS if args.prompt == "all" else (args.prompt,)
    try:
        templates = json.loads((HERE / "prompts.json").read_text(encoding="utf-8"))
        sequence = args.sequence if args.example is None else example_sequence(args.example)
        for prompt in prompts:
            body = build_request(templates, sequence, args.task, prompt, args.model)
            if args.send:
                score = send_request(body, args.base_url)
                output = dict(model=args.model, task=args.task, prompt=prompt, score=score)
            else:
                output = body
            print(json.dumps(output, ensure_ascii=False), flush=True)
    except (ValueError, KeyError, OSError, http.client.HTTPException) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
