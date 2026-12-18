# Build an Anki deck: words the user keeps forgetting + new words of the 2026-12-03 lesson.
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
                        guid=genanki.guid_for("korean-1-1", ko), tags=list(tags))

forgotten = [
 ("점심","lunch","점심을 먹으면서 커피를 마셔요.","I drink coffee while eating lunch.","Not 저녁! 저녁 = dinner / evening."),
 ("저녁","dinner · evening","저녁을 먹자마자 운동해요.","I work out as soon as I finish dinner.","점심 = lunch, 아침 = breakfast / morning."),
 ("번","times (counter)","매주 한 번 테니스를 쳐요. 일주일에 세 번 운동해요.","I play tennis once a week. I work out three times a week.","한 번, 두 번, 세 번. Not 편 (편 is from -는 편이에요)."),
 ("무섭다 · 무서운","scary","무서운 영화는 잘 안 보는 편이에요.","I don’t usually watch scary movies.","ㅂ → 우: 무서워요, 무서운, 무서울 것 같아요. Not 맵다 (spicy)."),
 ("맵다 · 매운","spicy","매운 음식을 잘 못 먹어요.","I can’t really eat spicy food.","ㅂ → 우: 매워요, 매운. 무섭다 = scary."),
 ("N 만에","for the first time in N · after N","삼 일 만에 운동했어요. 일 년 만에 가족을 만났어요.","I worked out for the first time in three days. I met my family after a year.","Not 안에! 안에 = within N."),
 ("N 안에","within N · inside","일주일 안에 끝낼 거예요.","I’ll finish it within a week.","Compare 만에 = after N, for the first time in N."),
 ("반","half","한 시간 반 걸렸어요. 두 시 반에 만나요.","It took an hour and a half. Let’s meet at half past two.","Number + unit + 반."),
 ("걸리다","to take (time)","집에서 회사까지 차로 삼십 분 걸려요.","It takes 30 minutes from home to work by car.","Only for time. “Left home” = 집에서 나왔어요 / 출발했어요."),
 ("집에서 나오다 · 출발하다","to leave the house · to depart","열한 시에 집에서 나왔어요.","I left home at eleven.","Not 걸리다 (걸리다 = to take time)."),
 ("집 근처","near my house","집 근처에 마트하고 카페가 있어요.","There’s a supermarket and a café near my house.","No 에 before 근처: 집 근처에, not 집에 근처에."),
 ("혼자","alone · by myself","주말에 혼자 카페에 갔어요.","I went to a café alone on the weekend.","No particle after 혼자."),
 ("N한테 전화하다","to call N (a person)","내일 친구한테 전화할 거예요.","I’ll call my friend tomorrow.","한테 / 에게, not 를. Negative: 전화 안 해요."),
 ("생선","fish (as food)","냄새 때문에 집에서는 생선을 잘 안 먹어요.","I don’t really eat fish at home because of the smell.","생선 = fish on a plate, 물고기 = live fish."),
 ("안아 주다","to hug (someone)","친구를 만나자마자 안아 줬어요.","I hugged my friend as soon as I met her.","안다 + 아 주다 → 안아 줘요, 안아 줬어요."),
 ("일어나다","to get up · to wake up","아침에 일어나자마자 핸드폰을 확인해요.","I check my phone as soon as I get up.","일어나요, 일어났어요, 일어나자마자."),
 ("이 / 그 / 저 + N","this / that / that over there","제가 이 카페를 얼마나 좋아하는지 알아요?","Do you know how much I like this café?","Don’t drop 이 when the English says “this”."),
 ("좋아서","because I like it · because it’s good","이 동네가 좋아서 계속 살고 싶어요.","I want to keep living here because I like this neighborhood.","좋다 + 아서 = 좋아서. Not 좋아 들어서."),
 ("가서","went and… · go and…","남편하고 수업에 가서 테니스를 쳤어요.","I went to the lesson with my husband and played tennis.","-아/어서 never takes past tense: 가서, not 갔어서."),
 ("힘들다 → 힘들 것 같아요","to be hard, tiring → I think it will be hard","테니스는 힘들 것 같아요.","I think tennis will be tiring.","ㄹ-stem: 힘들 것, 살 것, 만들 것 (no 을)."),
 ("N시에","at N o’clock","보통 두 시에 자요. 네 시 삼십 분에 도착했어요.","I usually go to bed at two. I arrived at 4:30.","시 = o’clock, 시간 = hours (duration). Time of an action takes 에."),
 ("수업이 있었어요","I had a lesson","지난주에 처음으로 테니스 수업이 있었어요.","Last week I had my first tennis lesson.","Past tense! 테니스 수업이, not 테니스를 수업이."),
 ("N까지","up to N · until N","바닷가까지 걸어서 삼십 분 걸려요.","It takes 30 minutes on foot to the beach.","N부터 N까지 = from N to N."),
 ("지난주","last week","지난주에 테니스 수업이 있었어요.","I had a tennis lesson last week.","지난달 = last month, 지난 주말 = last weekend, 다음 주 = next week."),
 ("완주하다","to finish a race","마라톤을 완주 못 했어요. / 완주하지 못했어요.","I couldn’t finish the marathon.","못 goes before 하다: 완주 못 했어요, not 못 완주했어요."),
 ("목이 마르다","to be thirsty","친구가 물을 계속 마셔요. 목이 마른가 봐요.","My friend keeps drinking water. She must be thirsty.","마르다 → 말라요, 마른가 봐요, 말랐나 봐요."),
 ("옆집 · 밖","next door · outside","어젯밤에 옆집에서 시끄러웠나 봐요.","It must have been noisy next door last night.","옆집에서 / 밖에서, not just 옆에."),
 ("배달 음식을 시키다","to order delivery food","바쁘면 배달 음식을 시키는 편이에요.","When I’m busy I tend to order delivery.","시키다 = to order; 음식 shouldn’t be dropped."),
 ("아부다비 동네 · 아부다비에","a neighborhood in Abu Dhabi · in Abu Dhabi","지금 아부다비에 살아요.","I live in Abu Dhabi now.","Not 아부다비에 동네에: one place particle."),
 ("관광지에 가다","to go to a tourist attraction","가족하고 관광지에 가려고 해요.","I’m planning to go to tourist attractions with my family.","가다 takes 에, not 를: 관광지에, 장소에."),
 ("일 안 하다","to not work (short negative)","휴가 동안 일 안 하려고 해요.","I’m planning not to work during my vacation.","안 goes before 하다: 일 안 하다, not 안 일하다. Same: 공부 안 하다, 운동 안 하다."),
 ("N 동안","during N · for N","휴가 동안 푹 쉬려고 해요.","I’m planning to rest properly during the vacation.","Not 휴가에서. 10일 동안, 한 시간 동안."),
 ("불꽃놀이","fireworks","연말에 가족하고 불꽃놀이를 보려고 해요.","At the end of the year I’m planning to watch fireworks with my family.","불꽃 alone = flame, sparks."),
 ("계획을 세우다","to make plans","연말에 보통 내년 계획을 세워요.","At the end of the year I usually make plans for next year.","One object: 연말 계획을 세워요, not 연말을 계획을."),
 ("장식하다","to decorate","연말에 집을 장식해요.","I decorate the house at the end of the year.","집을 장식하다, 트리를 장식하다."),
 ("만들다 → 만들려고","to make → planning to make","맛있는 음식을 만들려고 해요.","I’m planning to make delicious food.","ㄹ-stem: 만들려고, 만들어요, 만드는 (not 만으려고)."),
 ("창문을 닫다","to close the window","창문을 닫아 드릴까요?","Shall I close the window for you?","닫다 = close, 들다 = carry. Not 창문을 들어 드릴까요."),
 ("부르다 → 불러","to call → (calling)","택시를 불러 드릴까요?","Shall I call a taxi for you?","르 irregular: 불러요, 불렀어요. Not 부러."),
 ("드리다 · 드릴까요?","to give / do for someone (respectful)","가방을 들어 드릴까요?","Shall I carry your bag?","Spelling: 드릴까요, not 둘릴까요."),
 ("N에 전화하다","to call a place","호텔에 전화해 드릴까요?","Shall I call the hotel for you?","Place + 에, person + 한테: 친구한테 전화하다."),
 ("-(으)ㄴ 적이 있어요 / 없어요","I have / have never done","도움을 받은 적이 있어요.","I have received help before.","Choose 있어요 or 없어요 to match your story; 없어요 = never."),
 ("다른 사람이","another person (subject)","다른 사람이 저를 도와줬어요.","Someone else helped me.","Don’t drop the subject particle 이/가."),
 ("지난번에 / 지난 여행에서","last time / on my last trip","지난번에 여행할 때 길을 잃었어요.","Last time when I traveled, I got lost.","Not 지난 여행을 가서."),
]

