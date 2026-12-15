#!/usr/bin/env bash
cd /home/claude/proj40 && python3 mkcap.py >/dev/null && cat cap40.js ep40_base.js ep40_beats.js ep40_ep9.js ep40_extra.js ep40_new.js ep40_comp.js ep40_data.js > ep40.js && node --check ep40.js && echo built
