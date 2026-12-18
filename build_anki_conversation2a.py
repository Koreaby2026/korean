# Anki deck for Sejong Conversation 2A (세종한국어 회화 익힘책 2-1), units 1–7.
# Words come from Korean book/Печать_Conversation_2A/build_vocab_sheets.py (UNITS) so the sheets and the deck stay identical.
import genanki, csv, importlib.util, sys
from pathlib import Path

SRC = Path("/Users/jpu/Desktop/Korean book/Печать_Conversation_2A/build_vocab_sheets.py")
src = SRC.read_text(encoding="utf-8")
ns = {"__file__": str(SRC)}
exec(src[:src.index("CSS = ")], ns)          # only the UNITS data, not the PDF build
UNITS = ns["UNITS"]

MODEL = genanki.Model(
    1607392319, "Korean 1-1 (KO↔EN)",
    fields=[{"name":"Korean"},{"name":"English"},{"name":"Example"},{"name":"ExampleEn"},{"name":"Note"}],
    templates=[
        {"name":"Recognition KO→EN",
         "qfmt":'<div class="ko big">{{Korean}}</div>',
         "afmt":'{{FrontSide}}<hr id="answer"><div class="en">{{English}}</div>'
                '{{#Example}}<div class="ex ko">{{Example}}</div><div class="exen">{{ExampleEn}}</div>{{/Example}}'
                '{{#Note}}<div class="note">{{Note}}</div>{{/Note}}'},
        {"name":"Production EN→KO",
         "qfmt":'<div class="en big">{{English}}</div>{{#ExampleEn}}<div class="exen">{{ExampleEn}}</div>{{/ExampleEn}}',
         "afmt":'{{FrontSide}}<hr id="answer"><div class="ko big">{{Korean}}</div>'
                '{{#Example}}<div class="ex ko">{{Example}}</div>{{/Example}}'
                '{{#Note}}<div class="note">{{Note}}</div>{{/Note}}'},
    ],
    css=""".card { font-family: "Helvetica Neue", "Apple SD Gothic Neo", sans-serif; font-size: 20px; text-align: center; color: #111; background: #fff; padding: 12px; }
.big { font-size: 34px; font-weight: 600; margin: 10px 0; }
.ko { font-family: "Apple SD Gothic Neo", "Noto Sans KR", sans-serif; }
.en { font-size: 22px; }
.ex { font-size: 22px; margin-top: 14px; color: #222; }
.exen { font-size: 16px; color: #666; margin-top: 4px; }
.note { font-size: 15px; color: #8a4b00; background: #fff4e0; border-radius: 6px; padding: 6px 10px; margin-top: 14px; display: inline-block; }""")

decks, rows = [], []
for n, ko_title, en_title, gram, words in UNITS:
    d = genanki.Deck(2059400130 + n, f"Korean Conversation 2A::Unit {n} {ko_title}")
    for ko, en, ex, exen in words:
        d.add_note(genanki.Note(model=MODEL, fields=[ko, en, ex, exen, f"Unit {n} · {en_title}"],
                                guid=genanki.guid_for("korean-conv-2a", ko), tags=[f"conv2a-u{n}"]))
        rows.append((f"Unit {n}", ko, en, ex, exen))
    decks.append(d)
genanki.Package(decks).write_to_file("korean_conversation_2a.apkg")
with open("conversation_2a_vocab.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t"); w.writerow(["unit","korean","english","example","example_en"]); w.writerows(rows)
print(len(rows), "words in", len(decks), "subdecks")