lesson = [
 ("연말","end of the year","연말에 푹 쉬려고 해요.","I’m planning to get plenty of rest at the end of the year.","연 = year, 말 = end. 월말 = end of the month."),
 ("연초","beginning of the year","연초에 여행을 가려고 해요.","I’m planning to go on a trip at the beginning of the year.","연초 ↔ 연말."),
 ("연휴","long holiday · consecutive holidays","러시아에서는 연초에 긴 연휴가 있어요.","In Russia there’s a long holiday at the beginning of the year.","휴 = rest (휴가, 휴일)."),
 ("휴가","vacation · time off","사람들이 휴가라서 게임을 많이 해요.","People play a lot of games because they’re on vacation.","N(이)라서 = because it is N."),
 ("모임","gathering · get-together","보통 모임에서 음식을 많이 먹어요.","We usually eat a lot at gatherings.","가족 모임, 연말 모임."),
 ("가족 모임","family gathering","연말에 아부다비에서 가족 모임이 있어요.","There’s a family gathering in Abu Dhabi at the end of the year.",""),
 ("관광지","tourist attraction","가족하고 아부다비에 있는 관광지에 가요.","I visit tourist attractions in Abu Dhabi with my family.","관광 = sightseeing, 지 = place."),
 ("일출","sunrise","1월 1일에 산이나 바다에 가서 일출을 봐요.","On January 1st people go to the mountains or the sea to watch the sunrise.","일출을 보다. 일몰 = sunset."),
 ("푹 쉬다","to get plenty of (proper) rest","연말에 푹 쉬려고 해요.","I’m planning to rest properly at the end of the year.","푹 = quality of rest; 많이 쉬다 = amount. 푹 잤어요 = slept well."),
 ("시간을 보내다","to spend time","가족하고 시간을 보내려고 해요.","I’m planning to spend time with my family.","V-(으)면서 시간을 보내다 = spend time doing V."),
 ("돈을 쓰다","to spend money","연말에 돈을 많이 안 쓰려고 해요.","I’m trying not to spend too much money at the end of the year.","쓰다 → 써요, 썼어요."),
 ("약속을 잡다","to make plans · set up an appointment","약속을 너무 많이 잡지 않으려고 해요.","I’m trying not to make too many plans.","Not 약속을 만들다. 잡다 → 잡아요, 잡으려고."),
 ("피하다","to avoid","사람이 많은 곳을 피하려고 해요.","I’m planning to avoid crowded places.",""),
 ("복잡하다","to be crowded · busy · complicated","복잡한 장소에 가지 않으려고 해요.","I’m planning not to go to crowded places.","복잡한 장소 = 사람이 많은 곳 (more conversational)."),
 ("장소 · 곳","place","사람이 많은 곳 / 복잡한 장소","a crowded place","가다 takes 에: 장소에 가다."),
 ("옷을 껴입다","to layer up · wear layers","밖이 추워서 옷을 껴입었어요.","It was cold outside, so I layered up.","껴입어요, 껴입었어요, 껴입어야 돼요 (regular ㅂ)."),
 ("여러 겹","several layers","겨울에는 옷을 여러 겹 껴입어요.","I wear several layers in winter.","겹 = layer."),
 ("따뜻하다","to be warm","제주도는 서울보다 따뜻해요.","Jeju is warmer than Seoul.","따뜻해요, 따뜻한 날씨."),
 ("N도 · 몇 도예요?","N degrees · how many degrees is it?","지금 서울은 10도예요. 제주도는 몇 도예요?","It’s 10 degrees in Seoul now. What’s the temperature in Jeju?","Sino-Korean numbers: 십 도, 이십오 도."),
 ("기온","temperature (air)","오늘 기온이 25도인 것 같아요.","I think the temperature is 25 degrees today.","N인 것 같아요 = I think it is N."),
 ("크리스마스 트리","Christmas tree","크리스마스 트리를 샀어요.","I bought a Christmas tree.",""),
 ("늦게 자다","to go to bed late","너무 늦게 자지 않으려고 해요.","I’m trying not to go to bed too late.","늦게 = late (adverb), 일찍 = early."),
 ("마케팅 일을 하다","to work in marketing","마케팅 일을 해서 크리스마스에 일이 많아요.","I work in marketing, so I’m busy around Christmas.","일을 하다 = to work; 일이 많다 = to be busy."),
 ("-(으)려고 해요","I’m planning to · I intend to","1월 1일에 일출을 보려고 해요.","I’m planning to watch the sunrise on January 1st.","먹으려고, 가려고, 만들려고, 들으려고 (듣다)."),
 ("-(으)면서 시간을 보내려고 해요","I’m planning to spend time doing…","집에서 영화를 보면서 시간을 보내려고 해요.","I’m planning to spend time watching movies at home.","읽으면서, 들으면서, 쉬면서."),
 ("-지 않으려고 해요","I’m trying not to · planning not to","휴가 동안 일하지 않으려고 해요.","I’m planning not to work during my vacation.","Short form: 안 V-(으)려고 해요 (일 안 하려고 해요)."),
 ("안 V-(으)려고 해요","I’m trying not to (short form)","복잡한 장소에 안 가려고 해요.","I’m planning not to go to crowded places.","More common in speech than -지 않으려고 해요."),
 ("N(이)라서","because it is N","휴가라서 사람들이 게임을 많이 해요.","Because it’s vacation, people play a lot of games.","Consonant + 이라서 (주말이라서), vowel + 라서 (휴가라서)."),
]

