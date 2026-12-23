"""Builds templates/page.lymph-prelander-v2.json from the v1 template.

v2 applies what works on a winning human lymphatic pre-lander: a symptom
checklist, red/green callout boxes, an escalation section, step cards for the
three herbs groups, a benefits box, risk-free CTAs, a cost comparison and an
FAQ. Run make-prelander-template.py first, then this.
"""
import json

ROOT = "/home/user/Mirevia/shopify/lymph-drops/templates/"
tpl = json.load(open(ROOT + "page.lymph-prelander.json"))
main = tpl["sections"]["main"]
B, order = main["blocks"], main["block_order"]
IMG = lambda n: f"shopify://shop_images/lymphur-pl-{n}.jpg"
P = lambda *ps: "".join(f"<p>{p}</p>" for p in ps)
UL = lambda *li: "<ul>" + "".join(f"<li>{x}</li>" for x in li) + "</ul>"


def text(h, html, ls=None, box=None):
    st = {"heading": h, "text": html}
    if ls:
        st["list_style"] = ls
    if box:
        st["box"] = box
    return {"type": "text", "settings": st}


def after(anchor, *items):
    i = order.index(anchor) + 1
    for k, b in items:
        B[k] = b
        order.insert(i, k)
        i += 1


main["settings"]["date"] = "Updated December 2026 · 12 min read"
RISK_FREE = "Try Lymphur risk-free for 90 days"

# 1. Month-four reveal goes in a red callout
B["text_7"]["settings"]["box"] = "problem"

# 2. Symptom checklist, then "what if it's one system?"
after("text_9",
  ("text_signs", text("Does Your Dog Have Any of These?", UL(
    "Soft lumps under the skin, especially on his chest, armpits, sides or belly",
    "A new lump every few months, or old ones slowly getting bigger",
    "Licking or nibbling at the same spot",
    "Stiff and slow to get up in the morning",
    "Tired halfway through walks he used to love",
    "Looking heavier or puffier, even though he isn’t eating more",
    "Napping more and playing less, so it just looks like he’s “getting old”"),
    ls="checkbox", box="problem")),
  ("text_signs_after", text("", P(
    "Three or more?",
    "Most owners treat these as separate things. The lump goes to the vet. The stiffness gets put down to age. The tiredness gets put down to the weather.",
    "At every check-up, Buster’s lumps got felt and measured. Nobody ever talked about what was going on underneath them.",
    "<strong>What if they all trace back to one system inside his body that nobody was looking at?</strong>"))))

# 3. Escalation: what happens if you keep waiting
after("text_backlog",
  ("text_waiting", text("What Happens If You Just Keep Waiting", P(
    "Fatty lumps are usually harmless. But “harmless” and “nothing to worry about” aren’t the same thing.",
    "Left alone, this doesn’t usually stay the same. It builds."))),
  ("text_waiting_list", text("", UL(
    "<strong>More lumps.</strong> One becomes two, then four. Every few months there’s a new one to find.",
    "<strong>Bigger lumps.</strong> They keep growing slowly. And the bigger they get, the bigger the surgery if he ever needs one taken out.",
    "<strong>Lumps in the way.</strong> One in the armpit or between the legs can start to rub, and change the way he walks and lies down.",
    "<strong>A slower dog.</strong> Shorter walks mean less movement. Less movement means a slower drain. And a slower drain means more backlog."),
    ls="cross", box="problem")),
  ("image_loop", {"type": "image", "settings": {"image": IMG("loop"), "alt": "The lump loop: less movement, a slower drain, more backlog, more lumps, and round again", "caption": ""}}),
  ("text_waiting_end", text("", P(
    "<strong>It’s a loop. And every month you wait, it goes round again.</strong>"))))

