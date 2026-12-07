# -*- coding: utf-8 -*-
from pathlib import Path

CSS = Path(r"F:\雅思2026\口语练习.html").read_text(encoding="utf-8").split("</style>")[0] + "</style>\n"

def topic(tid, tag, title, blocks, back):
    parts = [f'<article class="topic" id="{tid}">', f'<span class="tag">{tag}</span>', f"<h3>{title}</h3>"]
    for b in blocks:
        if b[0] == "cue":
            items = "".join(f"<li>{x}</li>" for x in b[1])
            parts.append(f'<div class="cue">You should say:<ul>{items}</ul></div>')
        elif b[0] == "q":
            parts.append(f'<p class="q">{b[1]}</p>')
        else:
            parts.append(f'<p class="a">{b[1]}</p>')
    parts.append(f'<a class="back" href="#{back}">↑ 回 {back.replace("part","Part ").title()} 目录</a>')
    parts.append("</article>")
    return "\n".join(parts)

# --- Part 1: ~35-45s each (~80-100 words) ---
P1 = []

P1.append(("p1-work", "Part 1 · 约 40 秒/题", "Work or study", [
("q", "Do you work or are you a student?"),
("a", "I’m a recent graduate, and right now I’m in a kind of transition period. I’m not in a permanent full-time job yet, but I’m treating weekdays seriously: I do project practice in the morning, review English in the afternoon, and sometimes help with short freelance tasks. So if I have to describe myself, I’d say I’m between study and work, and I’m using this stage to build skills rather than just waiting for an offer."),
("q", "What do you like about your studies / daily routine now?"),
("a", "What I like most is that I can decide the focus of the day. If speaking needs more attention, I can spend a whole morning on it without worrying that a fixed class will interrupt me. That flexibility also forces me to be responsible, because nobody is checking attendance. When I finish a clear task list, I get a stronger sense of progress than I used to get from simply sitting through lectures."),
("q", "Is it important to enjoy your work or study?"),
("a", "Yes, I think enjoyment matters more than people admit. If you completely dislike what you’re doing, you can still force yourself for a short time, but the quality drops and you burn out quickly. When you care about the content, you notice details, ask better questions, and remember things longer. Even difficult days feel acceptable if there’s a feeling that you’re moving somewhere useful."),
]))

P1.append(("p1-hometown", "Part 1 · 约 40 秒/题", "Hometown", [
("q", "Where is your hometown?"),
("a", "I’m from Wuhan, a large city in central China. It’s known for its rivers, bridges and universities, and because it’s a transport hub, people from many provinces pass through. The summers can be extremely hot, but the city still feels lively all year. For me, hometown doesn’t just mean the place I was born; it also means the neighbourhoods where I know which shops open late and which parks are quiet in the evening."),
("q", "What do you like about it?"),
("a", "I like the contrast. In one afternoon you can walk along the riverside, then take the metro and arrive in a modern shopping area. Food culture is another reason I enjoy living there: you don’t need a special occasion to eat well. More importantly, I have friends and relatives nearby, so even when life feels stressful, there’s always somewhere familiar to go back to."),
("q", "Has your hometown changed much?"),
("a", "It has changed a lot. Public transport is much more convenient than when I was a child, and there are more parks and walking paths. At the same time, some quiet streets have become crowded, and housing feels more expensive. I don’t think change is automatically good or bad; it depends on whether daily life becomes easier. For short trips, I now go out earlier to avoid peak hours."),
]))

P1.append(("p1-home", "Part 1 · 约 40 秒/题", "Home / accommodation", [
("q", "What kind of home do you live in?"),
("a", "I live in a flat in the city centre with my family. It isn’t a large apartment, but the layout is practical: we have a living room, two bedrooms and a small balcony. Because it’s in a central area, we can reach the metro and supermarket without spending much time commuting. I used to want a bigger place, but I’ve realised that a well-arranged flat can feel more comfortable than a large empty one."),
("q", "What do you like about your home?"),
("a", "I especially like the living room in the afternoon, when natural light comes in. That’s where I read, practise speaking quietly, and talk with my family after dinner. The balcony is also useful, even though it’s small; we keep a few plants there, and it makes the flat feel less closed-in. Home, for me, is less about decoration and more about whether I can relax and focus."),
("q", "Would you like to move in the future?"),
("a", "Possibly, yes. If I move, I’d look for a quieter place near a park, even if it means living a bit farther from the busiest streets. I don’t need luxury furniture or a huge kitchen. What I want is better sleep, less noise at night, and a desk area where I can study without being interrupted every few minutes."),
]))

