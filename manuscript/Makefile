# Builds through makedoc 2 (https://github.com/BWBrook/makedoc), pinned by the tag in MAKEDOC; uvx
# fetches and caches it. Change the pin only in this line. Run from the repository root as
# `make -C manuscript [target]`.
MAKEDOC := uvx --from git+https://github.com/BWBrook/makedoc@v2.0.1 makedoc
PROFILES := main supplement brief

.PHONY: all check check-render $(PROFILES)

# One makedoc call builds every profile, so all manifests record the same repository state. --strict
# fails on any Pandoc or LaTeX warning. The render check reads the built brief, so it runs afterwards.
all:
	$(MAKEDOC) build --all --strict
	@$(MAKE) --no-print-directory check-render

$(PROFILES):
	$(MAKEDOC) build -p $@ --strict

check:
	python3 ../tools/claims.py check claims.csv text/main.md text/supplement.md text/brief.md text/for-agents.md
	$(MAKEDOC) check --all

check-render:
	python3 ../tools/check_render.py --brief build/brief.pdf
