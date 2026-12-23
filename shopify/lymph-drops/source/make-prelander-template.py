import json
IMG = lambda n: f"shopify://shop_images/lymphur-pl-{n}.jpg"
PDP = "/products/mirevia-pet-lymph-support-drops"
PDP3 = PDP + "?variant=53842095243544"
blocks = []
def text(h, html, ls=None):
    st = {"heading": h, "text": html}
    if ls: st["list_style"] = ls
    blocks.append(("text", st))
def image(n, alt, cap=""): blocks.append(("image", {"image": IMG(n), "alt": alt, "caption": cap}))
def cta(label, note="", link=""):
    s = {"label": label, "note": note}
    if link: s["link"] = link
    blocks.append(("cta", s))
P = lambda *ps: "".join(f"<p>{p}</p>" for p in ps)
UL = lambda *li: "<ul>" + "".join(f"<li>{x}</li>" for x in li) + "</ul>"

# Stage 1: Fear
text("It started with a belly rub", P(
 "It was a Tuesday night. Buster was flopped on his back on the rug, the way he’s done every night for nine years, waiting for his belly rub.",
 "Then my fingers found it. A soft, squishy lump about the size of a grape, just behind his front leg.",
 "He didn’t even notice. He just kicked his back leg like he always does, wanting me to keep going. I kept rubbing, but my mind was somewhere else.",
 "If you’ve found one too, you know exactly how that moment feels."))
text("“Let’s just keep an eye on it”", P(
 "I got him into our vet two days later. She felt it, checked it carefully and did a quick needle test.",
 "“It looks like a fatty lump,” she said. “They’re very common in older dogs. Let’s just keep an eye on it.”"))
image("waiting-room", "Diane and Buster waiting together in the vet clinic waiting room")
text("", P(
 "She was calm and kind, and I trusted her. I was so relieved I nearly cried in the car park.",
 "But by the time I got home, a quieter feeling had crept in. I felt helpless."))
text("The nightly check", P(
 "So I kept an eye on it, exactly like I was told. Every night after dinner, I’d run my hand over that spot behind his leg.",
 "<em>Is it the same? Is it bigger? Is that a new one, or am I imagining it?</em>",
 "For the first few weeks, I told myself it hadn’t changed."))
image("nightly-split", "The same photo of Buster asleep on the rug in month 1 and month 4: by month 4 the lump behind his leg is bigger, there are two new lumps and the skin over the biggest one is red")
text("", P(
 "By the fourth month, I couldn’t pretend anymore.",
 "The lump behind his leg had gone from a grape to something closer to a golf ball. There was a new one on his side, and another on his chest. The skin over the biggest one had gone pink and sore, and he’d started licking at it.",
 "<strong>I’d checked every single night. And all that checking hadn’t changed a thing.</strong>",
 "I’d lie in bed afterwards, going over it in my head. Buster would be snoring at the foot of the bed, completely unbothered. I was the one losing sleep."))
text("Stuck in the middle", P(
 "I asked about having it taken off. The answer was honest: for a dog his age, surgery means an anaesthetic, and it isn’t something you rush into for a lump that’s probably harmless. And I’d heard of people paying anywhere from $750 to $5,000.",
 "I didn’t want to put my old boy under. But I didn’t want to just sit there and watch, either.",
 "It felt like I only had two choices: do nothing, or do surgery. Neither felt right.",
 "What I wanted was simple. I wanted to <em>do</em> something for him. Something gentle. Something I could start now, not later."))
text("Searching at 11pm", P(
 "I did what we all do. I went looking online late at night.",
 "Most of what I found didn’t help. Supplement ads with stock photos, reviews that read like they were written by robots, and not one single real picture of a real dog.",
 "I nearly gave up. Then I came across something that changed how I saw the whole thing. It wasn’t about the lump at all. It was about what’s happening underneath the skin."))

# Stage 2: Courage
text("The Shocking Hidden Cause: Lymphatic Drainage Blockage", P(
 "We’ve been looking at this backwards.") + UL(
 "It’s not “just old age.”",
 "It’s not “just bad Lab genes.”",
 "It’s not “just too much kibble.”") + P(
 "<strong>Here’s what’s actually happening.</strong>"), "cross")
text("", P(
 "Your dog has a drain.",
 "It’s called the lymphatic system.",
 "Its job is to collect waste from his tissues: old cells, extra fat, leftovers from everything he eats, swallows and absorbs. Then it carries all of it back into his bloodstream, so his liver and kidneys can clear it out of his body.",
 "But this drain has one strange weakness.",
 "<strong>It has no pump.</strong>",
 "His heart pumps blood. Nothing pumps lymph.",
 "<strong>Lymph only moves when your dog moves.</strong>",
 "Every step, every stretch, every zoomie squeezes it along."))