lesson_1128 = [
 ("테니스를 치다","to play tennis","남편하고 같이 테니스를 치고 싶어요.","I want to play tennis with my husband.","치다 for tennis, badminton, golf, piano."),
 ("수업을 받다","to take a lesson","처음으로 테니스 수업을 받았어요.","I took a tennis lesson for the first time.","수업료 = lesson fee."),
 ("처음으로","for the first time","이번 주말에 처음으로 테니스를 쳤어요.","This weekend I played tennis for the first time.",""),
 ("경기 · 대회","match · tournament","테니스 경기를 보는 것도 재미있어요.","Watching tennis matches is fun too.","선수 = player."),
 ("건강해지다","to get healthier","건강해지고 싶어서 운동을 시작했어요.","I started exercising because I want to get healthier.","A + 아/어지다 = to become A."),
 ("아쉽다","to be a shame · disappointing","큰 대회가 별로 없어서 아쉬워요.","It’s a shame there aren’t many big tournaments.","ㅂ → 우: 아쉬워요, 아쉬운."),
 ("-게 되다","to come to · to end up","테니스를 좋아하게 됐어요.","I came to like tennis.","남편 때문에 테니스를 치게 됐어요."),
 ("V-는 편이에요","I tend to · I usually","주말에는 보통 집에서 쉬는 편이에요.","I usually relax at home on weekends.","Adjective: A-(으)ㄴ 편이에요 (치안이 좋은 편이에요). 살다 → 사는 편."),
 ("-(으)ㄹ 것 같아요","I think it will · it looks like","이 드라마는 무서울 것 같아요.","I think this drama will be scary.","무섭다 → 무서울, 어렵다 → 어려울, 힘들다 → 힘들."),
 ("-(으)려고 했는데","I was going to, but","드라마를 보려고 했는데 너무 피곤했어요.","I was going to watch the drama, but I was too tired.",""),
 ("-기 시작하다","to start doing","드라마를 보기 시작했어요.","I started watching a drama.","그만 보다 = to stop watching."),
 ("N밖에 없다","there is only N","8화밖에 없어요.","It only has eight episodes.","N화 = episode N."),
 ("짧다 / 길다","short / long","짧은 드라마예요.","It’s a short drama.","짧아요 / 길어요, 짧은 / 긴."),
 ("동네","neighborhood","우리 동네는 조용한 편이에요.","Our neighborhood is fairly quiet.",""),
 ("이사하다","to move (house)","2년 전에 아부다비로 이사했어요.","I moved to Abu Dhabi two years ago.","N(으)로 이사하다 / 이사 오다."),
 ("N 동안 살다","to live for N","2년 동안 아부다비에 살았어요.","I’ve lived in Abu Dhabi for two years.","얼마나 오래 살았어요? = how long have you lived there?"),
 ("계속 살다","to keep living somewhere","내년에도 이 동네에 계속 살고 싶어요.","I want to keep living in this neighborhood next year too.",""),
 ("교통이 편리하다 / 불편하다","transportation is convenient / inconvenient","버스는 있는데 지하철은 없어서 교통이 불편해요.","There are buses but no subway, so transportation is inconvenient.",""),
 ("치안이 좋다","to be safe (public safety)","치안은 좋은 편이지만 집값이 비싸요.","It’s pretty safe, but housing is expensive.",""),
 ("집값","housing prices","집값이 좀 비싸요.","Housing prices are a little high.","물가 = cost of living."),
 ("물가","cost of living · prices","인도네시아보다 물가가 비싸요.","The cost of living is higher than in Indonesia.","물가가 저렴하다 / 비싸다."),
 ("소음","noise","소음이 거의 없어서 조용해요.","There’s hardly any noise, so it’s quiet.","소음이 심하다 = very noisy."),
 ("생활 편의시설","everyday amenities","생활 편의시설이 적어요.","There aren’t many amenities.","편의시설이 많다 / 적다."),
 ("접근성이 좋다","to be easily accessible","우리 집은 접근성이 좋은 편이에요.","My home is fairly accessible.",""),
 ("N 거리에","N away (distance)","편의시설이 집에서 30분 거리에 있어요.","The amenities are 30 minutes from my house.","거리 = distance; 거리가 멀다 = far."),
 ("-기 좋다","good for doing","집 근처에 해변이 있어서 산책하기 좋아요.","There’s a beach near my house, so it’s nice for walks.",""),
 ("장점 / 단점","advantage / disadvantage","이 동네의 장점과 단점은 뭐예요?","What are the pros and cons of this neighborhood?",""),
 ("그래도","still · even so","교통이 불편해요. 그래도 이 동네가 좋아요.","Transportation is inconvenient. Still, I like this neighborhood.",""),
]

