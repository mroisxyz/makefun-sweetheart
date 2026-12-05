import json
import os
import re

WORD = re.compile(r"[^\W_]+", re.UNICODE)

MOODS = {
    "happy": ["yay", "wonderful", "delighted", "celebrate", "glad", "sunshine"],
    "sad": ["sorry", "hug", "comfort", "gentle", "tissues", "heart"],
    "tired": ["rest", "nap", "cozy", "recharge", "cheer", "pillow"],
    "anxious": ["breathe", "steady", "safe", "calm", "slowly", "grounded"],
    "angry": ["vent", "unfair", "fuming", "rant", "frustrating", "steam"],
    "excited": ["thrilling", "buzzing", "woohoo", "eager", "ecstatic", "hype"],
    "lonely": ["company", "together", "friend", "beside", "alone", "visit"],
    "bored": ["game", "puzzle", "adventure", "explore", "riddle", "quest"],
}
OPEN = {
    "happy": "yay",
    "sad": "sorry",
    "tired": "rest",
    "anxious": "breathe",
    "angry": "vent",
    "excited": "woohoo",
    "lonely": "company",
    "bored": "game",
}


def words(s):
    return WORD.findall(s)


def names_of(s):
    return [w for w in words(s) if w[0].isupper() and w != "I"]


def solve(data):
    name = data.get("name", "")
    mood = data.get("mood", "happy")
    history = data.get("history", []) or []
    message = data.get("message", "")
    msg_words = {w.lower() for w in words(message)}

    # user lines the message brings up (a shared word of 3+ characters)
    recalled = []
    see = set()
    for line in history:
        if not line.startswith("user: "):
            continue
        text = line[6:]
        lw = {w.lower() for w in words(text)}
        if any(len(w) >= 3 and w in lw for w in msg_words):
            for nm in names_of(text):
                if nm not in see:
                    see.add(nm)
                    recalled.append(nm)

    # the last companion line, which the reply must not repeat
    prev = []
    for line in history:
        if line.startswith("companion: "):
            prev = [w.lower() for w in words(line[11:])]

    mood_word = OPEN.get(mood, "yay")
    tail = "ok"
    while True:
        parts = [name + ",", mood_word]
        if recalled:
            parts.append("-")
            parts.append(", ".join(recalled))
        parts.append(tail)
        reply = " ".join(parts)
        if [w.lower() for w in words(reply)] != prev:
            break
        tail += " ok"

    if len(reply) > 400:
        reply = reply[:400]

    # remember every name the message gives
    msg_names = []
    for nm in names_of(message):
        if nm not in msg_names:
            msg_names.append(nm)
    if len(msg_names) <= 10:
        remember = ["noted " + nm for nm in msg_names]
    else:
        remember = []
        for i in range(0, len(msg_names), 5):
            remember.append(("noted " + ", ".join(msg_names[i:i + 5]))[:100])
    return {"reply": reply, "remember": remember}


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for fn in sorted(os.listdir(in_dir)):
        if not fn.endswith(".in"):
            continue
        with open(os.path.join(in_dir, fn), encoding="utf-8") as f:
            data = json.loads(f.readline())
        ans = solve(data)
        with open(os.path.join(out_dir, fn[:-3] + ".out"), "w", encoding="utf-8") as f:
            f.write(json.dumps(ans, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
