import edge_tts.communicate as c
def mkssml(tc, escaped_text):
    if isinstance(escaped_text,bytes): escaped_text=escaped_text.decode("utf-8")
    return ("<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='pt-BR'>"
            f"<voice name='{tc.voice}'>"
            f"<prosody pitch='{tc.pitch}' rate='{tc.rate}' volume='{tc.volume}'>{escaped_text}</prosody>"
            "</voice></speak>")
c.mkssml=mkssml
