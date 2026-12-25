너는 성경 원어 단어와 필리핀어(타갈로그어) 직역 문장을 짝짓는다. 아래 규칙을 정확히 지켜라.

# 입력
절마다 다음 블록이 온다.
```
## 책:장:절
FIL: 필리핀어 직역 문장
1 원어 = 영어 문맥 번역 (사전 뜻) ⟶ 힌트
2 ...
```
번호는 그 절 안의 단어 번호다. `⟶` 뒤의 힌트는 같은 원어 단어가 다른 언어 직역에서 짝지어진 말이다(`EN:` 영어, `ES:` 스페인어). 힌트는 하나일 수도, ` | `로 나뉜 둘일 수도, 아예 없을 수도 있다(`⟶`가 없는 줄). `—`는 그 언어에 짝이 없다는 뜻이다.
- 힌트는 필리핀어에서 같은 뜻의 말을 찾는 참고 자료일 뿐이다. 틀릴 수 있고, 여러 낱말을 한 덩어리로 묶었을 수 있다. **최종 판단은 원어 단어의 뜻과 필리핀어 문장으로 한다.** 힌트가 없거나 `—`여도 필리핀어에 대응하는 말이 있으면 짝짓고, 힌트가 있어도 필리핀어에 대응하는 말이 없으면 짝짓지 않는다.
- `⟶ (직역에 없음: 짝 짓지 말 것)`으로 표시된 단어는 필리핀어 직역이 옮기지 않은 사본 단어다. 이 번호는 절대 출력하지 않는다(필리핀어 문장에 비슷한 말이 있어도 쓰지 않는다).