image("diagram", "How lymph moves: it keeps flowing when a dog walks and slows down when it rests a lot")
text("", P(
 "Now think about a senior dog.",
 "He moves less every year. Shorter walks. Longer naps.",
 "So the drain slows down.",
 "And at the exact same time, the load goes up.",
 "Years of monthly flea and tick chews.",
 "Heartworm pills.",
 "Rounds of antibiotics and steroids.",
 "Processed kibble.",
 "Lawn treatments he walks through and licks off his paws.",
 "<em>One important note: please don’t stop any of these. Flea, tick and heartworm prevention protects your dog from serious illness, and his medication is your vet’s call. I kept every one of Buster’s. This is about helping his body clear the load, not cutting things out.</em>",
 "Less flow. More waste.",
 "<strong>That’s the lymphatic drainage blockage.</strong>",
 "The waste doesn’t leave. It gets stuck in the tissue.",
 "And fat collects right along with it, under the skin, in the places where lymph naturally gathers."))
BACKLOG = P(
 "The chest.", "The armpits.", "The flanks.", "The belly.",
 "The exact spots where I’d found every one of Buster’s lumps.",
 "<strong>Look at where your dog’s lumps are.</strong>",
 "That’s not a coincidence.",
 "And it’s not just the lumps.",
 "A backed-up drain makes a dog feel heavy. Stiff in the morning. Slow to get up. Tired on walks he used to love.",
 "Owners call it “acting old.”",
 "A lot of it is the backlog.")
text("What Finally Made Sense: The Backlog Flush", P(
 "Once I saw the lumps as a drainage problem, the answer looked obvious.",
 "You don’t need to boost anything.",
 "<strong>You need to get the drain moving again.</strong>",
 "And it has to happen in the right order, because a drain only clears from the open end.",
 "That’s what I now call the Backlog Flush.",
 "Three steps, every day.",
 "<strong>1. Open the drain.</strong><br>Cleavers and red root. Two herbs used for generations to support healthy lymph flow.",
 "<strong>2. Flush it out.</strong><br>Dandelion, burdock and milk thistle. Traditionally used to support the liver and kidneys, the two exits where the waste actually leaves.",
 "<em>(The first sign it’s working is a funny one: more pee stops on walks in the first week.)</em>",
 "<strong>3. Restore.</strong><br>Calendula and self-heal. They support the skin, coat and tissue the backlog has been sitting in.",
 "<strong>Open. Flush. Restore.</strong>",
 "Skip a step and you’re just moving the backlog around."))
text("", P(
 "And the form matters.",
 "Powders and chews have to be broken down first. Half the time a senior dog won’t even eat them. Buster picked around his for six weeks.",
 "Liquid drops need nothing broken down. A few drops on food and he licks the bowl.",
 "When I went looking for something that did all three steps, in drops, for dogs…",
 "I found exactly one.",
 "It’s called <strong>Lymphur™</strong> by Mirevia."))
image("inside", "The Lymphur bottle on a kitchen bench with its 7 herbs laid out and labelled")
text("", P(
 "All 7 herbs are on the label, so I knew exactly what I was giving him.",
 "It isn’t a pill. It’s a few drops on his dinner, dosed by his weight. It’s alcohol-free, and it tastes of bacon."))
cta("See if Lymphur is available for your dog", "90-day money-back guarantee · Global free shipping")
text("“Will he even take it?”", P(
 "That was my first worry. Buster can find a pill hidden in a meatball from across the room and spit it out in total disgust.",
 "I put the drops on his dinner that first night. He licked the bowl clean and didn’t sniff twice."))
blocks.append(("image_pair", {"image_1": "shopify://shop_images/mirevia-lymphur-dropper.jpg", "alt_1": "Lymphur drops going onto a dog's dinner", "caption_1": "A few drops on dinner",
  "image_2": IMG("bowl"), "alt_2": "Buster licking his empty bowl clean", "caption_2": "…and the bowl, licked clean"}))
text("", P("And for the first time in weeks, I went to bed feeling like I’d done something for him instead of just watching."))
text("“Is it safe for an old dog?”", P(
 "That mattered most to me. Lymphur is made from herbs with a long history of traditional use. It’s alcohol-free and dosed by weight, so a 30 kg Lab and a 6 kg terrier each get the right amount.",
 "I still checked with our vet before starting, and I’d tell anyone to do the same, especially if your dog is on other medication."))
