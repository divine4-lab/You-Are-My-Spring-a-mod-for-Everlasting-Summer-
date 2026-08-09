    # Музыка
define audio.theme = "Spring/music/theme.ogg"
define audio.final = "Spring/music/final.ogg"
define audio.prologue = "Spring/music/prologue.ogg"
define audio.corridor2 = "Spring/music/corridor2.ogg"
define audio.sr = "Spring/music/sr.ogg"
define audio.book = "Spring/music/book.ogg"
define audio.silent = "Spring/music/silent.ogg"
define audio.sm = "Spring/music/sm.ogg"
define audio.m = "Spring/music/m.ogg"

    #Звуки
define audio.phone = "Spring/sounds/phone.ogg"
define audio.rain = "Spring/sounds/rain.ogg"
define audio.doorbell = "Spring/sounds/doorbell.ogg"

init:
    $ mods["main_spring"]=u"Ты – моя весна"
    # Персонажи
    $ rd = Character(u'redkrayt', color="0000FF", what_color="E2C778")
    $ da = Character(u'Девушка', color="FF00FF", what_color="E2C778")
    $ te = Character(u'Учитель', color="ADFF2F", what_color="E2C778")
    $ ha = Character(u'Хайсе', color="FF0000", what_color="E2C778")
    $ na = Character(u'Нагиса', color="FF00FF", what_color="E2C778")
    $ su = Character(u'Судзу', color="00FF00", what_color="E2C778")
    $ md = Character(u'Мидори', color="0000FF", what_color="E2C778")
    
    # Спрайты
    image na normalu = "Spring/sprites/na/na_normalu.png"
    image te normal = "Spring/sprites/te/te_normal.png"
    image md normal = "Spring/sprites/md/md_normal.png"
    image md serious = "Spring/sprites/md/md_serious.png"
    image md smile = "Spring/sprites/md/md_smile.png"
    image md surprise = "Spring/sprites/md/md_surprise.png"
    image md normal close = "Spring/sprites/md/md_normal close.png"
    image md serious close = "Spring/sprites/md/md_serious close.png"
    image md smile close = "Spring/sprites/md/md_smile close.png"
    image md surprise close = "Spring/sprites/md/md_surprise close.png"
    image md normal far = "Spring/sprites/md/md_normal far.png"
    image md serious far = "Spring/sprites/md/md_serious far.png"
    image md smile far = "Spring/sprites/md/md_smile far.png"
    image md surprise far = "Spring/sprites/md/md_surprise far.png"
    image na cry = "Spring/sprites/na/na_cry.png"
    image na normal = "Spring/sprites/na/na_normal.png"
    image na sad = "Spring/sprites/na/na_sad.png"
    image na serious = "Spring/sprites/na/na_serious.png"
    image na smile = "Spring/sprites/na/na_smile.png"
    image na surprise = "Spring/sprites/na/na_surprise.png"
    image na cry close = "Spring/sprites/na/na_cry close.png"
    image na normal close = "Spring/sprites/na/na_normal close.png"
    image na sad close = "Spring/sprites/na/na_sad close.png"
    image na serious close = "Spring/sprites/na/na_serious close.png"
    image na smile close = "Spring/sprites/na/na_smile close.png"
    image na surprise close = "Spring/sprites/na/na_surprise close.png"
    image na cry far = "Spring/sprites/na/na_cry far.png"
    image na normal far = "Spring/sprites/na/na_normal far.png"
    image na sad far = "Spring/sprites/na/na_sad far.png"
    image na serious far = "Spring/sprites/na/na_serious far.png"
    image na smile far = "Spring/sprites/na/na_smile far.png"
    image na surprise far = "Spring/sprites/na/na_surprise far.png"
    image su angry = "Spring/sprites/su/su_angry.png"
    image su cry = "Spring/sprites/su/su_cry.png"
    image su laugh = "Spring/sprites/su/su_laugh.png"
    image su normal = "Spring/sprites/su/su_normal.png"
    image su sad = "Spring/sprites/su/su_sad.png"
    image su surprise = "Spring/sprites/su/su_surprise.png"
    image su angry close = "Spring/sprites/su/su_angry close.png"
    image su cry close = "Spring/sprites/su/su_cry close.png"
    image su laugh close = "Spring/sprites/su/su_laugh close.png"
    image su normal close = "Spring/sprites/su/su_normal close.png"
    image su sad close = "Spring/sprites/su/su_sad close.png"
    image su surprise close = "Spring/sprites/su/su_surprise close.png"
    image su angry far = "Spring/sprites/su/su_angry far.png"
    image su cry far = "Spring/sprites/su/su_cry far.png"
    image su laugh far = "Spring/sprites/su/su_laugh far.png"
    image su normal far = "Spring/sprites/su/su_normal far.png"
    image su sad far = "Spring/sprites/su/su_sad far.png"
    image su surprise far = "Spring/sprites/su/su_surprise far.png"
    
    # БГ
    image rain = Movie(play="Spring/bg/ultrarain.webm")
    image sakura = Movie(play="Spring/bg/s.webm")
    image ki = "Spring/bg/ki.png"
    image chn = "Spring/bg/chn.webp"
    image ch = "Spring/bg/ch.webp"
    image corridor = "Spring/bg/corridor.webp"
    image corridor2 = "Spring/bg/corridor2.png"
    image end = "Spring/bg/end.jpg"
    image k = "Spring/bg/k.jpg"
    image hra = "Spring/bg/hra.jpg"
    image park2 = "Spring/bg/park2.jpg"
    image park = "Spring/bg/park.jpg"
    image sm = "Spring/bg/sm.png"
    image classroom = "Spring/bg/classroom.webp"
    image sr = "Spring/bg/sr.webp"
    image corridor3 = "Spring/bg/corridor3.webp"
    image sd = "Spring/bg/sd.webp"
    image sv = "Spring/bg/sv.webp"
    image doroga = "Spring/bg/doroga.webp"
    image hr = "Spring/bg/hr.webp"
    image book = "Spring/bg/book.png"
    image dvor = "Spring/bg/dvor.webp"
    image pr = "Spring/bg/pr.webp"
    image hrn = "Spring/bg/hrn.png"
    