P1.append(("p1-area", "Part 1 · 约 40 秒/题", "The area you live in", [
("q", "Do you like the area you live in?"),
("a", "Overall, yes. It’s a practical neighbourhood rather than a scenic one. There’s a supermarket downstairs, a metro station within walking distance, and a small park where people exercise after work. That combination saves me a lot of time. The only downside is that evenings can be noisy near the main road, so I usually keep the window half closed when I need to concentrate."),
("q", "What is the area famous for?"),
("a", "It isn’t a tourist destination, but locals know it for its food streets. After about seven in the evening, small restaurants and noodle shops fill up quickly. Students and office workers both go there because the prices are reasonable and you don’t have to book ahead. If a friend visits me, I often take them there first, because it shows the everyday side of the city better than a shopping mall."),
("q", "How could the area be improved?"),
("a", "I’d improve the bike lanes and add clearer rubbish-sorting points. Right now, cycling feels a bit unsafe when cars turn suddenly, so many people just drive even for short distances. If the area made walking and cycling easier, traffic would be lighter and the streets would feel more pleasant at night as well."),
]))

P1.append(("p1-shoes", "Part 1 · 约 40 秒/题", "Shoes", [
("q", "Do you like buying shoes?"),
("a", "Not really. I’m the kind of person who buys shoes only when the old ones are worn out. Comfort matters more to me than fashion, especially because I walk a lot around the city. If a pair looks stylish but hurts after twenty minutes, I won’t keep it. I’d rather own three reliable pairs than a cupboard full of shoes I never wear."),
("q", "Have you ever bought shoes online?"),
("a", "Yes, several times, but I’m cautious. I always check the size chart, read comments about whether the shoes run small, and look at photos from real buyers. Even then, there’s a risk. When I have time, I still prefer trying them on in a shop, because fit is hard to judge from a screen. Online shopping is convenient, but for shoes I don’t want to gamble too much."),
("q", "Do you have a favourite pair?"),
("a", "I have a pair of plain white sneakers that I wear almost every day. They’re easy to match with jeans or casual trousers, and they’ve survived a surprising amount of walking. They aren’t expensive, but they’ve become familiar, almost like part of my routine. When I put them on, I feel ready to go out without thinking about what else to wear."),
]))

P1.append(("p1-watches", "Part 1 · 约 40 秒/题", "Watches", [
("q", "Do you wear a watch?"),
("a", "I stopped wearing one for a few years because my phone seemed enough. Recently I started again with a simple watch, and I was surprised by how useful it is. I can check the time in class or on the metro without unlocking a screen or getting distracted by messages. It’s a small change, but it makes my day feel a bit more orderly."),
("q", "Have watches become less popular?"),
("a", "For purely telling the time, maybe yes, because phones are everywhere. But as an accessory, watches are still popular. Some people wear them to look more formal at work, and others collect them as a kind of personal style. So I wouldn’t say watches are disappearing; their function has just shifted from necessity to choice."),
("q", "Would you spend a lot of money on a watch?"),
("a", "Probably not. If a watch is accurate and comfortable, that’s enough for me. I’d rather spend money on travel, books or study tools. Of course I understand why some people enjoy high-end watches, but for my lifestyle, a reliable mid-range one makes more sense."),
]))

P1.append(("p1-tired", "Part 1 · 约 40 秒/题", "Tiredness", [
("q", "When do you usually feel tired?"),
("a", "I usually feel tired in the late afternoon, especially after staring at a screen for several hours. It’s more mental fatigue than physical exhaustion. My eyes feel dry, and my concentration drops, even if I haven’t done any hard exercise. That’s why I try to break long study sessions into shorter blocks instead of pushing straight through."),
("q", "What do you do to feel less tired?"),
("a", "The first thing I do is stand up and stretch. Then I make tea or walk downstairs for ten minutes. Fresh air helps more than another cup of coffee, at least for me. If I’m still tired, I accept that I need a short rest rather than forcing low-quality work. Resting for fifteen minutes often saves me from wasting a whole evening."),
("q", "Do young people stay up late too often?"),
("a", "Many do. Short videos and group chats make it easy to lose track of time, and suddenly it’s past midnight. I try to put my phone away half an hour before bed, though I’m not perfect. When I sleep late, the next morning is always worse, so I’ve learned that staying up for ‘just one more video’ is rarely worth it."),
]))

