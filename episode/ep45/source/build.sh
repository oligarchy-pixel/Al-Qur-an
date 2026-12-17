#!/usr/bin/env bash
cd /home/claude/proj45 && python3 mkcap.py >/dev/null && cat cap45.js ep45_base.js ep45_beats.js ep45_ep9.js ep45_extra.js ep45_new.js ep45_comp.js ep45_c41.js ep45_c42.js ep45_c43.js ep45_c44.js ep45_c45.js ep45_data.js > ep45.js && node --check ep45.js && echo built
