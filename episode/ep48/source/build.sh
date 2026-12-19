#!/usr/bin/env bash
cd /home/claude/proj48 && python3 mkcap.py >/dev/null && cat cap48.js ep48_base.js ep48_beats.js ep48_ep9.js ep48_extra.js ep48_new.js ep48_comp.js ep48_c41.js ep48_c42.js ep48_c43.js ep48_c44.js ep48_c45.js ep48_c46.js wave48.js ep48_c47.js ep48_c48.js ep48_data.js > ep48.js && node --check ep48.js && echo built
