#!/usr/bin/env bash
cd /home/claude/proj53 && python3 mkcap.py >/dev/null && cat cap53.js ep53_base.js ep53_beats.js ep53_ep9.js ep53_extra.js ep53_new.js ep53_comp.js ep53_c41.js ep53_c42.js ep53_c43.js ep53_c44.js ep53_c45.js ep53_c46.js wave53.js ep53_c47.js ep53_c48.js ep53_c49.js ep53_c50.js ep53_c51.js ep53_c52.js ep53_c53.js ep53_data.js > ep53.js && node --check ep53.js && echo built
