# Sound, voice, camera and colour: what 337 films measured

Covers 315 brand films and our 22 reference reels. **Nothing here was heard by a person or by me.** Voice comes from speech recognition, sound from a sound-event detector and level
measurement, camera and colour from the picture. Per-film values are in `brand-films.jsonl` (`voice`, `sound`, `camera_measured`, `colour_measured`) and `brand-films.md`.
"Best" means the 97 films scored 5 out of 5 by us, not sales or views.

## 1. Voice [measured]

| | All 315 | The 97 best |
|---|---|---|
| Spoken words recognised | 141 | 47 |
| Person speaking on camera | 74 | 17 |
| Scene dialogue | 38 | 19 |
| Voiceover | 29 | 11 |
| No speech recognised | 162 | 48 |
| Song with words / silent or no sound file | 6 / 6 | 1 / 1 |

About half the best films say nothing. None of our 22 reels has recognisable speech. Films with a story use dialogue; creator films talk almost non-stop.

| How it is spoken | Pace while talking (words a minute, middle half) | Voice fills | Words per minute of film | First word at |
|---|---|---|---|---|
| Person on camera | 188 (173-213) | 85% of the film | 157 | 0.1 s; within 1 s in 57 of 74 |
| Scene dialogue | 165 (148-203) | 49% | 68 | 0.4 s |
| Voiceover | 173 (154-197) | 56% | 99 | 0.8 s |
| Voiceover in the best films (11) | 171 (149-184) | 37% | 55 | 0.8 s |

**The finding:** the best voiceovers are not spoken slowly. They are spoken at a normal pace and then stop. About two thirds of the film has no voice.
(Speaking time is measured from the audio itself, because the recognition software stretches a line over the silence after it. Pace on very short or shouted lines is unreliable.)

**Rules for us**
1. Decide first: silent picture idea, voiceover, or a person. Do not add a voice to explain a picture that already works.
2. If someone speaks, the first word lands in the first second.
3. **Word budget for voiceover:** 12-20 words in 15 s, 25-45 in 30 s, spoken at a normal 150-170 a minute. Up to 25 words in 15 s if it must inform.
4. **Word budget for a person on camera:** 40-45 words in 15 s, 80-90 in 30 s.
5. Say a line, then leave a gap long enough for a picture and a sound to land.
6. Subtitles on every spoken film.

**How the good narrations are written**
- **One line per picture.** Ferrero Rocher names one person per shot ("my friends", "my family", "my neighbors") and changes the gift each time.
- **Ask, answer, prove.** BYD: a question about Santa, a flat "No!", then the product as the reason. The product is first named at about 38 of 55 s.
- **Very short lines, long gaps.** Emirates says 52 words in 57 s; one line is a single word. There is no recognised voice from about 18 s to 33 s.
- **A pattern, then a break.** Damac repeats "... matter" three times, then turns to people.
- **The brand line people know, bent.** M&S: "This is not just a cake", then the product.
- **Say the opposite of the picture.** CRED and Dollar Shave Club use a serious announcer voice for something silly.
- **One spoken word is enough.** Laverne has no recognised speech until the brand sign-off at 32 s.

**Openings that pull people in** (from the lines recognised)

| Pattern | Example brand and idea |
|---|---|
| A strange confession | Harry's: money found in an unlikely place |
| A challenge with a number | Tesco: Christmas dinner for eight at about a pound each |
| "What if" | Adidas: what if I cooked in a different way? |
| Start mid-scene | Meta, Mailchimp, Uber: the conversation is already happening |
| A rule list | Perrier: the unspoken rules of a Paris terrace |
| Object first, name later | Microsoft: the device that taught a generation to point and click |
| A warning ignored | Nykaa: do not open until Christmas |

Weakest habit: "Hi, I'm X and today..." It is common in creator films, and it spends the first two seconds on nothing.

**Indian films in the set:** Blinkit (mock interview, straight answers), Zomato (micro-drama, no music), Swiggy (counting noodles), Airtel and Meesho mix Hindi and English in one sentence, with product
words in English. Myntra, Nykaa, boAt, CRED, Tata Motors, PhonePe and Royal Enfield are in English. The comedy films lean on dialogue and quick pauses rather than music.
Hindi recognition is weaker than English: use these for style, never as quotes.

## 2. Music [measured]
- Music runs through most or all of 212 films, part of 38, and little or none of 59. Among the best 97: 73, 15 and 8.
- In spoken films, 73 of 141 keep music under most of the voice; 37 have almost none. Comedy and vox pops often drop it.
- Tempo guesses centre on 117 beats a minute (125 in the best films). These are machine guesses and can be exactly half or double the real tempo.
- Only 14 of 172 fast-cut films clearly cut on sound hits. Choose music for mood first; put **one** key cut on its biggest hit.