P1.append(("p1-social", "Part 1 · 约 40 秒/题", "Social media", [
("q", "Do you use social media often?"),
("a", "Yes, I open social media every day, but I’ve become much more selective. I mainly follow learning accounts, news summaries and a few close friends. I unfollowed a lot of pages that only made me scroll without learning anything. So I still use social media, but I try to treat it as a tool rather than a place where I disappear for an hour."),
("q", "What are the advantages?"),
("a", "The biggest advantage is speed. You can get updates, explanations and recommendations within minutes. It’s also an easy way to keep in touch with people who live in other cities. For study, I sometimes find clear examples or short discussions that help me understand a topic faster than reading a long article alone."),
("q", "Does social media waste time?"),
("a", "It can, definitely, if you open it with no purpose. One short video leads to another, and you only notice the time when your neck starts hurting. I set app timers on the more addictive platforms, and that helps. The problem isn’t social media itself; it’s using it as automatic entertainment whenever you feel slightly bored."),
]))

P1.append(("p1-morning", "Part 1 · 约 40 秒/题", "Morning routines", [
("q", "What do you usually do in the morning?"),
("a", "I get up, drink a glass of water, and open a short English list while breakfast is being prepared. It might be ten sentences or a Part 1 question. Starting with something small but useful makes the rest of the day feel more organised. After that I check my plan for the day, so I don’t waste the first hour deciding what to do."),
("q", "Are you a morning person?"),
("a", "Not naturally. Left alone, I’d happily stay in bed longer. But on weekdays I’ve trained myself to get up at a fixed time. Once I’m actually standing and washing my face, I’m fine. The hardest moment is the first two minutes. After that, mornings can be surprisingly productive."),
("q", "Do you prefer mornings or evenings for study?"),
("a", "Mornings, without doubt. My mind is clearer, and there are fewer messages coming in. In the evening I can still study, but I’m more easily distracted by tiredness or random thoughts about the whole day. If I have an important task, I try to finish the difficult part before noon."),
]))

P1.append(("p1-photo", "Part 1 · 约 40 秒/题", "Taking photos", [
("q", "Do you like taking photos?"),
("a", "Yes, but I’m selective. I don’t photograph every meal or every corner of a shopping mall. I take pictures when the light is good, when I’m travelling, or when I want to remember a specific moment clearly. For me, photos are a way of keeping details that memory alone might lose."),
("q", "Do you prefer photos or videos?"),
("a", "I prefer photos most of the time. A strong photo is quick to revisit, and it doesn’t demand as much attention as a video. Videos are better when sound or movement matters, for example a busy market or a performance. In daily life, though, I find photos easier to organise and look back on."),
("q", "Is it important to keep old photos?"),
("a", "I think it is. Old photos show how people and places have changed, and they often bring back feelings you can’t reconstruct from text messages. Sometimes I look at pictures from a few years ago and realise I’ve grown more than I noticed day by day. That’s why I back them up instead of leaving everything only on one phone."),
]))

P1.append(("p1-rubbish", "Part 1 · 约 40 秒/题", "Rubbish and recycling", [
("q", "Do you recycle at home?"),
("a", "Yes. At home we separate paper, plastics, glass and food waste. At the beginning it felt troublesome, because you have to rinse containers and remember which bin is which. After a few weeks it became automatic. Now if I throw everything into one bag, it actually feels wrong."),
("q", "Is recycling common in your country?"),
("a", "It’s becoming more common, especially in large cities where the rules are clearer and there are enough collection points. In some smaller places, people are willing to recycle but don’t have convenient facilities. So the habit spreads faster where the system makes it easy, not just where posters tell people to care."),
("q", "How can people reduce rubbish?"),
("a", "The simplest methods are still the most effective: refuse unnecessary packaging, carry a reusable bottle and bag, and think twice before buying cheap things you don’t need. Recycling helps, but reducing waste from the start is better. If people only sort rubbish after buying too much, the problem never really shrinks."),
]))

P1.append(("p1-walk", "Part 1 · 约 40 秒/题", "Walking or driving", [
("q", "Do you usually walk or drive to places near your home?"),
("a", "I usually walk if the place is within fifteen or twenty minutes. There’s a supermarket and several small shops nearby, so walking is often faster than waiting for a parking space. I only take a taxi or the metro when I’m carrying heavy bags or when the weather is really bad."),
("q", "Do you like walking?"),
("a", "Yes. Walking clears my head, especially after long screen time. I also notice small details in the neighbourhood that I’d miss on a bus: seasonal trees, new cafés, or neighbours chatting downstairs. It’s quiet exercise, and it doesn’t require special equipment, which makes it easy to keep doing."),
("q", "When do you prefer to drive / take transport?"),
("a", "I prefer transport when the distance is longer, when I’m in a hurry, or when it’s raining heavily. For short sunny-day trips, walking still feels better because I stay flexible: I can stop somewhere, change direction, or just enjoy the street without worrying about traffic."),
]))

