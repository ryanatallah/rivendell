# AI-Native Residential Design System

## Project Overview

We are building an AI-assisted residential architecture workflow that allows rapid experimentation with home designs, visualization of concepts, and eventual handoff to a licensed architect for production drawings and construction documents.

This is not intended to replace an architect. The goal is to create a sufficiently detailed and structured design system that an architect can efficiently transform into build-ready plans.

The system should be:

- Mac-native or Mac-friendly
- AI-first
- Controllable via Claude Code
- Open and portable
- Future-proof
- Capable of producing architect-consumable outputs
- Capable of generating many design alternatives quickly

The user is an experienced software engineer and startup founder. The system should prioritize structured data, automation, version control, reproducibility, and extensibility over GUI-centric workflows.

---

# Core Philosophy

Treat a house like software.

Instead of:

    Human manually edits drawings

We want:

    Design Intent
        ↓
    Structured Specification
        ↓
    Generated Building Model
        ↓
    Visualizations
        ↓
    Human Review
        ↓
    Iteration

The canonical source of truth should be structured data, not a proprietary GUI model.

The building should be represented as a semantic model that AI can reason about.

---

# Key Concepts

## BIM

BIM (Building Information Modeling) is not simply geometry.

A BIM model contains:

- Rooms
- Walls
- Doors
- Windows
- Floors
- Roofs
- Materials
- Relationships
- Dimensions
- Metadata

Example:

A wall is not merely a rectangular prism.

A wall has:

- Type
- Length
- Height
- Thickness
- Material
- Fire rating
- Cost
- Adjacencies

This semantic structure is critical for AI manipulation.

---

## IFC

IFC (Industry Foundation Classes) is the preferred canonical building model format.

Think:

    PDF : Documents
    PNG : Images
    IFC : Buildings

IFC is:

- Open
- Vendor-neutral
- Widely supported
- Structured
- Machine-readable
- Suitable for AI manipulation

The system should treat IFC as the primary interchange format.

All generated building models should ultimately be representable as IFC.

---

# Design Goals

The system should support:

## Concept Generation

Generate multiple house concepts from requirements.

Examples:

- Courtyard house
- U-shaped house
- Modern pavilion house
- Hillside house
- Indoor/outdoor California house
- Compound-style layout

---

## Constraint Satisfaction

Examples:

- Maximum square footage
- Site setbacks
- Privacy requirements
- Solar orientation
- View preservation
- Room adjacencies
- Accessibility constraints

The system should be able to reason about constraints and propose tradeoffs.

---

## Rapid Iteration

Examples:

"Make the primary suite larger."

"Move the office closer to the entry."

"Create a version with a central courtyard."

"Reduce hallway square footage."

"Improve indoor-outdoor flow."

Claude should modify structured specifications and regenerate outputs.

---

# Desired Workflow

## Step 1

Define requirements in structured text.

Example:

```yaml
site:
  lot_size_sqft: 12000

constraints:
  max_sqft: 5000

rooms:
  kitchen:
    area: 250

  office:
    area: 180

  primary_suite:
    area: 550
```

---

## Step 2

Generate one or more building models.

Examples:

- Variant A
- Variant B
- Variant C

Each variant should have:

- IFC model
- Floor plans
- Area schedules
- Renderings
- Design rationale

---

## Step 3

Review visually.

Generate:

- Floor plans
- Axonometric views
- Perspective views
- Walkthroughs
- Sun studies

---

## Step 4

Revise.

Changes should be made to specifications rather than manually editing geometry whenever practical.

---

## Step 5

Export.

Architect handoff package should include:

- IFC
- PDFs
- Room schedules
- Site assumptions
- Design intent
- Renderings

---

# Technical Architecture

## Canonical Data Layer

Structured files stored in Git.

Example:

```text
house-project/

  site.yaml

  program.yaml

  constraints.yaml

  materials.yaml

  design-intent.md

  variants/
```

---

## Model Generation Layer

Primary target:

IFC

Potential technologies:

- IfcOpenShell
- Python
- IFC generation libraries

Claude should be capable of generating and modifying IFC programmatically.

---

## Visualization Layer

Primary candidates:

- Blender
- Bonsai BIM
- GLB export

Capabilities:

- Renderings
- Cameras
- Walkthroughs
- Section views

---

## Manual Editing Layer

Potential tools:

### SketchUp Pro

Advantages:

- Fast
- Mac-native
- Familiar
- IFC support

### Snaptrude

Advantages:

- AI-oriented
- BIM-oriented
- Rapid concept generation

These tools are secondary.

The canonical source of truth should remain structured specifications and IFC.

---

# Claude Responsibilities

Claude should function as:

## Design Assistant

Suggest:

- Layouts
- Tradeoffs
- Optimizations
- Adjacencies
- Architectural concepts

---

## Building Compiler

Transform:

Requirements

into

IFC models

and supporting artifacts.

---

## Design Reviewer

Evaluate:

- Flow
- Efficiency
- Natural light
- Privacy
- Sight lines
- Circulation
- Program balance

---

## Variant Generator

Produce alternative solutions.

Examples:

- Optimize for views
- Optimize for entertaining
- Optimize for privacy
- Optimize for future family growth
- Optimize for resale value

---

# Outputs

Every design iteration should be capable of producing:

## Structured Outputs

- IFC
- JSON
- YAML
- CSV schedules

---

## Human Outputs

- PDFs
- Floor plans
- Elevations
- Sections
- Design rationale

---

## Visualization Outputs

- PNG renders
- Walkthrough videos
- GLB models

---

# Initial Deliverables

Claude should begin by creating:

1. Repository structure
2. Data schemas
3. Program specification format
4. Site specification format
5. Constraint specification format
6. Variant generation architecture
7. IFC generation pipeline
8. Blender/Bonsai integration plan
9. Architect handoff format
10. Example house project

The first milestone is generating a simple but valid house model from structured specifications and exporting it as IFC.

After that, focus on rapid iteration, visualization, and variant generation.

---

# Long-Term Vision

The ultimate goal is an AI-native residential design platform where:

- Requirements are expressed in structured language
- Claude generates design alternatives
- Building models are represented in IFC
- Visualizations are generated automatically
- Design decisions are tracked in Git
- Architects receive rich handoff packages
- The user can explore hundreds of concepts before selecting a final direction

The system should treat houses the way software engineers treat code:

- Versioned
- Structured
- Reviewable
- Diffable
- Testable
- Generatable
- Portable