## 3. Silence and hits [measured]
- 149 films have at least one sudden loud hit; the first comes at 4.4 s in the middle film.
- 70 films drop to near silence somewhere before the end. The gaps are short, about 0.4 s, and 107 of 163 gaps end in a sudden hit.
- **Use it like this:** cut everything for 0.3-0.5 s, then land the reveal. Teenage Engineering, LG, Blinkit and Mahindra repeat it; Ralph Lauren (our reel) holds back about 4 s, then hits.
- Once or twice in 15 s. More works only when the gap is the joke, as in Dollar Shave Club: silence, launch, thud, three times.

## 4. Real sounds [detected, can be wrong]
- Detected most: jingle bells and small bells (season), water, rain and thunder, trains, engines, percussion, explosions and fireworks. Whooshes were picked out in only 6 of 315 films; quiet ones can hide under music.
- **Let the product make the sound.** Nike's start-light film leads with the car and brings music in at 4.5 s. Red Bull runs 75 s with no recognised music, only rain, thunder and machine. Emirates (our reel) is helicopter and jet.
- PhonePe turns its own payment beep into the subject of the film. A product sound people already know is worth more than a jingle.

## 5. Loudness [measured]
- 287 of 309 films sit between -15 and -13 LUFS; the middle one is -14.1. Instagram files may already be levelled by the platform, so this shows what plays, not what was mixed.
- Middle loudness range is 4.4 LU. Our quiet-to-loud reels go to 11-16 LU.
- **Our target:** -14 LUFS, peaks at or below -1 dB. Effects sit about 20 dB under a voice (see `higgsfield.md`).

