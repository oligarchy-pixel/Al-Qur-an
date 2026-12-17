#!/usr/bin/env bash
cd /home/claude/proj46 && python3 mkcap.py >/dev/null && cat cap46.js ep46_base.js ep46_beats.js ep46_ep9.js ep46_extra.js ep46_new.js ep46_comp.js ep46_c41.js ep46_c42.js ep46_c43.js ep46_c44.js ep46_c45.js ep46_c46.js ep46_data.js > ep46.js && node --check ep46.js && echo built