# --- Part 2: ~1.5 minutes (~220-250 words) ---
P2 = []

P2.append(("p2-met", "Part 2 · 约 1.5 分钟", "Describe a person you only met once recently and want to know more about", [
("cue", ["who the person was", "when and where you met", "what you talked about", "and explain why you want to know more about this person"]),
("a", "I’d like to talk about a young designer I met only once at a small local exhibition about a month ago. I went there on a Saturday afternoon with a classmate, mainly because the event was free and close to the metro station. At first I was just walking past a set of posters about everyday objects: old keys, street signs, and plastic stools that you see outside restaurants. While I was looking at one poster, the designer herself was standing nearby and quietly asked whether I noticed the shadows in the photo. That short question started a conversation of maybe ten minutes. She explained that she collects ideas from ordinary streets rather than from famous landmarks, and that she often sketches on the bus after work. She works part-time in a studio, takes on small commercial projects, and still tries to keep one evening a week for personal work. What impressed me was that she didn’t try to sound glamorous. She talked about patience, noticing details, and accepting that inspiration usually comes from boring places. I want to know more about her because she seems to have found a practical way to keep creating without waiting for perfect conditions or a big opportunity. Most people I meet either complain that they’re too busy or wait for motivation. She simply builds tiny habits into her day. If I ever meet her again, I’d ask how she protects her focus, how she deals with clients who want something trendy but empty, and whether she believes ordinary cities can still produce original work. That one conversation stayed with me longer than many longer meetings."),
]))

P2.append(("p2-plants", "Part 2 · 约 1.5 分钟", "Describe a person you know who likes growing plants", [
("cue", ["who the person is", "what plants they grow", "how they take care of the plants", "and explain why they enjoy growing plants"]),
("a", "The person I’d choose is my neighbour, Mrs Chen, who is in her fifties and has turned a narrow balcony into a surprisingly full garden. She grows mint, chilli peppers, spring onions and a few flowering plants that attract bees in summer. None of this looks expensive, but it’s carefully arranged so that every pot gets enough light. Every morning before she leaves for work, she waters the plants and checks whether any leaves have turned yellow. At weekends she changes the soil, trims dead parts, and sometimes chats with other neighbours about which plants survive the city’s heat. She also keeps a small notebook where she writes down when she planted something and whether it grew well. She enjoys growing plants because it gives her a quiet routine that doesn’t depend on screens or other people’s schedules. She once told me that when office work feels messy, fifteen minutes with plants makes her feel she can still improve something with her own hands. I think that’s the real reason she continues even in winter, when the balcony looks much emptier. For her, plants are not just decoration. They’re a small system she can care for, observe and slowly improve. Watching her has also changed me a little: I used to think gardening required a house and a big yard, but she proves that consistency matters more than space."),
]))

P2.append(("p2-plan", "Part 2 · 约 1.5 分钟", "Describe a plan that you had to change recently", [
("cue", ["what the plan was", "why you made it", "why you had to change it", "and explain how you felt about the change"]),
("a", "Recently I planned a weekend trip to a nearby city with two classmates. We had already booked a hostel, checked the train times, and made a simple list of museums and food streets we wanted to visit. The plan mattered because we had been studying intensively for weeks and needed a short break that still felt organised. Two days before departure, one classmate developed a fever, and the weather forecast changed into heavy rain for the whole weekend. At first we tried to keep the plan by delaying the trip, but the hostel cancellation rules and our schedules made that difficult. In the end we cancelled the booking and replaced the trip with a local day: a focused study session in the morning, lunch together, and a film in the afternoon. My first reaction was disappointment, because I had already imagined walking around a new city. I even felt a bit annoyed that something outside our control could ruin a plan so quickly. After we changed it, though, I realised that forcing the original idea would have been selfish and stressful. We still rested, nobody wasted much money, and my classmate could recover properly. Looking back, the experience taught me that a good plan isn’t the one that never changes; it’s the one that can protect people’s health and energy when conditions shift. Since then, when I make plans, I leave a little room for a Plan B instead of treating every detail as fixed."),
]))

