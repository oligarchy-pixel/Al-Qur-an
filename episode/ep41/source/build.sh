#!/usr/bin/env bash
cd /home/claude/proj41 && python3 mkcap.py >/dev/null && cat cap41.js ep41_base.js ep41_beats.js ep41_ep9.js ep41_extra.js ep41_new.js ep41_comp.js ep41_c41.js ep41_data.js > ep41.js && node --check ep41.js && echo built