text("“Isn’t it just another supplement?”", P("I asked myself that too. Here’s what made it different for me:") + UL(
 "<strong>It has a reason.</strong> It’s built around one idea I could understand: supporting healthy lymph flow in a dog who moves less than he used to.",
 "<strong>It’s gentle.</strong> Herbs with a long history of traditional use, not a harsh cleanse.",
 "<strong>It’s easy.</strong> No pills, no wrestling, no hiding things in cheese. A few drops on dinner, about five seconds a day."))
text("What I tracked, week by week", P(
 "I’m a list person, so I kept a notebook. Every Sunday I measured the lump with a soft sewing tape and took a photo in the same spot and the same light. I send those photos to our vet before each check-up, so she sees the whole picture."))
image("notebook", "Diane's notebook of weekly notes, a sewing tape and a phone photo of Buster on a walk")
text("", P("What a supplement does to a lump is your vet’s call, not mine. But here’s what I wrote down about Buster himself:") + UL(
 "<strong>Week 1:</strong> He wanted out for a wee a little more often for the first few days. I’d read this can be a gentle sign a blend like this is starting, and it settled quickly. Mostly he was his usual self, and I felt calmer.",
 "<strong>Week 2:</strong> He was waiting by the door for his walk before I’d even picked up the lead. He hadn’t done that in months.",
 "<strong>Week 3:</strong> We added a second lap of the block. His idea, not mine. More movement, which is exactly what that drain likes.",
 "<strong>Week 4:</strong> My sister came over and said, “His coat’s shiny. What are you feeding him?” He just seems more comfortable in himself.") + P(
 "Energy often shows within days, and coat and comfort tend to come through in weeks 2 to 4. Every dog is different, so I treat it as a daily habit, not a quick fix."))

# Stage 3
text("What our vet said", P(
 "At Buster’s next check-up, I showed our vet the bottle and my notebook. She looked over my photos and told me to keep doing what I was doing: the drops, the walks and the check-ups."))
blocks.append(("quote", {"image": "shopify://shop_images/mirevia-vet-emily-hartwell.jpg",
  "quote": "Supporting a healthy lymphatic system becomes increasingly important as dogs age. Gentle daily support, alongside regular veterinary check-ups, may help maintain their overall health, comfort and wellbeing.",
  "name": "Dr. Emily Hartwell", "role": "veterinarian"}))
text("", P("That’s how veterinarian Dr. Emily Hartwell puts it, and it’s exactly what I needed to hear: keep the check-ups, and add gentle support every day."))
TESTI_START = len(blocks)
text("What other dog parents are saying", "")
blocks.append(("testimonial", {"quote": "Every time I gave Charlie a belly rub, I found myself worrying about his fatty lumps. I came across Lymphur™ while looking for ways to support his health as he gets older. I just want to give him the best possible care in his golden years.", "name": "Susan", "dog": "Charlie (11)"}))
blocks.append(("testimonial", {"quote": "Bella has been by my side for 12 years, and watching her get older isn’t easy. I wanted something gentle that I could incorporate into her daily wellness routine alongside her regular vet visits. Lymphur™ caught my attention for exactly that reason.", "name": "Michelle", "dog": "Bella (12)"}))
blocks.append(("testimonial", {"quote": "Max is getting older, but he’ll always be my little puppy. I’ve become much more conscious of his health over the past few years. Looking after his lymphatic health is something I wanted to discuss with our vet as part of his everyday care.", "name": "David", "dog": "Max (10)"}))
TESTI_END = len(blocks)
text("More good walks, more good years", P(
 "Buster turned ten last month. He still flops on the rug every night for his belly rub, and I still check that spot, because I always will.",
 "But it feels different now. I’m not just watching and worrying. I’m doing something for him every day, at dinner, in about five seconds."))
image("walk", "Diane and Buster on a slow evening walk at golden hour")
text("", P(
 "The second lap of the block is ours now. So is the sunny spot at the park where he likes to lie and watch the other dogs. I want as many more of those walks as I can get.",
 "I’ve made peace with something, too. I’ve stopped dreading every birthday and stopped blaming myself for not finding that lump sooner. He’s getting older. So am I. We’re doing it together, and I’m doing what I can for him.",
 "If your vet has told you to keep an eye on it, and you’ve been checking that spot every night, I hope this helps.",
 "<strong>Keep an eye on it, yes. And then do something.</strong>"))

# Stage 4
text("Tonight, after dinner", P(
 "But I know where you might be right now, because I was there.",
 "Tonight, after dinner, your hand will find that spot again. You’ll feel for it, and you’ll wonder whether it’s the same. Then you’ll lie awake going over it."))
