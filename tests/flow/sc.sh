F=$(realpath $1)
cd /home/claude/oy327; rm -rf /tmp/ud; mkdir -p /tmp/ud
SDL_AUDIODRIVER=dummy timeout ${2:-400} build-game/game/openyamm --user-data /tmp/ud --headless-run-scenario $F --scenario-no-color > /tmp/sc.log 2>&1; echo exit $?; grep -nE "FAIL|refused|Scenario|PLAY|rror" /tmp/sc.log | cut -c1-300 | tail -40
