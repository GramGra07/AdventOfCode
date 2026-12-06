SHELL := /bin/bash

YEAR ?= 2026
RUN := PYTHONPATH=. /usr/bin/python3

define boiler
	@if test ! -e AoC_$(YEAR)/Day_$1/day$1_1.py; then printf 'import utils\nlines = utils.getDay($1, True, "AoC_$(YEAR)/Day_$1/day$1_1_demo.in").splitlines()\nresult = 0\n\n\nprint(result)\nutils.assertion(result,$1,1,$(YEAR))' > AoC_$(YEAR)/Day_$1/day$1_1.py; fi
	@if test ! -e AoC_$(YEAR)/Day_$1/day$1_2.py; then printf 'import utils\nlines = utils.getDay($1, True, "AoC_$(YEAR)/Day_$1/day$1_2_demo.in").splitlines()\nresult = 0\n\n\nprint(result)\nutils.assertion(result,$1,2,$(YEAR))' > AoC_$(YEAR)/Day_$1/day$1_2.py; fi
endef

.PHONY: files% day% submit submit%

files%:
	@echo "Creating files for day $*..."
	@mkdir -p AoC_$(YEAR)/Day_$*
	$(call boiler,$*)

day%: files%
	@echo "Running code for day $*..."
	@touch AoC_$(YEAR)/Day_$*/day$*_1_demo.in AoC_$(YEAR)/Day_$*/day$*_2_demo.in AoC_$(YEAR)/Day_$*/day$*_1_ans.in AoC_$(YEAR)/Day_$*/day$*_2_ans.in
	@if test -f AoC_$(YEAR)/Day_$*/day$*_1.py; then $(RUN) ./AoC_$(YEAR)/Day_$*/day$*_1.py; fi
	@cat AoC_$(YEAR)/Day_$*/day$*_1_assert.out
	@if test -f AoC_$(YEAR)/Day_$*/day$*_2.py; then $(RUN) ./AoC_$(YEAR)/Day_$*/day$*_2.py; fi
	@cat AoC_$(YEAR)/Day_$*/day$*_2_assert.out

countdown%:
	@$(RUN) -c 'import utils; utils.countdown($*)'
submit:
	$(if $(DAY),,$(error DAY is required))
	$(if $(PART),,$(error PART is required))
	@ruff format AoC_$(YEAR)/Day_$(DAY)/*.py
	$(MAKE) submit$(DAY) PART=$(PART)

submit%: files%
	$(if $(PART),,$(error PART is required))
	@echo "Running part $(PART) for day $*..."
	@answer="$$( $(RUN) ./AoC_$(YEAR)/Day_$*/day$*_$(PART).py | grep -E '^[0-9]+$$' | tail -n 1 )"; \
		if test -z "$$answer"; then echo "No numeric answer produced by AoC_$(YEAR)/Day_$*/day$*_$(PART).py" >&2; exit 1; fi; \
		echo "Submitting $$answer"; \
		PYTHONPATH=. /usr/bin/python3 -c 'import sys; from aoc_lube import submit; submit(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), lambda: int(sys.argv[4]))' "$(YEAR)" "$*" "$(PART)" "$$answer"
