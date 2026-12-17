#!/usr/bin/env bash
cd /home/claude/proj44 && python3 mkcap.py >/dev/null && cat cap44.js ep44_base.js ep44_beats.js ep44_ep9.js ep44_extra.js ep44_new.js ep44_comp.js ep44_c41.js ep44_c42.js ep44_c43.js ep44_c44.js ep44_data.js > ep44.js && node --check ep44.js && echo built
