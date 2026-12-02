"""V9.1 human-delivery checks (2 Dec 2026): does a script sound like an intelligent person explaining something
interesting, or like a generated news bulletin?

These are deterministic heuristics over the text. They catch known failure patterns; they do not measure retention and
they are not a quality score. A script that passes still needs an editorial read (and, ideally, a real recording).

Per script:
  formulaic_ending      the last sentence is a creator-promise template ("I'll check...", "I keep...", "I track...")
  robotic_structure     repeated sentence openers ("NVIDIA says" x4), label-colon devices ("The catch:") used more than once,
                        or monotone sentence lengths
  overload              too many figures or acronyms for a spoken reel
  weak_hook             the opening is a press-release line, a greeting or too long to land
  no_curiosity_gap      nothing in the first three sentences opens a question (contrast, question, surprise)
  weak_relevance        no person, consequence or practical stake anywhere in the script
  unrewarding_ending    the last two sentences carry no takeaway (no contrast, consequence or meaning)
Across a daily package:
  repeated_endings      more than one script ends in first person
  repeated_devices      the same label-colon device or the same closing structure in most reels
  repeated_openers      scripts opening the same way
"""
from __future__ import annotations

import re
import statistics

_SENT = re.compile(r"(?<=[.!?])\s+")
_FIRST_PERSON_PROMISE = re.compile(
    r"^(i'll|i will|i'm|i am|i keep|i track|i follow|i'm tracking|i'll keep|i'll follow|i'll check|that's what i|"
    r"that's the number i|i'm waiting|follow (me|along|for))\b", re.I)
_LABEL = re.compile(r"(?:^|[.!?]\s+)(the (?:twist|catch|caveats?|kicker|problem|answer|result|surprise)|my read|here's the thing|"
                    r"the short answer)\s*:", re.I)
_WEAK_OPEN = re.compile(r"^(today|in today's|hey|hi|hello|welcome|so,|so |okay|ok,|breaking|big news|news:)", re.I)
_PRESS_OPEN = re.compile(r"^[A-Z][\w'&.-]*(?: [A-Z][\w'&.-]*)* (has |have |just )?(announced|released|launched|unveiled|"
                         r"introduced|revealed|published)\b")
_GAP = re.compile(r"\?|\b(but|yet|instead|without|only|never|almost|not|n't|why|how|what|surpris\w*|wrong|strange|odd|"
                  r"first|unmask\w*|secret|hidden|nobody|impossible|backwards|more expensive|skips?)\b", re.I)
_RELEVANCE = re.compile(r"\b(you|your|people|patients?|everyone|anyone|families|doctors|drivers|users|customers|workers|"
                        r"companies|defenders|kids|lives?|health|cost\w*|price\w*|money|cheaper|safer|jobs?|bills?|"
                        r"cancer|security|privacy|time|energy|planet|earth)\b", re.I)
_TAKEAWAY = re.compile(r"\b(not|n't|means|so|why|matters?|because|instead|only|real|actually|which|until|unless|"
                       r"if|could|before|after|than|first|next)\b", re.I)
_NUMBER = re.compile(r"(?<![A-Za-z])\$?\d[\d,]*(?:\.\d+)?%?(?![A-Za-z])|\b(one|two|three|four|five|six|seven|eight|nine|ten|"
                     r"twelve|twenty|thirty|forty|fifty|hundred|thousand|million|billion|trillion)\b", re.I)
_ACRONYM = re.compile(r"\b[A-Z][A-Z0-9]{1,}[a-z]?\b")
_COMMON_ACRONYMS = {"AI", "US", "UK", "EV", "EVs", "CEO", "TV", "OK", "I"}

LIMITS = {"reel": {"numbers": 6, "acronyms": 3, "opener_repeat": 3, "hook_words": 14, "min_len_sd": 2.0},
          "youtube": {"numbers_per_100": 5.0, "acronyms_per_100": 2.5, "opener_repeat": 4, "hook_words": 18, "min_len_sd": 2.5}}


def sentences(text: str) -> list[str]:
    return [s.strip() for s in _SENT.split(re.sub(r"\s+", " ", text).strip()) if s.strip()]


def _opener(s: str, n: int = 2) -> str:
    return " ".join(re.findall(r"[a-z0-9']+", s.lower())[:n])


def ending_kind(text: str) -> str:
    """first-person promise | conditional | statement — used for cross-script repetition."""
    s = sentences(text)
    if not s:
        return ""
    if _FIRST_PERSON_PROMISE.search(s[-1]):
        return "first-person promise"
    return "conditional" if re.match(r"^if\b", s[-1], re.I) else "statement"