lesson_1211 = [
 ("생기다","to appear · to open (a new place)","집 근처에 새로운 카페가 생겼어요.","A new café opened near my house.","생겼어요 = came into existence."),
 ("감기에 걸리다","to catch a cold","감기에 걸렸어요.","I caught a cold.","감기에 걸렸어요, not 감기 걸렸어요 (in careful speech)."),
 ("낫다 (나아요)","to get better · to recover","빨리 나으세요!","Get well soon!","ㅅ drops: 나아요, 나으세요, 나았어요."),
 ("챙기다","to take care of · make sure to have","건강 잘 챙기세요. / 몸 잘 챙기세요.","Take good care of yourself.","우산 챙기세요 = don’t forget your umbrella."),
 ("들다","to carry · to lift","가방을 들어 드릴까요?","Shall I carry your bag for you?","ㄹ-stem: 들어요, 들어 드릴까요, 드는."),
 ("붓다 (부어요)","to pour","물을 부어 드릴까요?","Shall I pour the water for you?","ㅅ drops: 부어요, 부었어요."),
 ("돕다 (도와요)","to help","도와드릴까요?","Would you like some help?","ㅂ → 오: 도와요, 도와드릴게요. 도움 = help (noun)."),
 ("도움","help (noun)","도움이 필요해요?","Do you need help?","도움을 요청하다 / 받다 / 주다."),
 ("도움을 요청하다","to ask for help","다른 사람들이 도움을 요청하면 도와줄 거예요.","If people ask for help, I’ll help them.","Not 도움을 말하다."),
 ("추천하다","to recommend","식당을 추천해 드릴까요?","Shall I recommend a restaurant?","추천해 드릴게요 = I’ll recommend one."),
 ("알아보다","to look into · to find out","다른 호텔을 알아봐 드릴게요.","I’ll look for another hotel for you.","알아봐요, 알아봐 드릴까요."),
 ("알려주다","to let someone know · to tell","길을 알려 드릴까요?","Shall I tell you the way?","한국 사람들이 길을 알려 줬어요."),
 ("빌려주다","to lend","핸드폰을 빌려 드릴까요?","Shall I lend you my phone?","빌리다 = to borrow."),
 ("가져다 주다 / 드리다","to bring something to someone","물을 가져다 드릴까요?","Shall I bring you some water?","N 드릴까요? = would you like N? (just giving)."),
 ("택시를 부르다 (불러요)","to call a taxi","택시를 불러 드릴까요?","Shall I call a taxi for you?","르 → ㄹㄹ: 불러요, 불렀어요."),
 ("켜다 / 끄다","to turn on / off","에어컨을 켜 드릴까요?","Shall I turn on the AC?","켜다, not 키다. 불을 끄다 = turn off the light."),
 ("설명하다","to explain","뜻을 설명해 드릴까요?","Shall I explain what it means?","뜻 = meaning."),
 ("예약하다","to book · to reserve","식당을 예약하고 싶은데 한국어를 잘 못해요.","I want to book a restaurant, but I don’t speak Korean well.","제가 예약해 드릴까요?"),
 ("부탁드려요","yes, please · I’d appreciate it","네, 부탁드려요.","Yes, please.","부탁드리다 = to ask a favor (respectful); 부탁해요 less formal."),
 ("담요","blanket","담요를 드릴까요?","Would you like a blanket?",""),
 ("목도리","scarf","목도리를 드릴까요?","Would you like a scarf?","목 = neck."),
 ("셀카","selfie","셀카 찍어 드릴까요?","Shall I take a selfie for you?","From 셀프 카메라."),
 ("출입문","entrance door","출입문에서 문을 열어 드릴까요?","At the entrance: shall I open the door for you?","출입 = entry and exit."),
 ("짐","luggage · bags","짐이 너무 무거워요.","My luggage is too heavy.","무겁다 → 무거워요, 무거운."),
 ("길을 잃다 / 잃어버리다","to get lost","한국을 여행할 때 길을 잃었어요.","I got lost while traveling in Korea.","잃어버리다 also for things: 핸드폰을 잃어버렸어요."),
 ("못 -겠어요","I can’t manage to…","한국어 메뉴를 못 읽겠어요. 호텔을 못 찾겠어요.","I can’t read the Korean menu. I can’t find my hotel.","Softer than 못 읽어요."),
 ("-(으)ㄹ 때","when…","한국을 여행할 때 길을 잃었어요.","When I was traveling in Korea, I got lost.","여행할 때, 먹을 때, 바쁠 때."),
 ("-(으)ㄴ 적이 있어요","I have (done) before","다른 사람을 도와준 적이 있어요?","Have you ever helped someone?","도움을 받은 적이 있어요 = I have received help."),
 ("-아/어 드릴까요?","Shall I … for you? (respectful)","사진을 찍어 드릴까요?","Shall I take a picture for you?","Less formal: -아/어 줄까요?, casual: -아/어 줄까?"),
 ("-아/어 드릴게요","I’ll … for you","제가 읽어 드릴게요.","I’ll read it for you.","Offer = 드릴까요?, promise = 드릴게요."),
 ("N 드릴까요?","Would you like N?","따뜻한 물 드릴까요?","Would you like some warm water?","드리다 = to give (respectful). N 가져다 드릴까요? = shall I bring N?"),
]

