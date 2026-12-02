# doc-builder architecture
## Codemap
- `new_doc.py` (`newdoc`): interactive Typst template generator → `docs/docs/<folder>/main.typ`
- `fill_slides.py`: fill a presentation's slides from a notes file with a local LLM (LM Studio)
- `finish_doc.py` (`finishdoc`): final check + PDF build
- Tests: `test_new_doc.py` (compile every preset/theme), `test_fill_slides.py`; samples in `samples/`
