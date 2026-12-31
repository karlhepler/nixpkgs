"""save-messages.py OUT.md CHAT_URL: writes the owner's messages, read from a claude.ai chat with chat-messages.js, to a file, word for word.

The browser's tool only shows its results to Claude; they are also in this session's own log, and that is where they're taken from, so nothing is
retyped. Fails, naming what to fetch again, if any message or piece of one is missing."""
import datetime, json, os, pathlib, re, sys

PIECE = re.compile(r"@@(\d+)/(\d+) (\d+)/(\d+)\|(.*)", re.S)


def texts(value):
    """Every text in a log entry, however deep."""
    if isinstance(value, str): yield value
    elif isinstance(value, list):
        for one in value: yield from texts(one)
    elif isinstance(value, dict):
        for one in value.values(): yield from texts(one)


def pieces(log, chat):
    """The newest reading of this chat: {(message, piece): (pieces in it, text)}, and how many messages there are."""
    found, total, here = {}, 0, False
    for line in log.read_text(errors="replace").splitlines():
        if chat in line: here = True
        if "@@" not in line: continue
        for text in texts(json.loads(line)):
            if not text.lstrip().startswith("["): continue
            for quoted in re.findall(r'^\s*("@@(?:[^"\\]|\\.)*"),?\s*$', text, re.M):
                number, messages, piece, of, words = PIECE.match(json.loads(quoted)).groups()
                if int(messages) != total: found, total = {}, int(messages)   # (read again since: the chat has grown)
                found[int(number), int(piece)] = int(of), words
    return (found, total) if here else ({}, 0)


def missing(found, total):
    gone = []
    for number in range(1, total + 1):
        of = next((of for (n, _), (of, _) in found.items() if n == number), None)
        if of is None or any((number, k) not in found for k in range(1, of + 1)): gone.append(number)
    return gone


def main():
    if len(sys.argv) != 3: sys.exit(__doc__)
    out, url = pathlib.Path(sys.argv[1]), sys.argv[2]
    chat = url.rstrip("/").split("/")[-1].split("?")[0]
    session = os.environ["CLAUDE_CODE_SESSION_ID"]
    logs = list(pathlib.Path("~/.claude/projects").expanduser().glob(f"*/{session}.jsonl"))
    if not logs: sys.exit(f"No log for this session ({session})")
    found, total = pieces(logs[0], chat)
    if not total: sys.exit("Nothing read from that chat in this session yet: newGame.part(0) first")
    if gone := missing(found, total): sys.exit(f"{len(gone)} of {total} messages are missing or cut: {gone[:40]}. Fetch their parts again.")
    words = ["".join(found[n, k][1] for k in range(1, found[n, 1][0] + 1)) for n in range(1, total + 1)]
    head = (f"# What the owner wrote, in their own words\n\nEvery message they sent while the prototype was made, oldest first, copied {datetime.date.today()} from\n"
            f"{url}. Pictures they attached aren't here, and a message sent twice in the same words appears once.\nLater messages overrule earlier ones. This is the source; anything else is a summary of it.\n")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + "".join(f"\n**{n}.** {text}\n" for n, text in enumerate(words, 1)))
    print(f"{total} messages, {sum(map(len, words)):,} letters: {out}")


main()