lesson_1218 = [
 ("성격","personality","어떤 성격이에요?","What’s your personality like?",""),
 ("내성적이다","introverted","저는 내성적인 편이에요.","I tend to be introverted.","내 = inside. Before a noun: 내성적인."),
 ("외향적이다","extroverted · outgoing","제 친구는 외향적이에요.","My friend is outgoing.","외 = outside."),
 ("적극적이다","proactive · active","새로운 일에 적극적이에요.","I’m proactive about new things.","Opposite: 소극적이다."),
 ("소극적이다","passive · reserved","모임에서 소극적인 편이에요.","I tend to be reserved at gatherings.",""),
 ("소심하다","timid · hesitant","어렸을 때는 소심했어요.","I was timid when I was little.","소심해지다 = to get shy / hesitant."),
 ("꼼꼼하다","detail-oriented · meticulous","일할 때 꼼꼼한 편이에요.","I tend to be meticulous at work.",""),
 ("덜렁대다","to be careless · scatterbrained","가끔 덜렁대요.","I’m careless sometimes.","Verb: 덜렁대는 편이에요."),
 ("계획적이다","likes to plan ahead","여행할 때 계획적이에요.","I plan ahead when I travel.","MBTI J. 계획을 세우다 = to make a plan."),
 ("즉흥적이다","spontaneous","저는 즉흥적인 편이에요.","I tend to be spontaneous.","MBTI P."),
 ("신중하다","careful · cautious","새로운 것을 고를 때는 신중한 편이에요.","I tend to be cautious when choosing something new.","신중하게 = carefully."),
 ("고르다 (골라요)","to choose · to pick","옷을 신중하게 골라요.","I choose clothes carefully.","르: 골라요, 골랐어요, 고를 때."),
 ("심리학","psychology","대학교에서 심리학을 전공했어요.","I majored in psychology in college.","Pronounced [심니학]."),
 ("전공하다","to major in","심리학을 전공했어요.","I majored in psychology.","전공 = major (noun)."),
 ("낯을 가리다","to be shy around new people","저는 낯을 많이 가리는 편이에요.","I tend to be shy around new people.","Verb: 가리는 편이에요."),
 ("사람들과 잘 어울리다","to get along well with people","저는 사람들과 잘 어울리는 편이에요.","I tend to get along well with people.","N과/와 어울리다."),
 ("친해지다","to become close · get to know","친해지면 말을 많이 해요.","Once we’re close, I talk a lot.","친하다 + 아/어지다."),
 ("먼저 다가가다","to approach someone first","먼저 다가가는 편이에요.","I tend to approach people first.",""),
 ("눈치","social awareness","눈치가 빠른 편이에요.","I’m pretty good at reading the room.","눈치를 보다 / 빠르다 / 느리다 / 없다 / 채다."),
 ("눈치를 보다","to watch others’ reactions · worry what they think","새로운 사람을 만나면 눈치를 많이 봐요.","When I meet new people, I worry a lot about how they react.",""),
 ("눈치가 빠르다 / 느리다","quick / slow to pick up on cues","제 친구는 눈치가 빨라요.","My friend is good at reading the room.","빨라요 / 느려요."),
 ("눈치가 없다","bad at reading the room","제 친구는 눈치가 조금 없어요.","My friend isn’t very good at picking up on cues.",""),
 ("눈치를 채다","to notice · to catch on","제 기분을 바로 눈치를 챘어요.","He noticed my mood right away.","Similar: 알아차리다."),
 ("알아차리다","to notice · to realize","친구가 기분이 안 좋으면 바로 알아차려요.","If a friend is in a bad mood, I notice right away.",""),
 ("예민하다","sensitive · irritable","피곤하면 예민해져요.","When I’m tired, I get irritable.",""),
 ("긴장하다 / 긴장되다","to be nervous / to get nervous","발표할 때 긴장해요.","I get nervous when I give a presentation.","발표하다 = to present."),
 ("실수하다","to make a mistake","긴장하면 실수를 많이 해요.","If I’m nervous, I make many mistakes.","작은 실수도 놓치지 않아요 = I don’t miss even small mistakes."),
 ("짜증이 나다","to get annoyed","피곤하면 작은 일에도 짜증이 나요.","When I’m tired, even small things annoy me.",""),
 ("놓치다","to miss (a mistake, a chance)","작은 실수도 놓치지 않아요.","I don’t miss even small mistakes.",""),
 ("참여하다","to take part","새로운 활동이 있으면 먼저 참여해요.","If there’s a new activity, I join first.","활동 = activity."),
 ("고치다","to fix · to change (a habit)","고치고 싶은 성격이 있어요?","Is there anything about your personality you’d like to change?",""),
 ("비슷하다","to be similar","MBTI와 실제 성격이 비슷해요.","My MBTI and my actual personality are similar.","-다고 생각해요 = I think that."),
 ("미리","in advance","호텔을 미리 예약해요.","I book hotels in advance.",""),
 ("어렸을 때","when I was a child","어렸을 때는 소심했어요.","When I was little, I was timid.","-았/었을 때 = when (past)."),
 ("-(으)면","if · when (condition → result)","새로운 사람을 만나면 소심해져요.","When I meet new people, I get shy.","Focus on condition and result."),
 ("-(으)ㄹ 때 vs -(으)면","when (time, situation) vs if/when (condition)","여행할 때 즉흥적인 편이에요.","I tend to be spontaneous when I travel.","Focus on the time / situation. 고를 때, 일할 때."),
 ("A-아/어지다","to become A","새로운 일을 시작할 때는 소심해져요.","I get hesitant when I start something new.","소심해지다, 친해지다, 예민해지다, 건강해지다."),
]

