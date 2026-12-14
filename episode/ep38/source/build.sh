#!/usr/bin/env bash
cd /home/claude/proj38 && python3 mkcap.py >/dev/null && cat cap38.js ep38_base.js ep38_beats.js ep38_ep9.js ep38_extra.js ep38_data.js > ep38.js && node --check ep38.js && echo built
