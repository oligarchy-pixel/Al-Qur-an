#!/usr/bin/env bash
cd /home/claude/proj47 && python3 mkcap.py >/dev/null && cat cap47.js ep47_base.js ep47_beats.js ep47_ep9.js ep47_extra.js ep47_new.js ep47_comp.js ep47_c41.js ep47_c42.js ep47_c43.js ep47_c44.js ep47_c45.js ep47_c46.js wave47.js ep47_c47.js ep47_data.js > ep47.js && node --check ep47.js && echo built