screen SpringOfficial:
    add "Spring/bg/theme.jpg"
    on "show" action Play("music", "Spring/music/theme.ogg", loop=True)
    on "hide" action Stop("music", fadeout=1.0)
    imagebutton:
        auto "Spring/image/knopka_%s.png"
        xpos 850
        ypos 450
        action Jump("spring_prologue_1")
    imagebutton:
        auto "Spring/image/exit_%s.png"
        xpos 850
        ypos 550
        action MainMenu()
    
label main_spring:
    call screen SpringOfficial
    
label spring_prologue_1:
    scene sakura at Transform(xysize=(1280, 720)) with dissolve
    play music "Spring/music/prologue.ogg" fadein 2
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}Для многих людей весна – самое лучшее время года.{/font}":
        xalign 0.05 yalign 0.05
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}Они любят её за красоту, за солнце...{/font}":
        xalign 0.05 yalign 0.15
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}И за то, что именно весной люди чаще влюбляются.{/font}":
        xalign 0.05 yalign 0.25
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}Но есть и те, кому всё равно...{/font}":
        xalign 0.05 yalign 0.35
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+8}Таким являюсь я. Аояма Хайсе.{/font}":
        xalign 0.05 yalign 0.45
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}Моя скучная, ничем не примечательная жизнь текла своим чередом...{/font}":
        xalign 0.05 yalign 0.55
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+10}Пока не произошла случайная встреча.{/font}":
        xalign 0.05 yalign 0.70
    pause 4
    hide text
    stop music
