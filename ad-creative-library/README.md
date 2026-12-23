# Ad creative library

Reference memory for making brand ad films and reels. Built 23-24 December 2026.

| File | Use it for |
|---|---|
| `instructions.md` | Read first. What the creator asked for, the approval rule, what is still open |
| `playbook.md` | Then this. Idea engines, formats, shots, cuts, sound, colour, templates, checklist |
| `reels-analysis.md` | The 22 reference reels, film by film, with measurements |
| `reels-timelines.md` | The same 22 reels second by second, usable as shot lists |
| `brand-films.md` | 315 recent brand films from the brands' own Instagram pages: opening, timeline, camera, look, text, product, cuts, ending, technique |
| `sound-and-voice.md` | Voice, music, silence, real sounds, loudness, camera and colour: what was measured and the rules for us |
| `brand-films-index.md` | The 315 films sorted by type, length, voice, language, music, sound trick, pace, colour and season |
| `brand-films.jsonl` | Same data for searching (`quality`, `type`, `seasonal`, `voice`, `sound`, `camera_measured`, `colour_measured`). After editing, run `python3 build_films.py` and `python3 build_index.py` |
| `higgsfield.md` | How to make our ads in Higgsfield: models, limits, prices, prompt recipe, voice, music, effects |
| `productions/` | What we made: ideas, jobs, costs, fixes, captions, status |
| `ideas.md` | First idea shortlist, waiting for approval |
| `brands.md` | 360 brands: how each was built, ad style, codes, one campaign, one technique to use |
| `brands.jsonl` | Same data for searching. After editing, run `python3 build_brands.py` |

**Making a new ad:** read the playbook, look up the brand and 3-5 neighbours in `brands.jsonl`, open their films in `brand-films.jsonl` (start with quality 5), pick one idea engine and one template,
then write the one-sentence idea before any script, prompt or shot list.

**How far to trust it**
- Reels: shot timing and sound timing are measured; pictures were read from still frames; audio was measured, not listened to.
- Brand films: one film per brand, the most-liked usable video among the six latest posts Instagram shows without a login. It is not the brand's best or only work.
  Frames were viewed at 1 to 3 per second, so shots under half a second can be missed. Sound was measured, never heard. Measured shot counts can be wrong with
  dissolves and flashes; the `cuts` field says so. First-pass notes on 32 fast films were corrected after a denser second look; four random entries checked again all matched.
- Voice, sound, camera and colour are software measurements, never checked by ear. Speech recognition is good in 118 of the 141 speaking films and weaker elsewhere, above all in Hindi and Tamil.
  Opening words can contain errors, so do not quote them. Sound names are guesses, tempo can be half or double, and about 60% of shot time has no readable camera move.
  Three films have a silent file (La Roche-Posay, Stripe Press, Under Armour) and three no sound file (Axe, Reddit, Rhode).
- No film for 45 brands. Page closed to visitors, not found or not usable: Bottega Veneta, Heineken, Guinness, Corona, Absolut, Johnnie Walker, Aperol, Moët & Chandon,
  Snapchat, Restoration Hardware, Emma Sleep, Grab, Ramp, Rolex, Rolls-Royce. No video in the latest six posts: Dior, Miu Miu, Saint Laurent, Burberry, Fendi, Celine,
  Valentino, Versace, Dolce & Gabbana, Armani, Jacquemus, Brunello Cucinelli, Max Mara, Graff, Hublot, Sabyasachi, Lululemon, Columbia, Birkenstock, Diesel, SKIMS,
  Taco Bell, Chipotle, Dunkin', Bose, Beats, Volvo, Aman, Vinted, Hinge.
- Brands (`brands.md`): the source link supports the campaign line only, often from a search summary. Everything else is general knowledge or editorial reading.
  In a spot check of 32 links, 22 opened and matched the brand; 10 blocked automated access and could not be confirmed.
- Thinnest campaign entries: Costco (no source), Blue Bottle Coffee, Emaar, Aman, Omega, Harrods, Selfridges, Restoration Hardware, Pottery Barn, West Elm,
  KitchenAid, eBay, New Balance, Aritzia, FIFA, Olympics. For these, no ad film or little scene detail was found.
- The reel video files are not stored here. They belong to their owners: reuse techniques, never footage, characters or music.