P2.append(("p2-news", "Part 2 · 约 1.5 分钟", "Describe a piece of local news that people are interested in", [
("cue", ["what the news was", "when you heard about it", "how people reacted", "and explain why people were interested"]),
("a", "A piece of local news that attracted a lot of attention last month was the opening of a new riverside walking path near my district. I first saw it in a community chat group, where neighbours shared photos of the night lights and the newly planted trees. Later the same story appeared on local social media, and within a day everyone seemed to be talking about it. People were interested because the riverside area used to feel inconvenient and a bit unsafe after dark. For years residents had asked for a better place to walk, jog and take children out in the evening. When the path finally opened, some neighbours were excited and went there immediately; others worried that it would become noisy or overcrowded at night. A few people also discussed whether the project would raise rents in nearby buildings. I think the news spread quickly because it was concrete and close to daily life. Unlike distant national headlines, this story could change how people spent their evenings, how children played, and how safe the area felt. For me, it was a reminder that local improvements often matter more to ordinary citizens than abstract big news. Even now, when I walk past the river, I notice more families than before, which shows that one practical project can quietly reshape a neighbourhood."),
]))

P2.append(("p2-city", "Part 2 · 约 1.5 分钟", "Describe a city you have been to and would like to visit again", [
("cue", ["which city it was", "when you went there", "what you did", "and explain why you want to visit it again"]),
("a", "I’d like to visit Chengdu again. I went there for five days last spring with a friend, and we deliberately kept the schedule light. On the first morning we visited the panda base early to avoid the biggest crowds. In the following days we spent long afternoons in teahouses, walked through older neighbourhoods, and tried local dishes without rushing from one tourist site to another. What stayed with me wasn’t a single famous attraction, but the pace of life. People seemed willing to sit, talk and enjoy small things for a long time. I also liked the mix of modern shopping streets and quieter residential areas where you can still hear mahjong tiles and see residents chatting outside. I want to go back because I felt I only scratched the surface. Five days were enough for a first impression, but not enough for museums, bookshops and the quieter districts outside the centre. Next time I’d stay in a less touristy area, visit one or two cultural places properly, and leave more free time for walking. The food alone would justify a second trip; there were so many local snacks I never managed to try. For me, Chengdu is the kind of city that rewards a slower return visit rather than a checklist holiday."),
]))

P2.append(("p2-journey", "Part 2 · 约 1.5 分钟", "Describe a memorable journey you took", [
("cue", ["where you went", "how you travelled", "who you went with", "and explain why it was memorable"]),
("a", "One of my most memorable journeys was an overnight train trip I took with my cousin to visit our grandparents. We left in the evening and arrived early the next morning. The train wasn’t luxurious, but we had window seats and enough time to talk without constantly checking the clock. I remember buying instant noodles, sharing snacks, and watching small stations pass by under yellow lights. Outside the window, towns appeared and disappeared so quickly that the journey felt like a moving film. What made it memorable was not comfort, but the feeling of transition. For a few hours I wasn’t studying or answering messages; I was simply between two places, listening to my cousin talk about his first job and the mistakes he had made. When we arrived, our grandparents were already waiting with breakfast, and the tiredness suddenly felt worthwhile. Looking back, the destination mattered, of course, but the slow journey itself made the visit more meaningful. If we had taken a flight, we would have saved time, yet we would have lost those quiet conversations. That trip taught me that travel isn’t only about arriving; sometimes the in-between hours are what you remember years later."),
]))

P2.append(("p2-clothes", "Part 2 · 约 1.5 分钟", "Describe a piece of clothing you wore for a special occasion", [
("cue", ["what the clothing was", "when you wore it", "where you got it", "and explain why it was special"]),
("a", "I’d like to describe a dark blue jacket I wore to my graduation ceremony. It wasn’t designer clothing, and it didn’t have any famous logo. About a week before the ceremony, my mother went with me to a local shop and helped me choose something simple but neat. I remember trying on several jackets that either looked too formal or felt uncomfortable around the shoulders. When I finally put on this one, it fitted well enough that I stopped thinking about clothes and started thinking about the day itself. On the ceremony day I was nervous about speeches, group photos and saying goodbye to classmates. Wearing something tidy didn’t remove the nervousness, but it made me feel prepared, as if I had taken the occasion seriously. After the ceremony we took family photos near the campus gate, and every time I look at those pictures I remember a mixture of pride, exhaustion and relief. I still wear the jacket for interviews and more formal meetings. It has become a kind of personal reminder that small preparations can change the way you carry yourself. The jacket is special not because it was expensive, but because it belongs to a turning point in my life."),
]))

P2.append(("p2-law", "Part 2 · 约 1.5 分钟", "Describe a law about environmental protection", [
("cue", ["what the law is", "when you learned about it", "who it affects", "and explain why it is important"]),
("a", "One environmental rule I notice often in daily life is the restriction on free plastic bags in many local shops. I first became aware of it when cashiers started asking whether I really needed a bag and then charging a small fee if I did. At the beginning I found it slightly inconvenient, because I wasn’t used to carrying a reusable bag. The rule affects almost everyone who buys daily goods: students, office workers, parents shopping after work, and small shop owners as well. Some people complained at first and said the fee was just another cost. Gradually, though, more shoppers began bringing their own bags, and using a free plastic bag stopped feeling automatic. I think the rule is important not because one bag alone destroys the environment, but because it interrupts a careless habit. When a behaviour becomes even a little inconvenient or costly, people start thinking before they waste something. Over time, those tiny decisions reduce rubbish and make environmental protection feel like part of ordinary shopping rather than a distant slogan. It also shows that effective rules don’t always need to be dramatic; sometimes a small design change in daily life works better than a big speech."),
]))