image("tonight", "A hand on a sleeping dog's side late at night")
text("", P(
 "And you’ll still be stuck between the same two choices: keep watching and waiting, or think about surgery for a dog his age.",
 "<strong>There’s a third choice.</strong> It’s gentle, it’s daily, and you can start it at dinner tonight."))
blocks.append(("offer", {
 "heading": "Try Lymphur for your dog",
 "image": IMG("offer"), "alt": "Three bottles of Lymphur with the free Gentle Massage Brush and Soothing Massage Gel",
 "badge_top": "Money-back", "badge_big": "90", "badge_small": "Day guarantee",
 "text": P("Most owners start with the <strong>90-Day Course</strong> (3 bottles), because a daily habit needs time to settle in. It’s the one I’d recommend.", "With the 90-Day Course you also get 2 free gifts:"),
 "gifts": "Gentle Massage Brush | For a gentle daily massage that keeps lymph moving. Buster thinks it’s just extra pats.\nSoothing Massage Gel | For dry, irritated skin on older dogs.",
 "perks_heading": "You also get:",
 "perks": "Global free shipping | on every order\nA 90-day money-back guarantee. | Try it for the full course. If you’re not happy, you get your money back.",
 "urgency": "The free gifts are limited while stock lasts, so if you’d like the brush and the gel, the 90-Day Course is the one to choose now.",
 "label": "Start his 90-Day Course + free gifts", "link": PDP3, "note": "Takes you to the Lymphur page to choose your bundle"}))
blocks.append(("cta", {"label": "See if Lymphur is available for your dog", "note": ""}))
blocks.append(("ps", {"text": P("<strong>P.S.</strong> Tonight, when your hand finds that spot again, you can keep wondering, or you can know you’ve started doing something for him. If it isn’t right for your dog, the 90-day guarantee means you get your money back.")}))
blocks.append(("disclaimer", {"text": P("Always have any new lump checked by your vet. Lymphur is a herbal supplement that supports healthy lymphatic function. It is not intended to diagnose, treat, cure or prevent any disease, and it is not a substitute for veterinary care. Talk to your vet before starting any supplement, especially if your dog is pregnant, nursing or on medication. Individual results vary.",
  "This is a dramatised story. Diane and Buster are illustrative, and their photos are illustrations, not customer photos.")}))

bdict, order = {}, []
for i, (t, s) in enumerate(blocks):
    k = f"{t}_{i+1}"
    b = {"type": t, "settings": s}
    if TESTI_START <= i < TESTI_END: b["disabled"] = True
    bdict[k] = b; order.append(k)
# Intro under the hero image (fixed key so the other block keys keep their numbers)
bdict = {"text_intro": {"type": "text", "settings": {"heading": "", "text": P(
 "If your dog has fatty lumps, you’ve probably been told the same thing every owner hears.",
 "“It’s just a lipoma.”", "“It’s harmless.”", "“Just keep an eye on it.”",
 "So you keep an eye on it.", "And then you find another one.", "And another.")}}, **bdict}
