import edge_tts

async def make_voice(text, filename):
    communicate = edge_tts.Communicate(
        text,
        "ar-LB-LaylaNeural",
        rate="+12%",
        pitch="+5Hz",
    )
    await communicate.save(filename)
    print("voice done:", filename)