# --- Part 3: ~2-3 minutes each (~300-380 words) ---
P3 = []

P3.append(("p3-people", "Part 3 · 每题约 2–3 分钟", "Meeting people &amp; relationships", [
("q", "Why do some people leave a strong impression even after a short meeting?"),
("a", "I think a strong first impression usually comes from a rare combination of clarity and warmth. Many people can be polite, and many people can be clever, but fewer can explain an idea simply while also making the other person feel heard. When someone does both in a short conversation, your brain marks them as different. Another reason is timing. If you meet a person at a moment when you’re looking for inspiration, advice, or a new way of working, even a ten-minute talk can feel bigger than it objectively is. Body language matters too: steady eye contact, a calm pace, and the willingness to ask a real question instead of performing. In contrast, people who only talk about themselves, or who use a lot of empty big words, often disappear from memory quickly. So the impression isn’t magic. It’s that the person gives you something useful and emotionally genuine in a short time, and that combination is scarce enough to stay with you."),
("q", "Do people today have fewer close friends than before?"),
("a", "In many cases, yes, though it depends on how we define ‘friends’. Today people often have wider circles online: classmates from different years, colleagues from short projects, and acquaintances from social media. Contact is easy, so it looks as if everyone is connected. But close friendship still requires shared time, emotional honesty and the ability to ask for help without embarrassment. Those things are harder to maintain when schedules are packed and conversations are broken into short messages. Another issue is that online interaction can create a false sense of closeness. You may know what someone ate today without knowing how they are actually coping with pressure. Older generations sometimes had fewer distant contacts, but their friendships were rooted in repeated face-to-face routines: commuting together, living nearby, or working in the same place for years. I’m not saying the past was better in every way. I am saying that technology expands weak ties faster than it builds strong ones. If people want close friends today, they usually have to protect time for them deliberately rather than waiting for friendship to happen by accident."),
("q", "Is it better to meet people online or face to face?"),
("a", "They are useful for different stages. Online meeting is efficient for first contact, especially when people live in different cities or belong to specialised interest groups. You can filter by topic, join a discussion, and decide relatively quickly whether someone is worth knowing better. It’s also less intimidating for shy people. However, face-to-face interaction is better for judging real compatibility. Tone, timing, humour and small reactions are much clearer in person, and it’s harder to hide behind edited messages. A person who seems supportive in text may interrupt constantly in real life, or the opposite. So I wouldn’t choose only one. A practical approach is to start online when necessary, then move important relationships offline as soon as possible. For study partners, work collaborators and close friends, real-world interaction usually builds trust faster. Online tools should support the relationship, not replace the evidence you get from spending actual time together."),
]))

P3.append(("p3-plans", "Part 3 · 每题约 2–3 分钟", "Plans, decisions and change", [
("q", "Why do people need to change their plans?"),
("a", "Because reality rarely follows a perfect script. Weather changes, people get ill, budgets shrink, transport is delayed, and other people’s decisions can suddenly affect yours. Even when you plan carefully, you are still making assumptions about conditions you don’t fully control. That’s why changing a plan is not automatically a failure; sometimes it’s the only intelligent response. The key skill is to adjust without losing the main purpose. For example, if the purpose of a weekend plan is rest, then replacing a trip with a quieter local day can still achieve the goal. If the purpose is learning, then switching methods may be better than forcing an ineffective schedule. People get stressed when they treat every detail as sacred. A healthier attitude is to separate core goals from flexible arrangements. Plans are tools, not promises from the universe. The more complex life becomes, the more often good planning includes a realistic Plan B."),
("q", "Are young people more flexible than older people?"),
("a", "Young people often look more flexible because they adapt to new apps, new slang and new career paths faster. They may also have fewer fixed responsibilities such as mortgages or long-term management roles, so changing direction seems easier from the outside. But flexibility is not only about speed of accepting new things. Older people may change more slowly at first, yet they often recover from setbacks with less panic because they have seen similar situations before. They may know which problems are temporary and which ones need serious action. So age alone doesn’t decide flexibility. Personality, past experience and whether someone has practised uncertainty matter more. A young person who has never had a plan fail may collapse when the first big change arrives. An older person who has rebuilt routines several times may stay calm. In short, youth can make certain kinds of change easier, but emotional flexibility is trained rather than gifted by age."),
("q", "Should schools teach students how to manage change?"),
("a", "Yes, because students already live inside constant change: exam formats shift, technology updates, career advice contradicts itself, and social expectations move quickly. If schools only deliver fixed knowledge and one ‘correct’ path, graduates may feel personally broken whenever life refuses to follow the textbook. Managing change can be taught in practical ways. Group projects with changing requirements, case discussions about failed plans, and reflection after setbacks all help. Teachers don’t need a separate dramatic course called ‘change management’; they need to normalise adjustment as part of learning. Students should practise asking, ‘What is the real goal, and what can be redesigned?’ That single question is useful in study, work and relationships. Of course schools can’t remove uncertainty from life. What they can do is reduce the fear that any changed plan equals failure. If young people learn that earlier, they waste less energy on blame and more on solving the next step."),
]))