label sd1:
    $ persistent.sprite_time = 'day'
    $ day_time()
    scene corridor with dissolve
    "Я шёл по пустому коридору школы и витал в своих мыслях."
    "Вдруг я с кем-то столкнулся." with vpunch
    show unblink
    play sound sfx_fall_wood_floor
    "Кто-то упал."
    scene corridor2 with dissolve
    play music "Spring/music/corridor2.ogg" fadein 2
    "Это была девушка с короткими волосами розового цвета."
    "Длинная чёлка полностью закрывала один глаз, так что был виден только второй – ярко-голубого цвета."
    ha "Извини пожалуйста, я тебя не заметил."
    "Я протянул ей свою руку."
    da "Ничего страшного."
    "Она взяла мою руку и поднялась. Отряхнула юбку и посмотрела на меня."
    scene corridor with dissolve
    show na normal with dissolve
    na "Меня Хаяси Нагиса зовут. А тебя?"
    "Я чуть замялся. Слишком неожиданно."
    ha "Аояма {w}Хайсе."
    na "Приятно познакомиться Аояма."
    na "Аояма, скажи, пожалуйста, как пройти к директору?"
    ha "По лестнице на второй этаж, а потом налево. Самый последний кабинет."
    na "Спасибо. До встречи."
    ha "До встречи."
    hide na with dissolve
    "Я пошёл в класс."
    scene classroom with dissolve
    "Я зашёл в класс и сел за свою парту."
    th "Хмм, сегодня пять уроков. А значит, после можно пообедать и начать читать новую книгу."
    stop music fadeout 2
    show te normal with dissolve
    play ambience ambience_int_cabin_evening
    "В этот момент в класс зашла учительница. Мы поздоровались, и она начала говорить."
    te "Ребята, я поздравляю вас с началом нового учебного года. Надеюсь, вы хорошо провели время на каникулах и надеюсь, что этот последний учебный год вы никогда не забудете."
    te "Но это ещё не всё. В вашем классе пополнение."
    "Учительница сделала паузу и посмотрела на дверь."
    te "Зайди, пожалуйста."
    play sound sfx_alisa_masha_enter
    show na normal far at right with dissolve
    "Дверь открылась, и в класс вошла Хаяси."
    "Она улыбнулась классу, и я почему-то опустил взгляд."
    te "Ребята, это Хаяси Нагиса. Она будет учиться с вами до конца года. Прошу любить и жаловать."
    te "Хаяси, как видишь, свободных мест полно, поэтому выбирай любое."
    na "Спасибо. Тогда я бы хотела сесть рядом с Аоямой."
    "В классе пронесся лёгкий шумок. Кто-то удивлённо переглянулся, кто-то усмехнулся."
    "Учительница чуть приподняла бровь, но улыбнулась."
    te "Значит, дружеский контакт есть. Прекрасно. Садись и начнём урок."
    show na normal with dissolve
    "Хаяси прошла ко мне и села за парту сбоку."
    hide na with dissolve
    "Я почувствовал лёгкий запах цветов – или мне показалось?"
    th "Она что, специально? Или случайно?"
    "Я смотрел прямо перед собой, как будто на доске было написано что-то невероятно важное."
    "Она молчала. Как будто так и надо."
    "Урок начался."
    "А я всё ещё не мог понять – это просто совпадение, или она действительно хотела сесть рядом."
    "..."
    stop ambience
    "Через час прозвенел звонок."
    hide te with dissolve
    "Учительница закрыла журнал и вышла."
    play ambience ambience_medium_crowd_indoors_1
    "Класс зашумел."
    "Я собрался достать книгу, как вдруг услышал голос рядом."
    show na normal with dissolve
    na "У тебя есть ручка? Моя перестала писать."
    "Я поднял голову. Хаяси смотрела на меня и улыбалась."
    ha "Да, конечно, держи."
    na "Спасибо, Аояма а ты обедать будешь?"
    ha "Не люблю есть в шумном помещении."
    na "У меня такая же проблема, разве нету тихого места?"
    ha "Есть."
    na "Ой, правда? Покажи пожалуйста."
    ha "Хорошо, пошли."
    stop ambience
    scene sr with dissolve
    play ambience ambience_day_countryside_ambience
    "Мы вышли на крышу школы."
    show na normal with dissolve
    na "Здесь действительно тихо и красиво."
    ha "Да. Ну, желаю приятного аппетита, я пошёл."
    show na sad with dspr
    na "Подожди."
    "Я обернулся."
    na "Ты можешь пообедать со мной. Я не буду против."
    "Я замялся."
    ha "Я {w}обычно ем один."
    na "Но ведь это не значит, что нельзя попробовать по-другому?"
    ha "Не хочу тебя стеснять."
    show na smile with dspr
    na "Не стесняешь. Садись."
    "Она похлопала по месту рядом с собой."
    "Я постоял пару секунд. Потом вздохнул и сел на другом конце скамейки."
    show na normal with dspr
    na "Так-то лучше."
    "..."
    stop ambience
    play music "Spring/music/sr.ogg" fadein 2
    "Мы обедали в тишине. Но она её не выдержала."
    show na sad with dspr
    na "Аояма, можно спросить?"
    ha "Можно."
    na "Ты всегда такой? Ну… {w}один?"
    "Я не сразу ответил. Думал, сказать что-то общее, чтобы отвязаться. Но она смотрела так, будто правда её не испугает."
    ha "Не знаю. Мне просто легче одному."
    na "А почему?"
    ha "Люди шумят. Или ждут, что ты будешь таким, как они. А я не хочу притворяться."
    na "Но сейчас ты не притворяешься?"
    "Я посмотрел на неё."
    ha "Нет."
    show na smile with dspr
    "Она улыбнулась."
    na "Значит, ты можешь быть собой с теми, кто не давит."
    ha "Наверное."
    show na normal with dspr
    na "Тогда привыкай. Я не собираюсь давить."
    "Я не ответил. Но внутри что-то шевельнулось."
    "Хаяси встала. Я поднял на неё взгляд. Она смотрела сверху вниз и протянула мне руку."
    na "Давай дружить, Аояма."
    "Я смотрел на её ладонь. Потом на неё. Она не убирала руку."
    show na smile with dspr
    na "Я не кусаюсь."
    "Я чуть заметно усмехнулся. И взял её руку."
    ha "Хорошо."
    na "Отлично. А теперь пошли в класс, а то опоздаем."
    hide na with dissolve
    "Я кивнул. Мы спустились с крыши, и я чувствовал, что впервые за долгое время рядом с кем-то мне не хотелось молчать."
    stop music
    play ambience ambience_int_cabin_evening
    scene classroom with dissolve
    "Мы вернулись в класс к началу урока."
    "..."
    "Когда уроки закончились я собрал вещи и вышел из класса, Хаяси ждала у двери."
    stop ambience
    scene corridor3 with dissolve
    show na normal with dissolve
    na "Ты тоже домой?"
    ha "Да."
    scene sd with dissolve
    play ambience ambience_day_countryside_ambience
    "Мы вышли из здания и направились к воротам."
    scene sv with dissolve
    show na smile with dissolve
    "У ворот школы она остановилась."
    na "Ну, до завтра."
    ha "До завтра."
    hide na with dissolve
    "Она улыбнулась и пошла в одну сторону. Я пошёл в другую."
    scene doroga with dissolve
    "Я шёл по пустой дороге домой и думал о Хаяси."
    th "С ней довольно интересно общаться, но всё же что она нашла во мне?"
    stop ambience
    scene hr with dissolve
    "Придя домой, я переоделся и решил почитать."
    show book with dissolve
    play music "Spring/music/book.ogg" fadein 2
    rd "Чтобы закрыть книгу, тапните ещё раз по экрану."
    scene hr with dissolve
    "Я закрыл книгу. В голове всё ещё звучали эти слова."
    th "Приручить… {w}странное слово. Но оно что-то во мне задело."
    stop music
    "Я сел делать уроки. Не сказать, что я лучший ученик в школе, но вхожу в десятку лучших каждый месяц."
    "..."
    "Через часа два с уроками было покончено."
    th "Так как у мамы ночная смена, можно лечь спать попозже."
    "Я хотел сесть за приставку, как вдруг зазвонил телефон."
    $ renpy.vibrate(0.5)
    play sound phone
    "Я поднял трубку."
    ha "Алло."
    "На той стороне раздался знакомый, весёлый голос."
    na "Привет, Аояма. Это Хаяси."
    ha "Привет. Рад тебя слышать, но могу я поинтересоваться, откуда у тебя мой номер?"
    na "А мне учительница выдала список номеров класса, чтобы быстрее влиться в коллектив."
    ha "Ясно. Просто так позвонила или что-то нужно?"
    na "Ну… {w}ты сейчас свободен?"
    ha "Можно сказать, да."
    na "Отлично. Тогда не мог бы ты встретиться со мной? У меня есть к тебе дело."
    ha "Ну ладно. Куда подойти?"
    na "Никуда идти не нужно. Я подойду к твоему дому."
    ha "Хорошо."
    na "Угу."
    "Я положил трубку."
    "Я решил выйти из дома и постоять немного на улице."
    scene dvor with dissolve
    "Было тихо. Вечерний воздух был свежим."
    "Вскоре подошла Хаяси."
    play music "Spring/music/silent.ogg" fadein 2
    show na normalu with dissolve
    na "Привет."
    ha "Привет. Прекрасно выглядишь."
    na "Спасибо."
    "Она чуть смутилась, но быстро взяла себя в руки."
    ha "Так какое дело у тебя было ко мне?"
    na "Ну… {w}в общем, я хотела позвать тебя погулять. Но потом передумала, зная, что ты не любишь находиться в обществе."
    "Она сделала паузу и посмотрела на меня."
    na "И решила прийти к тебе в гости. Пустишь?"
    ha "Хорошо. Пошли."
    "Я открыл дверь и пропустил её вперёд."
    scene pr with dissolve
    show na normalu with dissolve
    "Она вошла, огляделась и улыбнулась."
    na "У тебя уютно."
    ha "Спасибо."
    na "Покажешь мне свою комнату?"
    ha "Конечно."
    "Она встала с дивана."
    na "Тогда веди."
    hide na with dissolve
    "Я поднялся и пошёл к двери в свою комнату. Сердце почему-то стучало быстрее, чем обычно."
    scene hr with dissolve
    "Я открыл дверь и сделал шаг в сторону, пропуская её."
    show na normalu with dissolve
    "Она вошла и остановилась посреди комнаты."
    na "Ого… {w}а тут действительно чисто."
    ha "А ты ожидала, что я живу среди книг и мусора?"
    na "Ну, не знаю… {w}ты просто выглядишь как человек, который может забыть поесть из-за книги."
    "Я усмехнулся."
    ha "Бывает."
    na "У тебя так много книг. Любишь читать?"
    ha "Да."
    na "А что ты ещё любишь делать?"
    ha "Ну… {w}люблю играть в видеоигры."
    na "Ясно. А вот что ты делаешь целыми днями."
    ha "В школу хожу, книги читаю, играю… {w}вроде всё."
    na "Аояма, но на улицу выходить тоже нужно. И почему только я вопросы задаю?"
    ha "Ну… {w}чем ты любишь заниматься?"
    na "У нас с тобой схожие интересы. Я тоже люблю читать и обожаю гулять."
    na "До переезда я часто гуляла со своими подругами на улице. А здесь у меня не было друзей… {w}до сегодняшнего дня, пока не встретила тебя."
    ha "У меня тоже."
    "..."
    stop music fadeout 2
    play ambience ambience_int_cabin_night
    na "Ой, уже поздно."
    "Она взглянула на часы на стене."
    na "Мне пора. Мама будет волноваться."
    ha "Проводить тебя до дома?"
    na "Не надо. Уже темно, я не хочу, чтобы ты возвращался один."
    ha "Но я могу…"
    na "Я дойду сама, Аояма."
    scene pr with dissolve
    "Она улыбнулась и шагнула к двери."
    show na normalu with dissolve
    na "До завтра."
    hide na with dissolve
    "Она прошла несколько шагов, обернулась и помахала рукой."
    "Я поднял руку в ответ."
    play sound sfx_slavya_gets_out
    "Дверь закрылась. Я пошёл в свою комнату и лёг на кровать."
    scene hrn with dissolve
    th "От сегоднешнего дня я многого не ждал, а зря."
    show unblink
    scene black with dissolve
    "Я закрыл глаза и уснул."
    stop ambience
    scene classroom with dissolve
    play ambience ambience_int_cabin_day
    "На следующее утро, зайдя в класс, я увидел, что Хаяси уже была там."
    show na smile with dissolve
    na "Привет. Как дела?"
    ha "Привет. Хорошо, а у тебя?"
    na "Тоже хорошо."
    ha "Рад."
    na "Слушай, Аояма… {w}а ты ведь после школы свободен?"
    ha "Да. Что-то случилось?"
    na "Я бы хотела познакомить тебя с кое-кем. Ты не хотел бы с нами погулять?"
    ha "Ну… {w}если ты так этого хочешь, то хорошо."
    na "Отлично. Тогда обговорим детали после уроков."
    ha "Хорошо."
    hide na with dissolve
    play sound sfx_alisa_masha_enter
    show te normal with dissolve
    "Учитель зашла в класс, и мы начали урок."
    "..."
    hide te with dissolve
    "Уроки пролетели быстрее, чем обычно. Я даже не заметил, как прозвенел последний звонок."
    "Я собрал вещи и вышел из класса."
    stop ambience
    scene corridor3 with dissolve
    show na normal with dissolve
    "Хаяси уже ждала меня у двери."
    na "Ну что, пошли?"
    ha "Куда пойдём?"
    na "Вчера возвращаясь домой я встретила своих давних подруг, они кстати живут рядом с тобой. Я им про тебя немного рассказала, и они захотели познакомиться."
    ha "Хмм... {w}интересно."
    show na smile with dspr
    "Она улыбнулась и пошла вперёд. Я пошёл за ней."
    scene park with dissolve
    "Мы вышли из школы и направились к парку."
    scene sm with dissolve
    play music "Spring/music/sm.ogg" fadein 2
    "Вскоре я увидел двух девушек, сидящих на скамейке."
    "Одна – с короткими, яркими волосами и доброй улыбкой. Вторая – спокойная, с тёмными волосами."
    scene park2 with dissolve
    show na smile with dissolve
    show su normal at right with dissolve
    show md smile at left with dissolve
    na "Аояма, знакомься. Это Судзуки Судзу и Ямада Мидори."
    "Я кивнул."
    ha "Приятно познакомиться."
    su "Ага, так вот ты какой, Аояма. А она о тебе весь вечер рассказывала."
    show na serious with dspr
    na "Судзу!"
    "Я почувствовал, как уши начали гореть."
    md "Не смущайся, она всегда такая. Мы рады познакомиться."
    "Я присел на скамейку рядом с ними."
    show na smile close with dspr
    show su normal close at right with dspr
    show md smile close at left with dspr
    "Солнце светило, ветер был тёплым."
    "Мы сидели на скамейке. Солнце уже клонилось к закату."
    su "Ну и как тебе наша компания, Аояма? Уже жалеешь, что согласился?"
    ha "Нет… {w}не жалею."
    su "Ого! А Нагиса говорила, что ты молчун."
    show na serious close with dspr
    na "Судзу, перестань."
    md "Она просто хочет казаться страшной. На самом деле она добрая."
    show su surprise close at right with dspr
    su "Мидори! Ты всё испортила!"
    "Я усмехнулся."
    "Судзуки заметила это и широко улыбнулась."
    show su laugh close at right with dspr
    su "Он улыбнулся! Нагиса, смотри, он улыбнулся!"
    "Я снова покраснел."
    na "Давайте лучше пойдём погуляем, а то мы так и просидим до темноты."
    "Мы поднялись и пошли в сторону дома."
    scene ch with dissolve
    "Судзуки и Ямада шли впереди, о чём-то шушукаясь. Хаяси шла рядом со мной."
    show na sad with dspr
    na "Ты не злишься?"
    ha "За что?"
    na "Что я тебя вот так… {w}притащила."
    ha "Нет. Я даже рад."
    show na smile with dspr
    "Она посмотрела на меня и улыбнулась."
    scene chn with dissolve
    stop music
    play ambience ambience_day_countryside_ambience
    "Судзу и Мидори ушли первыми. Хаяси и я остались стоять на повороте к моему дому."
    show na smile with dissolve
    na "Ну как тебе мои подруги?"
    ha "Они… {w}хорошие. Судзуки немного шумная, но она весёлая."
    na "Она просто хотела понравиться тебе. Она всегда так делает, когда видит, что мне кто-то важен."
    "Я замолчал."
    na "Извини, если это прозвучало странно."
    ha "Нет, ничего…"
    na "Спасибо, что согласился пойти. Я знаю, что ты не любишь компании."
    ha "С тобой приятно проводить время."
    "Она улыбнулась и посмотрела на меня."
    na "До завтра, Аояма."
    ha "До завтра."
    hide na with dissolve
    "Она повернулась и пошла в другую сторону."
    "Я тоже развернулся и пошёл к дому."
    stop ambience
    scene sakura at Transform(xysize=(1280, 720)) with dissolve
    play music "Spring/music/m.ogg" fadein 2
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}И так проходил каждый день.{/font}":
        xalign 0.05 yalign 0.05
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}Я получше узнал Хаяси, её подруг и очень хорошо с ними подружился.{/font}":
        xalign 0.05 yalign 0.15
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}Я не думал что у меня когда-то появятся друзья, но похоже у судьбы другие планы.{/font}":
        xalign 0.05 yalign 0.25
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}Можно сказать они стали мне как старшие сёстры.{/font}":
        xalign 0.05 yalign 0.35
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+8}Заботятся всё время обо мне, следят чтобы я не сидел много времени дома.{/font}":
        xalign 0.05 yalign 0.45
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}Так прошёл месяц.{/font}":
        xalign 0.05 yalign 0.55
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+10}И дальше моя жизнь кардинально поменялась.{/font}":
        xalign 0.05 yalign 0.70
    pause 4
    hide text
    play sound rain
    scene rain at Transform(xysize=(1280, 720)) with dissolve
    "Я стоял у окна и смотрел на дождь. Вода стекала по стеклу, и мир за ним казался размытым."
    play sound doorbell
    "Вдруг в дверь позвонили."
    "Я не ждал гостей."
    scene hra with dissolve
    show na smile with dissolve
    "Я открыл дверь – и увидел Хаяси."
    "Мокрую, с каплями на ресницах."
    "Она улыбнулась."
    na "Привет. Я проходила мимо и подумала, что тебе, наверное, одиноко."
    ha "Ты специально пошла под дождём?"
    na "Может быть."
    "Я не знал, что сказать, но сделал шаг назад и открыл дверь шире."
    ha "Заходи, простудишься."
    scene ki with dissolve
    "Она вошла, стряхивая воду с волос."
    "Я протянул ей полотенце."
    show na smile with dissolve
    na "Спасибо. Я, наверное, выгляжу ужасно."
    ha "Нет. Ты выглядишь… {w}мило."
    show na surprise with dspr
    "Она замерла."
    "На мгновение в комнате стало тихо."
    na "Можно я посижу у тебя немного?"
    ha "Конечно."
    scene hrn with dissolve
    "Она прошла в комнату и села на кровать, поджав ноги. Я присел рядом."
    show na normal close with dissolve
    "За окном всё так же шёл дождь."
    na "Я почему-то всегда чувствую себя спокойно, когда рядом с тобой."
    ha "Я тоже."
    "Она повернулась ко мне."
    na "Аояма… {w}скажи, что ты чувствуешь ко мне?"
    "Я растерялся."
    "Дождь за окном, казалось, стал тише."
    ha "А почему всегда я отвечаю на вопросы? Вот ты мне ответь что ты ко мне чувствуешь?"
    show na smile close with dspr
    "Она рассмеялась."
    na "Ну.. я бы сказала что..."
    scene k with flash
    "Она резко сократила дистанцию и поцеловала меня в щёку."
    scene hrn with dspr
    show na smile close with dspr
    na "Я бы сказала что люблю тебя."
    "Я был шокирован."
    na "В губы после того как признаешься."
    ha "..."
    na "Ладно я пошла уже поздно, спокойной ночи."
    ha "И тебе {w}спокойной ночи."
    hide na with dissolve
    "Я проводил её до двери и она ушла."
    "Вернувшись я сел на кровать и прикоснулся к щеке."
    ha "Хаяси, это было не честно."
    stop music
    scene hr with flash
    "На следующее утро я проснулся с улыбкой."
    "Я быстро собрался и вышел из дома."
    scene ch with dissolve
    play ambience ambience_day_countryside_ambience
    "Весеннее солнце светило ярко, и воздух был свежим после вчерашнего дождя."
    "Я шёл в школу и чувствовал, как внутри разливается лёгкое тепло."
    play sound sfx_slavya_run
    "Вдруг я услышал как кто-то бежит ко мне."
    su "Аояма! Подожди!"
    show su normal far at right with dissolve
    show md normal far with dissolve
    "Я обернулся. Ко мне бежали Судзуки и Ямада."
    show su normal at right with dspr
    show md normal with dspr
    su "Ух, ты быстрее нас! Совсем забыл, что мы в одной стороне живём?"
    ha "Я просто задумался и не смотрел по сторонам."
    show md smile with dspr
    md "Доброе утро, Аояма. Ты сегодня рано."
    ha "Доброе. Да, просто не спалось."
    "Судзуки хитро прищурилась."
    su "Не спалось? Это из-за того, что вчера была Нагиса?"
    "Я закашлялся."
    ha "Откуда ты знаешь?"
    show su laugh with dspr
    su "Я видела как она уходила вчера от тебя."
    ha "А… {w}понятно."
    md "Ты выглядишь счастливее, чем обычно."
    "Я не нашёлся, что ответить."
    show su normal with dspr
    "Мы пошли дальше втроём."
    "Солнце светило, ветер был тёплым."
    "..."
    ha "Ямада, а что нравится Хаяси?"
    show md normal with dspr
    md "Многое. А тебе зачем?"
    ha "Хочу удивить её."
    show su sad with dspr
    su "А может, лучше признаешься, что ты в неё влюбился?"
    ha "Что? С чего ты взяла?"
    show su normal with dspr
    su "Да по тебе видно. Как ты на неё смотришь, время наедине проводишь… {w}и так далее."
    show md smile with dspr
    md "Всё именно так. Поэтому хватит это скрывать. Давай мы тебе поможем."
    ha "Спасибо. Буду рад, если вы мне поможете."
    su "Да не вопрос."
    scene sv with dissolve
    "Мы подошли к зданию школы и пошли в класс."
    stop ambience
    scene classroom with dissolve
    play ambience ambience_music_club_day
    "Мы зашли в класс. Нагиса уже сидела за партой."
    show na normal at right with dissolve
    "Я сел на своё место. Судзуки и Ямада переглянулись и улыбнулись."
    th "Думаю, они что-то задумали."
    show te normal with dissolve
    "Урок начался. Но я не мог сосредоточиться."
    "Я краем глаза поглядывал на Нагису."
    "Она писала, иногда поднимала голову и смотрела в окно."
    hide te with dissolve
    hide na normal with dissolve
    "В конце урока, когда учитель вышел, Судзуки подошла ко мне."
    show su normal with dissolve
    su "Слушай план. После уроков ты приглашаешь её на крышу. Скажи, что хочешь ей что-то показать."
    ha "И что я ей покажу?"
    su "Покажешь ей… {w}ну, не знаю. Придумай что-нибудь."
    show md normal close at left with dspr
    md "Покажи ей книгу. Или просто скажи правду."
    ha "А если она отвергнет меня?"
    su "Не отвергнет, а если даже отвергнет, то за дело возьмёмся мы."
    "Я не нашёлся, что ответить."
    "Мидори положила руку мне на плечо."
    show md smile close with dspr
    md "Просто будь собой."
    hide su with dissolve
    hide md with dissolve
    "..."
    "После уроков я подошёл к парте Хаяси."
    show na normal with dissolve
    ha "Хаяси, можно тебя на минуту?"
    na "Конечно."
    stop ambience
    scene sr with dissolve
    play ambience ambience_cold_wind_loop
    "Мы поднялись на крышу."
    "Там было пусто. Только ветер и облака."
    "Я повернулся к ней."
    show na normal with dissolve
    ha "Здесь прохладно, вот возьми мой пиджак."
    na "Спасибо.Так зачем ты меня позвал?"
    ha "Я хочу сказать тебе одну вещь…"
    play sound sfx_head_heartbeat
    "Я сделал паузу. Сердце билось быстрее."
    ha "Я не знаю, как это объяснить, но… {w}я хочу быть с тобой {w}не просто друзьями, я {w}люблю тебя и поэтому пожалуйста {w}будь {w}моей {w}девушкой."
    show na surprise close with dspr
    "Она молчала."
    show na smile close with dspr
    "Потом улыбнулась."
    stop ambience
    play music "Spring/music/final.ogg" fadein 2
    na "Аояма {w}это так неожиданно, но тем не менее {w}я согласна!"
    na "И я тоже тебя люблю!"
    scene end with flash
    "Я подошёл к ней и нежно поцеловал в губы."
    "..."
    "..."
    scene sr with dissolve
    show na smile close with dissolve
    "Мы стояли на крыше. Ветер дул в лицо."
    "Она взяла меня за руку."
    na "Пойдём, Хайсе. Нас ждут."
    "Мы спустились вниз."
    scene corridor3 with dissolve
    show na smile close with dissolve
    "Я чувствовал, как её пальцы сжимают мою ладонь."
    "И впервые за долгое время я не хотел, чтобы этот день заканчивался."
    "Но он заканчивался."
    "И это было началом чего-то нового."
    scene sakura at Transform(xysize=(1280, 720)) with dissolve
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+7}Дорогой читатель,{/font}":
        xalign 0.05 yalign 0.10
    pause 3
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}надеюсь, тебе понравилась эта небольшая история о школьной любви с щепоткой романтики.{/font}":
        xalign 0.05 yalign 0.25
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+6}Буду признателен, если вы и дальше будете ждать модификации от меня.{/font}":
        xalign 0.05 yalign 0.45
    pause 4
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+8}Ваш redkrayt{/font}":
        xalign 0.05 yalign 0.65
    pause 4
    hide text
    pause 2
    show text "{font=Spring/fonts/ComingSoonRUS.ttf}{size=+10}Конец.{/font}":
        xalign 0.5 yalign 0.5
    pause 3
    hide text
    stop music fadeout 2