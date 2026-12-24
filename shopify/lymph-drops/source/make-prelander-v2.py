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

# 10. Emotional backstory: Buster is family, and the last one at home
after("text_never",
  ("text_family", text("He’s Not “Just a Dog”", P(
    "Buster came home at eight weeks old. A wriggly yellow pup who fitted in my husband Rob’s two hands, and chewed through both kids’ school shoes in his first month.",
    "He’s been there for all of it. First days of school. Footy in the rain on Saturday mornings. Driving lessons. Exam nights, when he’d lie across whoever was studying so they couldn’t get up.",
    "Then the kids grew up and moved away, one after the other. The day our youngest left, Buster sat by the front door until dark, waiting for a car that wasn’t coming back.",
    "Three years ago, I lost Rob."))),
  ("image_door", {"type": "image", "settings": {"image": IMG("door"), "alt": "Buster lying in the hallway by the front door, under the family photos, beside Rob’s old cap and jacket", "caption": "Rob’s jacket is still on the hook. Buster still waits by the door some evenings."}}),
  ("text_family_2", text("", P(
    "The house went very quiet after that.",
    "Buster is the reason I still get up at the same time every morning. The reason I still walk the block, still cook a proper dinner, still talk out loud in the kitchen. Some nights he’s the only one I say goodnight to.",
    "People say, “He’s just a dog.” He isn’t. He’s family. He’s the last one at home.",
    "If your dog has grown up alongside your family, I think you already know what I mean. Maybe he waited at the school gate. Maybe he was there when everyone else had moved on. Maybe, like mine, he’s the one who’s there when the house goes quiet.",
    "<strong>When a dog like that gets older, every new lump feels like the start of a goodbye you’re not ready for.</strong>"))))

B["text_4"]["settings"]["text"] = P(
  "She was calm and kind, and I trusted her. I was so relieved I nearly cried in the car park.",
  "But by the time I got home, a quieter feeling had crept in. I felt helpless.",
  "I’d already said one goodbye I wasn’t ready for. I couldn’t face the thought of another.")
B["text_5"]["settings"]["text"] = P(
  "After dinner it’s just the two of us now. Him on the rug, me on the couch, in the spot where Rob used to sit.",
  "So I kept an eye on it, exactly like I was told. Every night, I’d run my hand over that spot behind his leg.",
  "<em>Is it the same? Is it bigger? Is that a new one, or am I imagining it?</em>",
  "For the first few weeks, I told myself it hadn’t changed.")
B["text_7"]["settings"]["text"] = B["text_7"]["settings"]["text"].replace(
  "Buster would be snoring at the foot of the bed, completely unbothered.",
  "Buster would be snoring on Rob’s side of the bed, completely unbothered.")
B["text_34"]["settings"]["text"] = P(
  "Buster turned ten last month. He still flops on the rug every night for his belly rub, and I still check that spot, because I always will.",
  "But it feels different now. I’m not just watching and worrying. I’m doing something for him every day, at dinner, in about five seconds.",
  "When the kids ring on a Sunday, the first thing they still ask is “How’s Buster?” Now I’ve got more to tell them than “I’m keeping an eye on it.”")
B["text_36"]["settings"]["text"] = B["text_36"]["settings"]["text"].replace(
  "We’re doing it together, and I’m doing what I can for him.</p>",
  "We’re doing it together, and I’m doing what I can for him. I think Rob would have liked that.</p>")
B["text_37"]["settings"]["text"] = P(
  "But I know where you might be right now, because I was there.",
  "Tonight, after dinner, your hand will find that spot again. You’ll feel for it, and you’ll wonder whether it’s the same. Then you’ll lie awake going over it.",
  "He’s spent his whole life looking after your family. <strong>Now it’s your turn to look after him.</strong>")
B["ps_42"]["settings"]["text"] = P(
  "<strong>P.S.</strong> He’s been there for every chapter of your family’s story. Tonight, when your hand finds that spot again, you can keep wondering, or you can know you’ve started doing something for him. If it isn’t right for your dog, the 90-day guarantee means you get your money back.")

# 11. Soft, desire-led CTAs (the guarantee stays in each note)
B["cta_18"]["settings"]["label"] = "Check availability"
B["cta_vet"]["settings"]["label"] = "See if Lymphur is right for your dog"
B["offer_40"]["settings"]["label"] = "See if the free gifts are still available"
B["cta_41"]["settings"]["label"] = "Get more good walks together"

# 12. Remove the last CTA; sticky bar appears once the reader is past "Searching at 11pm"
order.remove("cta_41"); del B["cta_41"]
after("text_9", ("sticky_start", {"type": "sticky_start", "settings": {}}))
main["settings"].update({"sticky_text": "Free gifts with the 90‑Day Course", "sticky_label": "Check Availability",
                         "sticky_link": "/products/lymphur?variant=53842095243544"})

print(len(order), "blocks")
json.dump(tpl, open(ROOT + "page.lymph-prelander-v2.json", "w"), ensure_ascii=False, indent=2)
