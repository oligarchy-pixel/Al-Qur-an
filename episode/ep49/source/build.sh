#!/usr/bin/env bash
cd /home/claude/proj49 && python3 mkcap.py >/dev/null && cat cap49.js ep49_base.js ep49_beats.js ep49_ep9.js ep49_extra.js ep49_new.js ep49_comp.js ep49_c41.js ep49_c42.js ep49_c43.js ep49_c44.js ep49_c45.js ep49_c46.js wave49.js ep49_c47.js ep49_c48.js ep49_c49.js ep49_data.js > ep49.js && node --check ep49.js && echo built
