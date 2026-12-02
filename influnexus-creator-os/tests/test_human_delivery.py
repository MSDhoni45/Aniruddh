"""V9.1 human-delivery checks (creatoros.scripts.human): heuristics for known failure patterns, not quality scores."""
from creatoros.scripts import human

GOOD = ("An AI helped unmask cancer cells, in a lab dish. CAR T cells are immune cells built to hunt one tumour marker. "
        "But some tumour cells show too little of it. DeepMind's CellGemma ran over a million virtual experiments to find "
        "drugs that raise it. In thyroid cancer cells, some did, and CAR T killed more of them. No patient has been treated, "
        "and animal tests come next. Not a cure, then. A shortcut to the right experiment. "
        "Next time AI \"beats cancer\", ask: dish, mouse or person?")


def test_a_human_script_passes():
    assert human.problems(GOOD) == []


def test_formulaic_first_person_ending_is_flagged():
    s = GOOD.replace('Next time AI "beats cancer", ask: dish, mouse or person?', "I'll keep tracking the evidence.")
    assert any("formulaic_ending" in p for p in human.problems(s))


def test_press_release_hook_and_missing_curiosity_gap():
    s = ("Acme announced a model today. It is available on its website. It has a new interface. It costs money to use. "
         "People can try it this week. The company plans an update next year.")
    out = human.problems(s)
    assert any("weak_hook" in p for p in out) and any("no_curiosity_gap" in p for p in out)


def test_statistics_and_acronym_overload():
    s = ("Prices fell 5% to $117 in 2026, 23% for racks, $88 in China, $104 for EVs and $80 for cells. "
         "The GPU, TPU, NPU and HBM numbers changed too. But why? Because demand rose. That matters for your bills.")
    out = human.problems(s)
    assert any("overload" in p and "figures" in p for p in out) and any("acronyms" in p for p in out)


def test_robotic_repeated_openers_and_label_devices():
    s = ("NVIDIA says it is fast. NVIDIA says it is small. NVIDIA says it is cheap. The catch: it is new. "
         "The twist: nobody has tested it. So it matters to your costs if it works.")
    out = human.problems(s)
    assert any("3 sentences open with 'nvidia says'" in p for p in out) and any("label-colon" in p for p in out)


def test_unrewarding_ending_and_weak_relevance():
    s = ("A strange chip skips memory. Engineers built it last year. It runs a model. The model writes text. "
         "The chip is small. The model is large.")
    out = human.problems(s)
    assert any("unrewarding_ending" in p for p in out) and any("weak_relevance" in p for p in out)


def test_package_level_repetition():
    end = " I'll check the numbers."
    texts = {f"r{i}": f"Story {i} begins differently here. But it surprises you. It costs money.{end}" for i in range(5)}
    out = human.package_problems(texts, {k: "reel" for k in texts})
    assert any("repeated_endings" in p for p in out)
