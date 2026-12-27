#!/usr/bin/env bash
cd /home/claude/proj52 && python3 mkcap.py >/dev/null && cat cap52.js ep52_base.js ep52_beats.js ep52_ep9.js ep52_extra.js ep52_new.js ep52_comp.js ep52_c41.js ep52_c42.js ep52_c43.js ep52_c44.js ep52_c45.js ep52_c46.js wave52.js ep52_c47.js ep52_c48.js ep52_c49.js ep52_c50.js ep52_c51.js ep52_c52.js ep52_data.js > ep52.js && node --check ep52.js && echo built