# 4. Backlog Flush steps as cards
B["text_14"]["settings"].update({"list_style": "steps", "text": P(
  "Once I saw the lumps as a drainage problem, the answer looked obvious.",
  "You don’t need to boost anything.",
  "<strong>You need to get the drain moving again.</strong>",
  "And it has to happen in the right order, because a drain only clears from the open end.",
  "That’s what I now call the Backlog Flush. Three steps, every day:") + UL(
  "<strong>Open the drain</strong>Cleavers and red root. Two herbs used for generations to support healthy lymph flow.<em>Best for: getting a sluggish drain moving again.</em>",
  "<strong>Flush it out</strong>Dandelion, burdock and milk thistle. Traditionally used to support the liver and kidneys, the two exits where the waste actually leaves. (The first sign it’s working is a funny one: more pee stops on walks in the first week.)<em>Best for: helping the waste actually leave.</em>",
  "<strong>Restore</strong>Calendula and self-heal. They support the skin, coat and tissue the backlog has been sitting in.<em>Best for: skin, coat and the tissue around the lumps.</em>") + P(
  "<strong>Open. Flush. Restore.</strong> Skip a step and you’re just moving the backlog around.")})

# 5. Benefits box after the bottle photo
after("image_16",
  ("text_benefits", text("", UL(
    "Supports healthy lymph flow",
    "Supports the liver and kidneys, where waste leaves the body",
    "Supports skin, coat and everyday comfort",
    "A few drops on dinner, dosed by his weight",
    "Alcohol-free, and it tastes of bacon"),
    ls="check", box="solution")))
B["text_17"]["settings"]["text"] = P(
  "All 7 herbs are on the label, so I knew exactly what I was giving him. No pills, no wrestling, no hiding things in cheese.")

# 6. Risk-free CTAs, plus one after the vet's words
B["cta_18"]["settings"]["label"] = RISK_FREE
B["cta_41"]["settings"]["label"] = RISK_FREE
B["cta_41"]["settings"]["note"] = "90-day money-back guarantee · Global free shipping"
after("text_29", ("cta_vet", {"type": "cta", "settings": {"label": RISK_FREE, "note": "90-day money-back guarantee · Global free shipping"}}))

# 7. Week-by-week notes in a green box
B["text_26"]["settings"]["box"] = "solution"

# 8. The cost decision, right before the offer
after("text_39",
  ("text_decision", text("The Decision I Almost Didn’t Make", P(
    "Between the needle test, the rechecks and the surgery quotes, I’d already been looking at hundreds of dollars, and maybe thousands.",
    "The 90-Day Course works out to less than a coffee a day. And it comes with a 90-day money-back guarantee.",
    "<strong>Not trying it would have been the strange decision.</strong>",
    "He’s not just getting old. He’s backed up. And that’s something you can actually do something about."))))

# 9. FAQ after the last CTA
after("cta_41",
  ("faq_main", {"type": "faq", "settings": {"heading": "Questions owners ask", "items": "\n".join([
    "How soon will I notice anything? | Every dog is different. Some owners notice more energy and more pee stops on walks in the first week. Coat and comfort tend to come through over weeks 2 to 4, which is why most owners start with the 90-Day Course.",
    "Will it make his lumps go away? | We can’t promise that, and nobody honest can. Any lump should be checked by your vet, and what happens to a lump is your vet’s call. Lymphur is gentle daily support for healthy lymph flow.",
    "Is it safe with his other medication? | It’s made from herbs with a long history of traditional use, and it’s alcohol-free. Check with your vet before starting, especially if he’s on medication, and please don’t stop anything your vet has prescribed.",
    "How do I give it? | A few drops on his dinner once a day, dosed by his weight. No pills, and nothing to hide in cheese.",
    "What does it taste like? | Bacon. Most dogs lick the bowl clean.",
    "What’s in it? | Cleavers, red root, dandelion, burdock, milk thistle, calendula and self-heal. All 7 herbs are on the label.",
    "What if it doesn’t work for my dog? | You’re covered by a 90-day money-back guarantee. If you’re not happy, you get your money back.",
  ])}}))

print(len(order), "blocks")
json.dump(tpl, open(ROOT + "page.lymph-prelander-v2.json", "w"), ensure_ascii=False, indent=2)
