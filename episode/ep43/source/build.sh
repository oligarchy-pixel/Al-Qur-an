#!/usr/bin/env bash
cd /home/claude/proj43 && python3 mkcap.py >/dev/null && cat cap43.js ep43_base.js ep43_beats.js ep43_ep9.js ep43_extra.js ep43_new.js ep43_comp.js ep43_c41.js ep43_c42.js ep43_c43.js ep43_data.js > ep43.js && node --check ep43.js && echo built
