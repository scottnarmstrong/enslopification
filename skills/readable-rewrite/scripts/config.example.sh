# Example configuration for run_writer.sh (the shape of campaign C's configuration).
# DATA, PROJ and REFS are your own directories: large working copies under DATA, the rulebook and briefs under PROJ.
WORK=$DATA/rewrite/rollout
OLD=$DATA/rewrite/orig            # main tex, macros, bib, sections/ of the old paper
FINAL=($DATA/rewrite/pilot/s05/paper/sections/05-construction.tex
       $DATA/rewrite/pilot/s06/paper/sections/06-estimates.tex)
BRIEF=$PROJ/rewrite/BRIEF.md
PARTS=$PROJ/rewrite/rollout      # PART-I.md, PART-II.md, extra/<key>.md
SECTIONS=$PROJ/rewrite/rollout/sections.tsv
MODEL=best-model; EFFORT=xhigh     # the strongest model your agent CLI offers
ADD_DIRS=($DATA/rewrite/orig $DATA/rewrite/pilot $PROJ/rewrite $REFS/admired-paper)
BUILD=$PROJ/skills/readable-rewrite/scripts/build.sh