P3.append(("p3-cities", "Part 3 · 每题约 2–3 分钟", "Cities, travel and local life", [
("q", "What makes a city worth visiting more than once?"),
("a", "A city is worth a second visit when it has layers. If everything important can be finished in two busy days, one trip is usually enough. But some cities keep revealing themselves: different neighbourhoods, seasonal food, local routines, museums you skipped the first time, and quieter streets behind the tourist map. Another reason is emotional unfinished business. Maybe you liked the atmosphere but felt rushed, so you leave with the sense that you only saw the surface. Practical factors matter too. Good public transport, walkable areas and a range of prices make it easier to return without spending a fortune. I also think hospitality and everyday life matter more than one famous landmark. A landmark is impressive once; a city’s rhythm can be enjoyable many times. So the cities people revisit are rarely the ones that only look good in photos. They’re the ones that still feel alive after the camera is put away."),
("q", "Do local news stories matter more than national news?"),
("a", "For daily decisions, local news often matters more. Whether a new metro line opens, whether a park is renovated, or whether rubbish collection changes can affect your evening routine immediately. National news is still important because it shapes bigger trends in economy, education and policy, but it can feel abstract until it reaches your street. Local stories also create shared conversation among neighbours. People discuss them not as distant events but as things that might change rents, noise, safety or school choices. That said, ignoring national and international news completely is risky, because local life sits inside larger systems. A balanced approach is to follow local news for concrete living conditions and national news for direction. If I had to choose which one people underestimate, I’d say local news. Many citizens know celebrity headlines better than the public projects happening ten minutes from home."),
("q", "How can tourism help a city without harming residents?"),
("a", "Tourism helps when it brings income and cultural exchange without pushing residents out of their own streets. To achieve that, cities need clear limits and better design. First, protect residential areas from constant tour-bus traffic and late-night noise. Second, improve public transport so visitors don’t all depend on taxis in the centre. Third, spread attractions across more districts so one old neighbourhood doesn’t carry the whole burden. Pricing and crowd control also matter during peak seasons. If tourism only serves hotels and souvenir shops, residents eventually feel like extras in someone else’s holiday. The best version of tourism is when visitors spend money while locals still feel that the city belongs to them. That requires planning, not just advertising. A city should ask not only ‘How do we attract more people?’ but also ‘What quality of life must remain after they leave?’ Without that second question, short-term profit turns into long-term resentment."),
]))

P3.append(("p3-env", "Part 3 · 每题约 2–3 分钟", "Environment and responsibility", [
("q", "Are environmental laws effective?"),
("a", "They can be effective when they are specific, enforceable and connected to daily behaviour. A vague slogan such as ‘care for nature’ changes little, because nobody knows what to do differently tomorrow morning. By contrast, a clear rule with a small cost, a fine, or a practical alternative can shift habits quickly. Plastic-bag fees are a simple example: once free bags disappear, many people start carrying reusable ones. Effectiveness also depends on infrastructure. If a city demands recycling but provides too few collection points, the law becomes an empty performance. Education still matters, because people cooperate more willingly when they understand the reason and can see results. So laws are not magic, and they are not useless either. They work best as part of a system that includes facilities, feedback and fair enforcement. Without those supports, even a well-written environmental law stays on paper."),
("q", "Should individuals or governments do more for the environment?"),
("a", "Both sides matter, and blaming only one is usually a way to avoid responsibility. Individuals control repeated daily choices: how they commute for short distances, whether they waste food, and whether they buy things they don’t need. Those choices look small, but millions of them create huge pressure. Governments, meanwhile, control industry standards, public transport, energy policy and urban design. An individual cannot rebuild a metro system or regulate factories alone. If governments do nothing, personal effort feels endless and unfair. If individuals do nothing, even good policies lack social support. The most useful attitude is shared pressure: citizens change habits and also demand better systems; governments set rules and make cleaner options convenient. Progress is slower when each side waits for the other to move first. Environmental problems are collective, so the response has to be collective as well."),
("q", "Why do some people ignore recycling rules?"),
("a", "There are usually three reasons. First, inconvenience: if the correct bin is far away, or the categories are confusing, people take the fastest option. Second, distrust: some citizens doubt whether sorted rubbish is actually processed properly, so they feel their effort is meaningless. Third, habit and attention: recycling requires a small pause in a busy routine, and many people simply forget when they’re tired. Criticising them as selfish is too simple. Better systems reduce the gap between good intentions and real behaviour. That means clearer labels, nearer collection points, visible outcomes, and maybe small incentives. When people see that sorting is easy and that it leads to real results, cooperation rises. When recycling feels like unpaid extra labour with no feedback, even responsible people start cutting corners. So ignoring the rules is often a design problem as much as a moral one."),
]))

