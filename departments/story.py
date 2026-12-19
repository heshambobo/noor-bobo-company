import random

STORIES = [
    {"thing": "الشوكولاتة", "lesson": "يجب أن نستأذن قبل أن نأخذ شيئاً ليس لنا"},
    {"thing": "اللعبة", "lesson": "يجب أن نشارك ألعابنا مع أصدقائنا"},
    {"thing": "التفاحة", "lesson": "يجب أن نغسل أيدينا قبل الأكل"},
]

def make_story(channel="noor"):
    if channel == "colors":
        name, example = random.choice([("الأحمر", "تفاحة"), ("الأزرق", "سماء"), ("الأصفر", "شمس")])
        return [
            {"text": "أهلاً بكم في كوكب الألوان!", "action": "wave"},
            {"text": f"هذا هو اللون {name}، مثل ال{example}!", "action": "point"},
            {"text": "برافو عليك، أنت شاطر!", "action": "clap"},
        ]
    s = random.choice(STORIES)
    return [
        {"text": "أهلاً بكم يا أصدقائي في قناة نور وبوبو!", "action": "wave"},
        {"text": f"اليوم وجد بوبو {s['thing']} وكان سعيداً جداً.", "action": "happy_jump"},
        {"text": "لكن بوبو أخطأ، ونور كانت حزينة.", "action": "sad"},
        {"text": f"تعلم بوبو درساً مهماً. {s['lesson']}.", "action": "hug"},
    ]
