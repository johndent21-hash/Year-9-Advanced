# Numbat Maths: Year 9 Advanced layer and tooling

Build and verification scripts for the Year 9 Advanced course in Numbat Maths (NCM 9 Advanced, Chapters 1–13).
The 3 MB artifact HTML is not stored here; read the live artifact and work from that copy.

## Layout

- `src/runtime.js`: module-scope runtime (course switch, typed surds, structured proofs, task-setting groups, printed proofs).
- `src/adv/*.js`: the `nbY9Adv(T)` layer: helpers, one file per chapter, the review topic and assembly.
- `src/style.css`, `src/style_v5.css`: styles added to both artifacts (v5 also gets the sidebar block).
- `tools/build.py`: applies the scripted find/replace patches (each find string must occur exactly once) to the
  unwrapped originals in `orig/` and writes `build/main.html`, `build/v5.html` and wrapped test copies.
- `tools/verify_all.sh`: dumps 300 questions per skill and level, then recomputes answers in sympy (`tools/verify.py`,
  `tools/verify_ops/chNN.py`) and checks the marker, multiple choice, rounding, clean output, steps and variety.
- `tools/regress.js`: runs every Year 7–9 skill and level and every topic test; compares topic lists with the original.
- `tools/shots_all.js` + `tools/contact.py`: screenshots at desktop, 360 px, iPhone 13 and Galaxy S9+.
- `tools/dump_adv_map.js`, `tools/sample_prompts.js`, `tools/nesa_map.py`: the NESA dot-point coverage table.
- `NOTES.md`: working notes, decisions and progress log. Read it first.

## Workflow

1. Read both artifacts with the Artifact tool, strip the service skeleton, save as `orig/main.html` and `orig/v5.html`
   (unwrapped main starts `<title>Numbat Maths 1–9</title>`; unwrapped v5 starts `<style id="numbat-v5">`).
2. `python3 tools/build.py`
3. `tools/verify_all.sh 300` (must report zero mismatches, marker fails, MC issues, rounding, clean and steps-end),
   then `node tools/regress.js build/test_main.html verify/p6_orig.json 40`.
4. Screenshots: `node tools/shots_all.js build/test_main.html shots/main` and the same for v5; look at every sheet.
5. Republish `build/main.html` and `build/v5.html` to the same URLs without a `capabilities` parameter.