def render_part(pid, title, note, items, back):
    out = [f'<section class="part" id="{pid}">', f"<h2>{title}</h2>", f'<p class="note">{note}</p>']
    for tid, tag, ttitle, blocks in items:
        out.append(topic(tid, tag, ttitle, blocks, back))
    out.append("</section>")
    return "\n".join(out)

side = """
<aside class="side">
<h3>Part 1</h3>
<a href="#p1-work">Work or study</a>
<a href="#p1-hometown">Hometown</a>
<a href="#p1-home">Home</a>
<a href="#p1-area">Area you live in</a>
<a href="#p1-shoes">Shoes</a>
<a href="#p1-watches">Watches</a>
<a href="#p1-tired">Tiredness</a>
<a href="#p1-social">Social media</a>
<a href="#p1-morning">Morning routines</a>
<a href="#p1-photo">Taking photos</a>
<a href="#p1-rubbish">Rubbish &amp; recycling</a>
<a href="#p1-walk">Walking or driving</a>
<h3>Part 2</h3>
<a href="#p2-met">Person you met once</a>
<a href="#p2-plants">Growing plants</a>
<a href="#p2-plan">Changed plan</a>
<a href="#p2-news">Local news</a>
<a href="#p2-city">City to visit again</a>
<a href="#p2-journey">Memorable journey</a>
<a href="#p2-clothes">Special clothing</a>
<a href="#p2-law">Environment law</a>
<h3>Part 3</h3>
<a href="#p3-people">Meeting people</a>
<a href="#p3-plans">Plans &amp; change</a>
<a href="#p3-cities">Cities &amp; travel</a>
<a href="#p3-env">Environment</a>
</aside>
"""

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>口语练习</title>
{CSS}
</head>
<body>
<header class="top">
<div class="top-inner">
<div class="brand">口语练习<span>Part 1 / 2 / 3 · 点选查看</span></div>
<nav class="tabs">
<a href="#part1">Part 1</a>
<a href="#part2">Part 2</a>
<a href="#part3">Part 3</a>
</nav>
</div>
</header>
<div class="wrap">
{side}
<main class="main">
<section class="hero">
<h1>口语练习答案</h1>
<p>按真实开口时长来写：Part 1 每题约 40 秒；Part 2 约一分半；Part 3 每题约两到三分钟。顶部和左侧超链接点选即可，不用翻页。</p>
</section>
{render_part("part1", "Part 1", "短问答，但仍要直接回答 + 理由/例子，开口约 35–45 秒。", P1, "part1")}
{render_part("part2", "Part 2", "长谈约一分半。覆盖卡片要点，有细节、感受和收尾，不要只列提纲。", P2, "part2")}
{render_part("part3", "Part 3", "讨论题每题约两到三分钟：观点、原因、对比或例子，再收束。", P3, "part3")}
</main>
</div>
</body>
</html>
"""

out = Path(r"F:\雅思2026\口语练习.html")
out.write_text(html, encoding="utf-8")
# sanity: no banned words
text = out.read_text(encoding="utf-8")
assert "雅思" not in text and "IELTS" not in text and "7.5" not in text
# rough length check on a few answers
import re
answers = re.findall(r'<p class="a">(.*?)</p>', text, re.S)
words = [len(a.split()) for a in answers]
print("answers", len(answers), "min", min(words), "max", max(words), "avg", round(sum(words)/len(answers)))
print("part2 sample words", words[36] if len(words)>36 else "n/a")
print("OK", out.stat().st_size)
