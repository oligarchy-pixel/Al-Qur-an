#!/usr/bin/env bash
cd /home/claude/proj51 && python3 mkcap.py >/dev/null && cat cap51.js ep51_base.js ep51_beats.js ep51_ep9.js ep51_extra.js ep51_new.js ep51_comp.js ep51_c41.js ep51_c42.js ep51_c43.js ep51_c44.js ep51_c45.js ep51_c46.js wave51.js ep51_c47.js ep51_c48.js ep51_c49.js ep51_c50.js ep51_c51.js ep51_data.js > ep51.js && node --check ep51.js && echo built
