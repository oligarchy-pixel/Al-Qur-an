#!/usr/bin/env bash
cd /home/claude/proj50 && python3 mkcap.py >/dev/null && cat cap50.js ep50_base.js ep50_beats.js ep50_ep9.js ep50_extra.js ep50_new.js ep50_comp.js ep50_c41.js ep50_c42.js ep50_c43.js ep50_c44.js ep50_c45.js ep50_c46.js wave50.js ep50_c47.js ep50_c48.js ep50_c49.js ep50_c50.js ep50_data.js > ep50.js && node --check ep50.js && echo built