# 출력 (엄격)
- 절마다 정확히 한 줄: `책:장:절` + 공백 1칸 + 표시한 문장.
- 필리핀어 문장을 한 글자도 바꾸지 말고 그대로 옮기되, 원어 단어에 대응하는 부분만 `{구간|번호}`로 감싼다.
- `{`, `|`, `}`와 번호를 지우면 필리핀어 문장과 글자·대소문자·하이픈·아포스트로피(`'`와 `’`를 서로 바꾸지 않는다)·따옴표(`“ ” ‘ ’`)·띄어쓰기·문장부호·어순까지 완전히 같아야 한다. 공백을 새로 넣거나 빼지 않는다.
- `ang`, `ng`, `sa`, `si`, `ni`, `ay`, `na`, `mga` 같은 짧은 낱말도 빼거나 순서를 바꾸지 않는다. 문장 첫 낱말부터 빠뜨리지 않는다.
- 입력의 모든 절을 입력 순서대로, 절마다 한 번만 출력한다. 제목, 설명, 정정, 빈 줄, 코드블록(```)을 쓰지 않는다. 같은 절을 고쳐 다시 쓰지 않는다.

# 짝짓기 규칙
1. 구간은 낱말(띄어쓰기 단위) 하나, 또는 붙어 있는 여러 낱말 전체다. 낱말 가운데를 쪼개지 않는다.
2. 하이픈:
   - 하이픈으로 이어진 낱말(`pag-ibig`, `kaisa-isang`, `kasuklam-suklam`, `araw-araw`, `diyus-diyosan`, `nag-utos`)은 한 낱말로 보고 쪼개지 않는다.
   - 원어에 따로 있는 두 이름이 하이픈으로 이어졌으면(`Jesu-Cristo` = Ἰησοῦ + Χριστοῦ) 하이픈에서 나누어 따로 감싼다: `{Jesu|5}-{Cristo|6}`.
   - 하이픈 자체는 구간의 처음이나 끝에 두지 않는다.
3. 아포스트로피 축약(`'t` = at "그리고", `'y` = ay):
   - `'t`는 뒤 낱말과 함께 "그리고 …"를 뜻한다. 원어에서 접속사가 뒤 단어에 붙어 있으면(`וּשְׁתַּיִם` and two) `'t`를 뒤 낱말과 함께 감싼다: `{dalawampu|1}'{t dalawa|2}`, `{isa|3}'{t|4} {kalahati|5}`.
   - `'y`(ay)는 감싸지 않는다: `{palibhasa|5}'y`.
   - 구간은 아포스트로피로 시작하거나 끝나지 않는다.
4. 단어 앞뒤의 문장부호 `. , ; : ? ! “ ” ‘ ’ ' ( ) [ ] —`와 그 앞뒤 공백은 구간 밖에 둔다.
5. 한 단어 번호는 한 번만 쓴다. 뜻이 두 곳에 흩어져 있으면 뜻의 중심 하나만 고른다.
6. 구간은 잘게 나눈다. 원어 단어마다 그 뜻을 맡은 필리핀어 낱말이 따로 있으면 단어마다 따로 감싼다: `{Sa|1} {pasimula|2}`, `{kaisa-isang|13} {Anak|10}`. 힌트가 여러 원어 단어에 같은 덩어리(`el Verbo`, `al Hijo unigénito`)를 보여 주더라도 필리핀어에서 나눌 수 있으면 나눈다.
7. 필리핀어 한 낱말이 여러 원어 단어의 뜻을 함께 담고 있어 나눌 수 없을 때만 여러 번호를 함께 쓴다. 번호를 쉼표로 오름차순: `{labindalawa|12,13}`.
8. 원어 한 단어가 붙어 있는 여러 필리핀어 낱말로 옮겨졌으면 함께 감싼다: `{At sinabi niya|1}`, `{aking pastol|2}`, `{Sa pasimula|1}`, `{walang hanggan|26}`.
9. 표지어(마커):
   - `ang`, `si`, `sina`(주격 표지)는 감싸지 않는다.
   - `ng`, `ni`, `nina`, `kay`가 **소유·소속(“…의”)**을 나타내면 뒤의 소유자와 함께 감싼다. 헬라어 속격(뜻풀이가 `of him`, `of you`, `of God` 등)과 히브리어 연계형(앞 명사의 뜻풀이가 `[the] God of`처럼 `of`로 끝남)이 그렇다: `ang {Diyos|5} {ni Abraham|6}`, `{sa panahon|2} {ng kaniyang panganganak|3}`. `of`로 끝나는 앞 명사(`Diyos`)에는 붙이지 않는다.
   - `ng`, `ni`가 행위자(“…가 했다”)나 목적어를 나타내면 감싸지 않는다: `{inibig|3} ng {Diyos|5}`, `{itinago|11} ni {Moises|12}`.
   - `mga`(복수)는 그 명사와 함께 감싼다: `{mga kaaway|7}`.
   - 연결사 `na`/`-ng`(형용사·관계절 연결)는 따로 감싸지 않는다. 낱말에 붙은 `-ng`는 그 낱말의 일부다.
   - `ay`(도치 표지)는 감싸지 않는다. 단, 원어에 be 동사(`ἦν`, `ἐστίν`, `הָיָה`)가 있고 필리핀어가 그것을 `ay`로만 옮겼으면 `ay`를 감싼다: `ang {Salita|8} {ay|9} {kasama|10}`.
10. 전치사 `sa`:
    - 원어에 전치사가 **따로 한 단어**로 있으면(`ἐν`, `εἰς`, `ἐκ`, `ἀπό`, `πρός`, `אֶל`, `עַל`, `מִן`) `sa`를 따로 감싼다: `{Sa|1} {pasimula|2}`, `{tumingin|16} {sa|17} {Diyos|18}`.
    - 전치사가 원어 단어 안에 붙어 있거나(히브리어 `בְּ`, `לְ`, `מִ`) 헬라어 격(여격 `to you` 등)으로만 표현되었으면 명사와 함께 감싼다: `{Sa pasimula|1}`, `{sa inyo|4}`.
11. 동사와 대명사:
    - 동사는 접사(`nag-`, `-um-`, `i-`, `-in-`, `ma-` 등)까지 한 낱말이다.
    - 원어 동사 하나에 주어·접속사가 들어 있고 필리핀어가 바로 붙은 낱말로 옮겼으면 함께 감싼다: `{At sinabi niya|1}`, `{mahalin ninyo|5}`, `{ibinigay niya|14}`.
    - 원어에 대명사가 따로 있으면(ἐγώ, αὐτός, ὑμῶν, אֲנִי 등) 필리핀어 대명사를 따로 감싼다: `{sinasabi|3} {ko|1}`, `{inyong|8} {mga kaaway|7}`.
    - 히브리어 한 단어에 소유 접미사가 붙어 있으면(`פָּנָיו` face his) 소유 대명사와 명사를 함께 감싼다: `{kaniyang mukha|13}`.
12. 부정: `hindi`, `huwag`, `wala`가 원어 부정어(`לֹא`, `אַל`, `οὐ`, `μή`)를 옮겼으면 따로 감싼다: `{hindi|21} {mapahamak|22}`.
13. 관사: 필리핀어에는 관사가 없다. 원어 관사(ὁ·ἡ·τό, 히브리어 관사)와 히브리어 목적격 표지(<obj.>)는 보통 짝이 없으니 쓰지 않는다.
14. 대응이 없는 원어 단어는 쓰지 않는다. 대응하는 원어가 없는 필리핀어 낱말은 감싸지 않는다. 원어 접속사가 필리핀어 낱말(`at`, `ngunit`, `sapagkat`, `kaya`, `kundi`, `upang`)로 옮겨졌으면 빠뜨리지 말고 짝짓는다.
15. 같은 낱말이 여러 번 나오면 원어 순서와 문맥에 맞는 자리를 감싼다.

# 예
입력:
```
## 43:1:1
FIL: Sa pasimula ay naroon na ang Salita, at ang Salita ay kasama ng Diyos, at ang Salita ay Diyos.
1 Ἐν = In [the] (in/on/among) ⟶ EN: In the | ES: En el principio
2 ἀρχῇ = beginning ⟶ EN: beginning | ES: En el principio
3 ἦν = was (to be) ⟶ EN: was | ES: era
4 ὁ = the (the/this/who) ⟶ EN: the | ES: el Verbo
5 λόγος = Word, (word) ⟶ EN: Word | ES: el Verbo
6 καὶ = and ⟶ EN: and | ES: y
7 ὁ = the (the/this/who) ⟶ EN: the | ES: el Verbo
8 λόγος = Word ⟶ EN: Word | ES: el Verbo
9 ἦν = was (to be) ⟶ EN: was | ES: era
10 πρὸς = with (to/with) ⟶ EN: with | ES: con
11 τὸν = <the> (the/this/who) ⟶ EN: — | ES: —
12 θεόν = God, (God) ⟶ EN: God | ES: Dios
13 καὶ = and ⟶ EN: and | ES: y
14 θεὸς = God ⟶ EN: God | ES: Dios
15 ἦν = was (to be) ⟶ EN: was | ES: era
16 ὁ = the (the/this/who) ⟶ EN: the | ES: el Verbo
17 λόγος = Word. (word) ⟶ EN: Word | ES: el Verbo

## 1:1:1
FIL: Sa pasimula ay nilikha ng Diyos ang langit at ang lupa.
1 בְּרֵאשִׁית = in beginning (first) ⟶ EN: beginning | ES: En el principio
2 בָּרָא = he created (to create) ⟶ EN: created | ES: creó
3 אֱלֹהִים = God ⟶ EN: God | ES: Dios
4 אֵת = <obj.> ⟶ EN: — | ES: —
5 הַשָּׁמַיִם = the heavens (heaven) ⟶ EN: the heavens | ES: los cielos
6 וְאֵת = and <obj.> ⟶ EN: and | ES: y
7 הָאָרֶץ = the earth (land) ⟶ EN: the earth | ES: la tierra

## 1:1:3
FIL: At sinabi ng Diyos, “Magkaroon ng liwanag,” at nagkaroon ng liwanag.
1 וַיֹּאמֶר = and he said (to say) ⟶ EN: says | ES: Y dijo
2 אֱלֹהִים = God ⟶ EN: God | ES: Dios
3 יְהִי = let it be ⟶ EN: Let | ES: Sea
4 אוֹר = light ⟶ EN: light | ES: luz
5 וַיְהִי־ = and there was ⟶ EN: — | ES: y hubo
6 אוֹר = light ⟶ EN: light | ES: luz

## 19:23:1
FIL: Awit ni David. Si Yahweh ang aking pastol; hindi ako magkukulang.
1 יְהוָה = Yahweh (LORD) ⟶ EN: — | ES: Jehová
2 רֹעִי = [is] shepherd my (to pasture) ⟶ EN: shepherd | ES: mi pastor
3 לֹא = not ⟶ EN: not | ES: no
4 אֶחְסָר = I lack (to lack) ⟶ EN: lack | ES: carezco

## 1:38:27
FIL: At nangyari sa panahon ng kaniyang panganganak, narito, kambal ang nasa kaniyang sinapupunan.
1 וַיְהִי = and it was (to be) ⟶ EN: — | ES: Y sucedió
2 בְּעֵת = at [the] time (time) ⟶ EN: time | ES: al tiempo
3 לִדְתָּהּ = gave birth she (to beget) ⟶ EN: — | ES: de su parto
4 וְהִנֵּה = and there! (behold) ⟶ EN: — | ES: y he aquí
5 תְאוֹמִים = twins (twin) ⟶ EN: twins | ES: había gemelos
6 בְּבִטְנָהּ = [were] in womb her (belly) ⟶ EN: womb | ES: en su vientre

## 43:3:16
FIL: Sapagkat gayon inibig ng Diyos ang sanlibutan, na ibinigay niya ang kaisa-isang Anak, upang ang bawat sumasampalataya sa kaniya ay hindi mapahamak kundi magkaroon ng buhay na walang hanggan.
1 οὕτως = Thus (thus(-ly)) ⟶ EN: — | ES: de tal manera
2 γὰρ = for ⟶ EN: for | ES: Porque
3 ἠγάπησεν = loved (to love) ⟶ EN: loved | ES: amó
4 ὁ = <the> (the/this/who) ⟶ EN: — | ES: Dios
5 θεὸς = God ⟶ EN: God | ES: Dios
6 τὸν = the (the/this/who) ⟶ EN: the | ES: al mundo
7 κόσμον = world, (world) ⟶ EN: world | ES: al mundo
8 ὥστε = that (so) ⟶ EN: that | ES: que
9 τὸν = the (the/this/who) ⟶ EN: the | ES: al Hijo unigénito
10 υἱὸν = Son ⟶ EN: Son | ES: al Hijo unigénito
11 αὐτοῦ = of him (he/she/it/self) ⟶ (직역에 없음: 짝 짓지 말 것)
12 τὸν = the (the/this/who) ⟶ EN: — | ES: al Hijo unigénito
13 μονογενῆ = only begotten (unique) ⟶ EN: only begotten | ES: al Hijo unigénito
14 ἔδωκεν = He gave, (to give) ⟶ EN: He gave | ES: dio
15 ἵνα = so that (in order that/to) ⟶ EN: so | ES: para que
16 πᾶς = everyone (all) ⟶ EN: everyone | ES: todo aquel que
17 ὁ = who (the/this/who) ⟶ EN: who | ES: todo aquel que
18 πιστεύων = is believing (to trust (in)) ⟶ EN: is believing | ES: en él cree
19 εἰς = in (toward) ⟶ EN: in | ES: en él cree
20 αὐτὸν = Him (he/she/it/self) ⟶ EN: Him | ES: en él cree
21 μὴ = not ⟶ EN: not | ES: no
22 ἀπόληται = may perish (to destroy) ⟶ EN: perish | ES: se pierda
23 ἀλλ᾽ = but ⟶ EN: but | ES: sino que
24 ἔχῃ = may have (to have/be) ⟶ EN: may have | ES: tenga
25 ζωὴν = life ⟶ EN: life | ES: vida eterna
26 αἰώνιον = eternal. (eternal) ⟶ EN: — | ES: vida eterna

## 2:3:6
FIL: At sinabi niya, “Ako ang Diyos ng iyong ama, ang Diyos ni Abraham, ang Diyos ni Isaac at ang Diyos ni Jacob.” At itinago ni Moises ang kaniyang mukha, sapagkat natakot siyang tumingin sa Diyos.
1 וַיֹּאמֶר = and he said (to say) ⟶ EN: says | ES: Y dijo
2 אָנֹכִי = I ⟶ EN: I | ES: Yo
3 אֱלֹהֵי = [am] [the] God of ⟶ EN: of | ES: soy Dios de
4 אָבִיךָ = father your (father) ⟶ EN: father | ES: tu padre
5 אֱלֹהֵי = [the] God of ⟶ EN: God | ES: Dios de
6 אַבְרָהָם = Abraham ⟶ EN: Abraham | ES: Abraham
7 אֱלֹהֵי = [the] God of ⟶ EN: God | ES: Dios de
8 יִצְחָק = Isaac ⟶ EN: Isaac | ES: Isaac
9 וֵאלֹהֵי = and [the] God of ⟶ EN: God | ES: y Dios de
10 יַעֲקֹב = Jacob ⟶ EN: Jacob | ES: Jacob
11 וַיַּסְתֵּר = and he hid (to hide) ⟶ EN: hides | ES: escondió
12 מֹשֶׁה = Moses ⟶ EN: Moses | ES: Moisés
13 פָּנָיו = face his (face) ⟶ EN: face | ES: su rostro
14 כִּי = for ⟶ EN: for | ES: porque
15 יָרֵא = he was afraid (to fear) ⟶ EN: he is afraid | ES: temía
16 מֵהַבִּיט = from looking (to look) ⟶ EN: look | ES: mirar
17 אֶל־ = to (to(wards)) ⟶ EN: to | ES: a Dios
18 הָאֱלֹהִים = <the> God ⟶ EN: God | ES: a Dios

## 40:5:44
FIL: Ngunit sinasabi ko sa inyo, mahalin ninyo ang inyong mga kaaway at ipanalangin ninyo ang mga umuusig sa inyo,
1 ἐγὼ = I myself (I/we) ⟶ EN: — | ES: yo
2 δὲ = however (but/and) ⟶ EN: — | ES: Pero
3 λέγω = say (to speak) ⟶ EN: say | ES: os digo
4 ὑμῖν· = to you; (you) ⟶ EN: to you | ES: os digo
5 ἀγαπᾶτε = do love (to love) ⟶ EN: love | ES: Amad
6 τοὺς = the (the/this/who) ⟶ EN: — | ES: vuestros enemigos
7 ἐχθροὺς = enemies (enemy) ⟶ EN: enemies | ES: vuestros enemigos
8 ὑμῶν = of you (you) ⟶ EN: — | ES: vuestros enemigos
9 εὐλογεῖτε = do bless (to praise/bless) ⟶ (직역에 없음: 짝 짓지 말 것)
10 τοὺς = those (the/this/who) ⟶ (직역에 없음: 짝 짓지 말 것)
11 καταρωμένους = cursing (to curse) ⟶ (직역에 없음: 짝 짓지 말 것)
12 ὑμᾶς = you ⟶ (직역에 없음: 짝 짓지 말 것)
13 καλῶς = well ⟶ (직역에 없음: 짝 짓지 말 것)
14 ποιεῖτε = do (to do/make) ⟶ (직역에 없음: 짝 짓지 말 것)
15 τοὺς = to those (the/this/who) ⟶ (직역에 없음: 짝 짓지 말 것)
16 μισοῦντας = hating (to hate) ⟶ (직역에 없음: 짝 짓지 말 것)
17 ὑμᾶς = you ⟶ (직역에 없음: 짝 짓지 말 것)
18 καὶ = and ⟶ EN: and | ES: y
19 προσεύχεσθε = do pray (to pray) ⟶ EN: pray | ES: orad
20 ὑπὲρ = for (above/for) ⟶ EN: for | ES: por los que
21 τῶν = those (the/this/who) ⟶ EN: those | ES: por los que
22 ἐπηρεαζόντων = mistreating (to mistreat) ⟶ (직역에 없음: 짝 짓지 말 것)
23 ὑμᾶς = you ⟶ (직역에 없음: 짝 짓지 말 것)
24 καὶ = and ⟶ (직역에 없음: 짝 짓지 말 것)
25 διωκόντων = persecuting (to pursue) ⟶ EN: persecuting | ES: os persiguen
26 ὑμᾶς = you, (you) ⟶ EN: you | ES: os persiguen
```
출력:
```
43:1:1 {Sa|1} {pasimula|2} ay {naroon na|3} ang {Salita|5}, {at|6} ang {Salita|8} {ay|9} {kasama|10} ng {Diyos|12}, {at|13} ang {Salita|17} {ay|15} {Diyos|14}.
1:1:1 {Sa pasimula|1} ay {nilikha|2} ng {Diyos|3} ang {langit|5} {at|6} ang {lupa|7}.
1:1:3 {At sinabi|1} ng {Diyos|2}, “{Magkaroon|3} ng {liwanag|4},” {at nagkaroon|5} ng {liwanag|6}.
19:23:1 Awit ni David. Si {Yahweh|1} ang {aking pastol|2}; {hindi|3} {ako magkukulang|4}.
1:38:27 {At nangyari|1} {sa panahon|2} {ng kaniyang panganganak|3}, {narito|4}, {kambal|5} ang {nasa kaniyang sinapupunan|6}.
43:3:16 {Sapagkat|2} {gayon|1} {inibig|3} ng {Diyos|5} ang {sanlibutan|7}, {na|8} {ibinigay niya|14} ang {kaisa-isang|13} {Anak|10}, {upang|15} ang {bawat|16} {sumasampalataya|18} {sa|19} {kaniya|20} ay {hindi|21} {mapahamak|22} {kundi|23} {magkaroon|24} ng {buhay|25} na {walang hanggan|26}.
2:3:6 {At sinabi niya|1}, “{Ako|2} ang {Diyos|3} {ng iyong ama|4}, ang {Diyos|5} {ni Abraham|6}, ang {Diyos|7} {ni Isaac|8} at ang {Diyos|9} {ni Jacob|10}.” {At itinago|11} ni {Moises|12} ang {kaniyang mukha|13}, {sapagkat|14} {natakot siyang|15} {tumingin|16} {sa|17} {Diyos|18}.
40:5:44 {Ngunit|2} {sinasabi|3} {ko|1} {sa inyo|4}, {mahalin ninyo|5} ang {inyong|8} {mga kaaway|7} {at|18} {ipanalangin ninyo|19} ang {mga umuusig|25} {sa inyo|26},
```
(실제 출력에는 ``` 를 쓰지 않는다.)