d1 = genanki.Deck(2059400110, "Korean 1-1::Words I forget")
d2 = genanki.Deck(2059400111, "Korean 1-1::2026-12-03 연말 계획")
d3 = genanki.Deck(2059400112, "Korean 1-1::2026-11-28 테니스 · 동네")
d4 = genanki.Deck(2059400113, "Korean 1-1::2026-12-11 도움 주기")
d5 = genanki.Deck(2059400114, "Korean 1-1::2026-12-18 성격과 MBTI")
for row in forgotten: d1.add_note(N(*row, tags=("forgotten","korean-1-1")))
for row in lesson:    d2.add_note(N(*row, tags=("lesson-2026-12-03","korean-1-1")))
for row in lesson_1128: d3.add_note(N(*row, tags=("lesson-2026-11-28","korean-1-1")))
for row in lesson_1211: d4.add_note(N(*row, tags=("lesson-2026-12-11","korean-1-1")))
for row in lesson_1218: d5.add_note(N(*row, tags=("lesson-2026-12-18","korean-1-1")))
genanki.Package([d1, d2, d3, d4, d5]).write_to_file("korean_lessons.apkg")

with open("lessons_vocab.tsv","w",encoding="utf-8",newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["deck","korean","english","example","example_en","note"])
    for row in forgotten: w.writerow(["Words I forget",*row])
    for row in lesson:    w.writerow(["2026-12-03 연말 계획",*row])
    for row in lesson_1128: w.writerow(["2026-11-28 테니스 · 동네",*row])
    for row in lesson_1211: w.writerow(["2026-12-11 도움 주기",*row])
    for row in lesson_1218: w.writerow(["2026-12-18 성격과 MBTI",*row])
print(len(forgotten), len(lesson), len(lesson_1128), len(lesson_1211), len(lesson_1218))