order.insert(0, "text_intro")
# Belief-shift section straight after the intro (fixed keys)
beliefs = {
 "text_tried": {"type": "text", "settings": {"heading": "", "text": P(
  "Maybe you’ve paid for the needle test, then the recheck, then the next recheck.",
  "Maybe you’ve been quoted a couple of thousand dollars to have one cut out.",
  "Maybe you’ve switched his food, trimmed his portions and added an extra walk, because someone told you a leaner dog gets fewer lumps.",
  "Maybe there’s turmeric, fish oil or turkey tail going into his bowl right now.",
  "And still, every few months, your hand finds something new.",
  "<strong>You’re not doing anything wrong. And you’re not imagining it.</strong>",
  "I was right there with Buster. What finally changed things for me was noticing that almost everything I’d tried was aimed at the lump. Nothing was aimed at the reason they kept turning up.")}},
 "text_wrong": {"type": "text", "settings": {"heading": "Why Nothing You’ve Tried Has Worked", "list_style": "cross", "text": P(
  "It tends to go the same way. A soft lump on his chest. Then one on his side. Then one tucked behind his front leg.",
  "So you do what you’re told, or what the internet tells you. And here’s what you get:") + UL(
  "<strong>Watching and waiting</strong> → nothing changes, so the lumps keep coming.",
  "<strong>Surgery</strong> → one lump gone, and nothing done about why it formed. So many owners find a new one a few months later.",
  "<strong>Diet changes</strong> → they change what goes into the bowl. They don’t touch what’s already sitting in the tissue.",
  "<strong>Weight loss</strong> → his waist gets smaller. The lumps don’t.",
  "<strong>Turkey tail</strong> → made for immune support. A soft fatty lump isn’t an immune problem.",
  "<strong>Turmeric and fish oil</strong> → aimed at inflammation. Lovely for a shiny coat. The lumps stay where they are.")}},
 "image_tried": {"type": "image", "settings": {"image": IMG("tried"), "alt": "Everything an owner tried for their dog’s lumps, each crossed out in red marker", "caption": ""}},
 "text_never": {"type": "text", "settings": {"heading": "", "text": P(
  "That’s why you see nothing… then a little something… then nothing again.",
  "<strong>Because the lump was never the real problem.</strong> I worked that out the slow way, with my own dog.")}},
}
bdict.update(beliefs)
order[1:1] = list(beliefs)
_k = next(k for k in order if "naturally gathers." in bdict[k]["settings"].get("text", ""))
bdict["image_blockage"] = {"type": "image", "settings": {"image": IMG("blockage"), "alt": "Under the skin: drainage slows, waste gets stuck, fat collects", "caption": ""}}
bdict["text_backlog"] = {"type": "text", "settings": {"heading": "", "text": BACKLOG}}
_i = order.index(_k) + 1
order[_i:_i] = ["image_blockage", "text_backlog"]
bdict["text_common"] = {"type": "text", "settings": {"heading": "Why Common Solutions Fail (And Always Will)", "list_style": "cross", "text": P(
 "Once I understood the drain, I went back through everything I’d tried for Buster and held each one up against it.") + UL(
 "<strong>Watching and waiting.</strong> The drain stays slow, the waste keeps building and new lumps keep forming. Watching doesn’t move anything.",
 "<strong>Surgery.</strong> It takes out one lump. The slow drain that let it form is still there, which is why so many owners end up hearing “there’s another one.”",
 "<strong>Diet changes.</strong> Better food changes what goes in. It doesn’t clear out what’s already stuck in the tissue.",
 "<strong>Weight loss.</strong> A leaner dog is a healthier dog. But fatty lumps tend to stay put when he slims down, which is why so many owners say the scale moved and the lumps didn’t.",
 "<strong>More walks.</strong> The right idea, because moving is what pushes lymph along. But a slow, older drain needs more help than an extra lap of the block.",
 "<strong>Turkey tail.</strong> It’s an immune mushroom. More immune support doesn’t help when the waste still has nowhere to go.",
 "<strong>Turmeric and fish oil.</strong> They calm inflammation. They don’t move anything.") + P(
 "<strong>Every one of them missed the same thing: the drain.</strong>",
 "I don’t regret any of it. Good food and long walks are good for an old dog. But not one of those things was aimed at getting him flowing again.")}}
order.insert(order.index("text_backlog") + 1, "text_common")
bdict["image_scale"] = {"type": "image", "settings": {"image": IMG("scale"), "alt": "Buster on the bathroom scale at 28.6 kg, leaner than before, with his fatty lumps still showing", "caption": "Leaner, and the lumps were still there."}}
order.insert(order.index("text_common") + 1, "image_scale")
tpl = {"sections": {"main": {"type": "lp-adv", "settings": {
  "heading_font": "poppins_n7", "body_font": "poppins_n4", "cta_link": PDP,
  "masthead_title": "Senior Dog Journal", "masthead_badge": "Advertorial",
  "eyebrow": "Senior dog care",
  "headline": "The Hidden Lymphatic Drainage Blockage Causing Your Dog’s Fatty Lumps (And Why Watching It or Cutting It Out Always Fails)",
  "subhead": "When I found the first soft lump on my 9-year-old Lab, watching and waiting felt like doing nothing. Here’s what I started to do that night instead.",
  "byline": "By Diane, dog mum to Buster (9)",
  "byline_note": "",
  "date": "Updated December 2026",
  "hero_image": IMG("hero-split"), "hero_alt": "What you feel: a soft lump behind Buster’s front leg. What’s going on underneath: lymph moving slowly at the armpit", "hero_caption": "",
  "skip_text": "Want to skip ahead? Click to see what finally helped Buster",
  "sticky_text": "Lymphur · 90-day money-back guarantee", "sticky_label": ""},
  "blocks": bdict, "block_order": order}}, "order": ["main"]}
print(len(order), "blocks")
json.dump(tpl, open("/home/user/Mirevia/shopify/lymph-drops/templates/page.lymph-prelander.json", "w"), ensure_ascii=False, indent=2)
