#!/usr/bin/env bash
cd /home/claude/proj39 && python3 mkcap.py >/dev/null && cat cap39.js ep39_base.js ep39_beats.js ep39_ep9.js ep39_extra.js ep39_new.js ep39_data.js > ep39.js && node --check ep39.js && echo built
