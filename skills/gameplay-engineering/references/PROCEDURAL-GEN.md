# Procedural generation

Contents: Guarantees first · Methods · Validation

## Guarantees first

State the contract before the algorithm: reachable progression, solvability,
resource minimums, difficulty band, seed reproducibility. Generation that
violates guarantees is rejected/repaired by *bounded* retries with the seed
recorded — never ship an unchecked roll.

## Methods (pick by contract, not fashion)

- Noise fields (value/Perlin/Simplex) for terrain/biomes — then gameplay masks.
- Cellular automata / random walks for caves/layouts with connectivity repair.
- WFC (wave function collapse) for tiled constraints — costs/edge cases stated.
- Grammar/template assembly for rooms/quests; loot/economy from weighted
  tables in data (`game-design` owns curves).

## Validation

Headless batch: generate N seeds, assert guarantees (connectivity flood-fill,
required items reachable, par-time band), report failure rate. Wire into the
test gate for shipped generators; seeded runs labelled `seeded-run`.
Version the generator with the save format — old seeds must regenerate
identically or be invalidated explicitly (`save-and-progression`).
