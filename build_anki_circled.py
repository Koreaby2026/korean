# Anki deck: 2A words the user circled in the textbook's 어휘와 표현 색인 (pp. 125–126) on 2026-12-11.
# Same note type as build_anki_lessons.py (KO→EN + EN→KO, example, note); own guid namespace.
import genanki, csv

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

def N(ko, en, ex="", exen="", note="", tags=()):
    return genanki.Note(model=MODEL, fields=[ko, en, ex, exen, note],
                        guid=genanki.guid_for("korean-2a-circled", ko), tags=list(tags))

# (Korean, English, example, example EN, note)  — examples use 2A grammar only
circled = [
 # p. 125
 ("경치","scenery · view","집에서 바다 경치가 보여요. 경치가 정말 좋아요.","You can see the sea from the house. The view is really nice.","경치가 좋다 / 아름답다 = nice / beautiful view."),
 ("계산하다","to pay (the bill)","커피는 제가 계산했어요.","I paid for the coffee.","계산 = bill. 계산서 주세요 = the bill, please."),
 ("고르다","to choose · to pick","메뉴가 많아서 고르기가 어려워요.","There are so many dishes that it’s hard to choose.","르 → ㄹㄹ: 골라요, 골랐어요. Not 고치다 (to fix)."),
 ("고치다","to fix · to repair","컴퓨터가 고장 나서 고쳤어요.","My computer broke, so I had it fixed.","고장 나다 = to break down. Not 고르다 (to choose)."),
 ("교통편","transport · how to get there","여행 가기 전에 교통편을 먼저 확인해요.","Before a trip I check the transport first.","교통 = traffic, 편 = means. 교통편이 편해요 = it’s easy to get there."),
 ("나중","later (나중에)","나중에 시간 있으면 같이 커피 마셔요.","If you have time later, let’s have coffee together.","나중에 = later (some other time). 이따가 = later today."),
 ("다행","relief · luckily","비가 왔지만 우산이 있어서 다행이에요.","It rained, but luckily I had an umbrella.","다행이에요 = what a relief. 다행히 = fortunately."),
 ("달다","sweet","이 케이크는 너무 달아요.","This cake is too sweet.","ㄹ-stem: 달아요, 단 음식. 짜다 = salty, 맵다 = spicy."),
 ("도와주다","to help (someone)","친구가 이사할 때 도와줬어요.","I helped my friend when she moved.","N을/를 도와주다. 돕다 + 아 주다 → 도와줘요."),
 ("문자","text message","늦을 때는 문자를 보내 주세요.","When you’re late, please send a text.","문자를 보내다 / 받다. 메시지 is also fine."),
 ("물어보다","to ask","모르는 단어가 있으면 선생님한테 물어보세요.","If there’s a word you don’t know, ask the teacher.","N한테 물어보다 (person takes 한테). Not 보다 = to see."),
 ("발표","presentation","다음 주에 한국어로 발표를 해요.","Next week I’m giving a presentation in Korean.","발표하다, 발표 준비 = preparing a presentation."),
 ("버리다","to throw away","오래된 옷을 다 버렸어요.","I threw away all my old clothes.","쓰레기를 버리다 = throw out the trash."),
 ("벌써","already (surprised)","벌써 12월이에요? 시간이 정말 빨라요.","It’s already December? Time flies.","벌써 = already, with surprise. 아직 = still / not yet."),
 ("벽","wall","벽에 가족 사진이 걸려 있어요.","A family photo is hanging on the wall.","벽에 걸다 / 걸려 있다. 벽 ≠ 별 (star)."),
 ("세우다","to make (a plan) · to park","주말마다 다음 주 계획을 세워요.","Every weekend I make plans for the next week.","계획을 세우다. 차를 세우다 = stop / park the car."),
 ("신다","to put on (shoes, socks)","운동할 때 편한 운동화를 신어요.","When I work out I wear comfortable sneakers.","신다 = shoes, socks. 입다 = clothes, 쓰다 = hat / glasses, 끼다 = gloves / ring."),
 ("역사","history","경복궁에서 한국 역사를 배웠어요.","I learned Korean history at Gyeongbokgung.","역사 ≠ 역 (station). 역사가 길다 = long history."),
 ("열다","to open","더우면 창문을 여세요.","If it’s hot, open the window.","ㄹ-stem: 열어요, 여세요. 닫다 = to close. 열쇠 = key."),
 ("울다","to cry","영화가 슬퍼서 많이 울었어요.","The movie was sad, so I cried a lot.","ㄹ-stem: 울어요, 울었어요, 우는. 웃다 = to laugh (웃어요)."),
 ("의미","meaning","이 단어는 무슨 의미예요?","What does this word mean?","의미 = 뜻. 의미가 있다 = meaningful."),
 # p. 126
 ("자꾸","keeps (doing) · again and again","요즘 자꾸 늦게 자요.","These days I keep going to bed late.","자꾸 = the same thing again and again (often annoying). 또 = once more."),
 ("전혀","not at all","매운 음식을 전혀 못 먹어요.","I can’t eat spicy food at all.","Always with a negative: 전혀 안 / 못 / 없어요. 별로 = not really."),
 ("지각","being late (for class, work)","늦게 일어나서 수업에 지각했어요.","I got up late, so I was late for class.","지각하다. 늦다 = late in general; 지각 = late for something with a start time."),
 ("지저분하다","messy · untidy","방이 지저분해서 청소했어요.","My room was messy, so I cleaned it.","↔ 깨끗하다 (clean). 더럽다 = dirty."),
 ("직접","oneself · in person","선물을 직접 만들었어요.","I made the present myself.","직접 만들다 / 가다 / 말하다 = do it yourself, not through someone else."),
 ("짜다","salty","국이 너무 짜서 물을 많이 마셨어요.","The soup was too salty, so I drank a lot of water.","짜요, 짠 음식. 달다 = sweet, 맵다 = spicy, 싱겁다 = bland."),
 ("짜증을 잘 내다","to get irritated easily","동생은 피곤하면 짜증을 잘 내요.","My younger sister gets irritated easily when she’s tired.","짜증이 나다 = to feel annoyed; 짜증을 내다 = to show it. 잘 = easily, often."),
 ("출발하다","to depart · to leave","기차가 아홉 시에 출발해요.","The train leaves at nine.","↔ 도착하다 (to arrive). 출발 ≠ 출근 (going to work)."),
 ("친절하다","kind · friendly (to others)","카페 직원이 아주 친절해요.","The café staff are very friendly.","친절한 사람. 친하다 = close (friends)."),
 ("켜다","to turn on","집에 오면 먼저 불을 켜요.","When I get home I turn on the light first.","켜다 ↔ 끄다 (꺼요). Spelled 켜, not 키."),
 ("행복하다","happy","가족하고 같이 있을 때 제일 행복해요.","I’m happiest when I’m with my family.","행복 = happiness (lasting). 기쁘다 = glad (a moment)."),
 ("혹시","by any chance","혹시 지금 시간 있어요?","Do you happen to have time now?","Softens a question or request. 혹시 비가 오면 = in case it rains."),
 ("확인하다","to check · to confirm","아침에 일어나자마자 메시지를 확인해요.","I check my messages as soon as I get up.","예약을 확인하다 = confirm a booking. 확인 = check."),
]

deck = genanki.Deck(2059400120, "Korean 2A::Circled in index")
for row in circled: deck.add_note(N(*row, tags=("2a-circled",)))
genanki.Package([deck]).write_to_file("korean_2a_circled.apkg")

with open("circled_vocab.tsv","w",encoding="utf-8",newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["korean","english","example","example_en","note"])
    for row in circled: w.writerow(row)
print(len(circled), "words")