def problems(text: str, kind: str = "reel") -> list[str]:
    kind = "reel" if kind in ("reel", "short") else "youtube"
    L = LIMITS[kind]
    S = sentences(text)
    if not S:
        return ["human: empty script"]
    out = []
    words = len(re.findall(r"[^\s]+", text))
    # formulaic first-person ending
    if _FIRST_PERSON_PROMISE.search(S[-1]):
        out.append(f"human/formulaic_ending: the last line is a creator-promise template ('{S[-1]}'); end on the viewer's payoff")
    # robotic structure
    openers = [_opener(s) for s in S if len(re.findall(r"\w+", s)) > 2]
    for op in sorted(set(openers)):
        c = openers.count(op)
        if op and c >= L["opener_repeat"]:
            out.append(f"human/robotic_structure: {c} sentences open with '{op}'")
    labels = [m.group(1).lower() for m in _LABEL.finditer(text)]
    if len(labels) > (1 if kind == "reel" else 2):
        out.append(f"human/robotic_structure: label-colon devices used {len(labels)} times ({', '.join(labels)})")
    lens = [len(s.split()) for s in S]
    if len(lens) >= 5 and statistics.pstdev(lens) < L["min_len_sd"]:
        out.append(f"human/robotic_structure: monotone sentence lengths (sd {statistics.pstdev(lens):.1f} words)")
    # overload
    nums = len(_NUMBER.findall(text))
    acr = {a for a in _ACRONYM.findall(text) if a not in _COMMON_ACRONYMS}
    if kind == "reel":
        if nums > L["numbers"]:
            out.append(f"human/overload: {nums} figures in one reel (max {L['numbers']}); keep the one or two that matter")
        if len(acr) > L["acronyms"]:
            out.append(f"human/overload: {len(acr)} acronyms or technical tokens ({', '.join(sorted(acr))}); max {L['acronyms']}")
    else:
        if nums / max(words, 1) * 100 > L["numbers_per_100"]:
            out.append(f"human/overload: {nums} figures in {words} words")
        if len(acr) / max(words, 1) * 100 > L["acronyms_per_100"]:
            out.append(f"human/overload: {len(acr)} distinct acronyms in {words} words")
    # weak hook
    first = S[0]
    if _WEAK_OPEN.search(first) or (_PRESS_OPEN.search(first) and not _GAP.search(first)) \
            or len(first.split()) > L["hook_words"]:
        out.append(f"human/weak_hook: '{first}' reads as a bulletin, a greeting or too long to land")
    # curiosity gap
    if not any(_GAP.search(s) for s in S[:3]):
        out.append("human/no_curiosity_gap: nothing in the first three sentences opens a question, contrast or surprise")
    # relevance
    if not _RELEVANCE.search(text):
        out.append("human/weak_relevance: no person, consequence or practical stake for the viewer")
    # conclusion reward
    if not _TAKEAWAY.search(" ".join(S[-2:])):
        out.append("human/unrewarding_ending: the last two sentences carry no takeaway (no contrast, consequence or meaning)")
    return out


def package_problems(texts: dict[str, str], kinds: dict[str, str]) -> list[str]:
    """Patterns repeated across one day's scripts."""
    out = []
    reels = [k for k in texts if kinds.get(k) in ("reel", "short")]
    ends = {k: ending_kind(t) for k, t in texts.items()}
    fp = [k for k, e in ends.items() if e == "first-person promise"]
    if len(fp) > 1:
        out.append(f"human/repeated_endings: {len(fp)} scripts end with a first-person promise ({', '.join(fp)}); vary the endings")
    if len(reels) >= 4:
        dev = {}
        for k in reels:
            for m in _LABEL.finditer(texts[k]):
                dev.setdefault(m.group(1).lower().split()[-1].rstrip("s"), set()).add(k)
        for d, ks in dev.items():
            if len(ks) >= 3:
                out.append(f"human/repeated_devices: '{d}:' used in {len(ks)} reels")
        pen = [k for k in reels if len(sentences(texts[k])) > 2 and re.match(r"^if\b", sentences(texts[k])[-2], re.I)]
        if len(pen) >= 4:
            out.append(f"human/repeated_devices: {len(pen)} reels share the same 'If..., ...' second-to-last line")
    ops = {}
    for k, t in texts.items():
        S = sentences(t)
        if S:
            ops.setdefault(_opener(S[0], 3), []).append(k)
    out += [f"human/repeated_openers: {', '.join(ks)} open the same way ('{o}')" for o, ks in ops.items() if len(ks) > 1]
    return out
