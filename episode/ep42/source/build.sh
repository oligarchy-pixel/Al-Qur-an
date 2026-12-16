#!/usr/bin/env bash
cd /home/claude/proj42 && python3 mkcap.py >/dev/null && cat cap42.js ep42_base.js ep42_beats.js ep42_ep9.js ep42_extra.js ep42_new.js ep42_comp.js ep42_c41.js ep42_c42.js ep42_data.js > ep42.js && node --check ep42.js && echo built