## 6. Camera [measured, partly readable]
- About 60% of shot time could not be read safely, usually because the subject was moving. Treat these as leads, and trust the hand-written `camera` notes first.
- Of what could be read: locked is by far the most common (23% of the best films' time, 31% of the rest), then push in (5%, 4%), pans and tilts (6%, 4%) and pull out (3%, 3%).
- So: **a still camera is the default, and one clear move is an event.** Push in for desire, pull out for the reveal, pan to find someone.
- The tool's "handheld" label failed a check against the frame notes and is not used.

## 7. Colour [measured]
- The three largest colours cover about 76% of a typical film, and the first one alone about 32%. Pick three and hold them.
- 171 of 315 films lean warm and 52 cool. December pushes this towards warm.
- The best films are slightly darker (brightness 92 against 101 on a 0-255 scale). 26 of 97 are properly dark; darkness also hides AI joins.
- `colour_measured.palette` gives five hex colours per film, ready to paste into a prompt.

## 8. Turning this into a Higgsfield request
Write five lines before any prompt. Prices and limits are in `higgsfield.md`.
1. **Voice:** none / voiceover / person, the exact words, the word count against the budget above, and the second the first word lands.
2. **Music:** one mood, one instrument, where it starts, where it stops.
3. **Real sounds:** two or three things in the picture that make noise, with the second for each.
4. **The hit:** the second of the reveal, with 0.4 s of silence before it.
5. **Camera and colour:** one move for the whole clip, three hex colours, warm or cool, dark or bright.
A Hinglish voice needs a listening test by the creator before we choose it.

## 9. The 22 reference reels, measured

No recognisable speech in any of them. Sound names are the detector's guesses. Colours are the five main ones with their share.

| # | Film | Music | Real sounds detected | Near silence | Sudden hits | LUFS / range | Main colours |
|---|---|---|---|---|---|---|---|
| 1 | Emirates (13.0 s) | part | Aircraft 9.0 s, Helicopter 2.5 s, Jet engine 11.5 s, Fixed-wing aircraft, airplane 10.5 s | - | - | -14.0 / 4.9 | #CBCDDD 30%, #645755 26%, #A3887B 17%, #2D86EF 15%, #492F2A 13% |
| 2 | TruHauz (Dubai property) (12.0 s) | throughout, about 144 bpm | Harp 4.5 s, Pizzicato 2.0 s | - | - | -14.0 / 7.2 | #0D0C10 47%, #24282D 23%, #4C494B 17%, #8F7970 9%, #D4D5CD 4% |
| 3 | Eurowings (12.8 s) | little or none | none named | - | - | -14.5 / 6.7 | #140F1B 55%, #362627 21%, #6D482A 11%, #EAD180 7%, #B18339 6% |
| 4 | Cartier (cutdown) (5.0 s) | throughout, about 117 bpm | none named | - | - | -14.1 / 1.5 | #181D22 38%, #050608 33%, #2E3234 16%, #484C50 9%, #71706F 5% |
| 5 | FreShine Curtains (25.0 s) | throughout, about 89 bpm | Rain 23.5 s, Jingle bell 16.0 s | - | - | -14.1 / 5.4 | #211715 30%, #4B2E26 28%, #785345 18%, #A3867A 12%, #D6C3B2 11% |
| 6 | Lacoste, episode 3 (20.1 s) | most of it, about 144 bpm | none named | - | - | -14.1 / 6.5 | #31769C 24%, #C5BFC5 24%, #0A4E74 23%, #729DBB 20%, #092C2C 8% |
| 7 | LVMH (44.9 s) | throughout, about 144 bpm | Jingle, tinkle 28.0 s, Jingle bell 9.5 s | - | - | -14.0 / 4.3 | #221814 26%, #633B20 26%, #8F7462 25%, #C8B1A3 12%, #334677 9% |
| 8 | Equidim (Lacoste spec) (15.5 s) | throughout, about 188 bpm | Bass guitar 3.5 s, Plucked string instrument 3.5 s, Guitar 3.5 s | 5.1-5.4 s | 5.4 s, 10.6 s | -14.2 / 2.7 | #191923 32%, #D7B59F 20%, #393138 19%, #555359 18%, #83736C 11% |
| 9 | Redivider for Woolmark (53.3 s) | throughout, about 94 bpm | none named | - | - | -14.1 / 8.6 | #0A1415 36%, #243333 28%, #4A5450 18%, #79837B 11%, #B5BFB0 6% |
| 10 | Cartier (2026 film) (60.0 s) | throughout, about 117 bpm | Orchestra 11.5 s | - | 27.0 s | -14.1 / 6.2 | #17171A 43%, #2E2C2D 33%, #4A4848 15%, #796F65 6%, #B6AA98 3% |
| 11 | Mercedes-Benz USA x Coca-Cola (30.0 s) | throughout, about 125 bpm | Skateboard 6.0 s | 0.0-0.5 s | 1.0 s, 4.8 s | -14.1 / 9.5 | #828282 26%, #191718 25%, #4D5256 22%, #C2B9AE 19%, #681B1B 9% |
| 12 | socl.ae (iPhone spec) (71.8 s) | most of it, about 134 bpm | Explosion 64.5 s, Fireworks 64.5 s | - | 49.4 s, 61.9 s | -14.1 / 11.1 | #0F0D10 37%, #3B2821 20%, #75442E 19%, #A57859 15%, #CAC0AB 10% |
| 13 | Prada Galleria (15.0 s) | throughout, about 82 bpm | none named | - | - | -14.5 / 2.7 | #5E5356 46%, #49393F 21%, #1F1C23 15%, #7C757D 14%, #E3DEE0 4% |
| 14 | Cartier (2025 film) (60.0 s) | throughout, about 170 bpm | Roaring cats (lions, tigers) 44.0 s, Orchestra 31.0 s | 0.0-0.3 s | - | -14.1 / 11.3 | #341D0E 34%, #1B0C07 34%, #4C2F19 19%, #765339 9%, #B19170 4% |
| 15 | Prada, Maya Hawke (15.0 s) | throughout, about 170 bpm | none named | - | - | -14.2 / 7.6 | #BCB1A6 29%, #9B9BA5 28%, #75778D 19%, #BBD1E6 15%, #513E48 9% |
| 16 | Ralph Lauren (24.6 s) | throughout, about 104 bpm | none named | - | 15.3 s | -14.1 / 7.7 | #110201 51%, #431F0B 18%, #7A431A 14%, #B2783D 10%, #E6BA7C 8% |
| 17 | Prada, Kelvin Harrison Jr. (15.0 s) | throughout, about 188 bpm | none named | - | 11.7 s | -14.1 / 7.0 | #8992A1 37%, #A8A9AA 36%, #B9D2EB 13%, #302F34 9%, #59596E 6% |
| 18 | Cartier (teaser) (12.0 s) | throughout, about 117 bpm | none named | - | - | -14.0 / 4.7 | #322D30 30%, #81756D 24%, #020202 17%, #604A3F 15%, #B2A28F 14% |
| 19 | Hublot (teaser) (8.6 s) | most of it, about 134 bpm | none named | - | - | -14.0 / 16.3 | #020305 87%, #2B2C2E 6%, #646A6F 4%, #97A0A8 2%, #E1E4EA 1% |
| 20 | Yousef Farouk for Laverne (15.0 s) | throughout, about 104 bpm | none named | - | - | -14.0 / 16.3 | #DEC6B6 29%, #B7988F 26%, #8D6A64 17%, #26211F 15%, #5A413E 14% |
| 21 | Bleu de Chanel (12.0 s) | throughout, about 208 bpm | Percussion 2.0 s, Drum 2.0 s, Drum kit 2.0 s, Snare drum 2.0 s | - | - | -14.1 / 1.6 | #06090D 48%, #282B31 19%, #8B9496 11%, #D6DEE0 11%, #485560 11% |
| 22 | Chanel N°5 (15.0 s) | throughout, about 125 bpm | New-age music 2.0 s | 0.0-0.4 s | 0.8 s | -14.1 / 5.7 | #D0DAE6 32%, #798CAE 30%, #7E5D2E 17%, #34323A 15%, #CDA33C 7% |
