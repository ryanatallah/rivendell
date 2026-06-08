# rivendell — house-as-code build loop
# `uv` drives the Python env; targets wrap the `rivendell` CLI.

VARIANT ?= baseline
PROJECT  ?= custom-home

.PHONY: help sync validate plan build ifc glb watch test lint fmt clean

help:            ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

sync:            ## Install/refresh the Python environment (inner loop only)
	uv sync

sync-ifc:        ## Install with the IFC extra (Phase 3+: IfcOpenShell)
	uv sync --extra ifc

validate:        ## Validate a project's program + data against the schema
	uv run rivendell validate $(PROJECT)

schema:          ## Emit JSON Schema for all spec models
	uv run rivendell schema

plan:            ## (Phase 2) Render 2D floor plans + schedule for a variant
	uv run rivendell plan $(PROJECT) $(VARIANT)

build:           ## (Phase 3+) Full build: plans + IFC + GLB for a variant
	uv run rivendell build $(PROJECT) $(VARIANT)

watch:           ## (Phase 2) Hot-reload plans on layout.yaml save
	uv run rivendell watch $(PROJECT) $(VARIANT)

test:            ## Run the test suite
	uv run pytest -q

lint:            ## Lint
	uv run ruff check .

fmt:             ## Auto-format + fix imports
	uv run ruff format . && uv run ruff check --fix .

clean:           ## Remove generated artifacts (out/ dirs)
	find projects -type d -name out -prune -exec rm -rf {} +
