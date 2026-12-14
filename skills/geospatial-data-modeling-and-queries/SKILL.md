---
name: geospatial-data-modeling-and-queries
description: "Use when storing or querying points, polygons, distances, or service areas. Use ao modelar dados geoespaciais ou validar buscas por proximidade e pertencimento a áreas."
---

# Geospatial data modeling and queries

## Part 1 — Review and diagnosis

1. Choose a pilot query. Inventory sources, coordinate reference systems (CRS), axis order, precision, units, and coverage. Confirm the conventions of each format. GeoJSON, for example, uses longitude followed by latitude. Use known landmarks to detect swapped axes even when both coordinates fall within valid ranges.
2. Define the semantics of each operation. For a radius, specify units, precision, and whether to include the boundary. For areas, define behavior for boundaries, holes, and overlaps. Distinguish straight-line and route distances where the product may use both.
3. Assess spatial data types, index availability, and the CRS appropriate to the query's extent. Plan for invalid geometries, an unknown CRS, and coordinates outside coverage. Document access restrictions for sensitive locations. In read-only mode, deliver findings and a test plan.

## Part 2 — Implementation and validation

1. Validate inputs and declare the source CRS only when known. Apply the appropriate coordinate transformation before querying or storing data. Distinguish assigning a CRS identifier from transforming coordinate values. Validate geometry types, ranges, empty geometries, topology, and coverage. Isolate questionable inputs and review the impact of any repair.
2. Use geodesic calculations or a projection suited to the query area and acceptable error margin. Check units and predicates in the engine documentation. In PostGIS, for example, `ST_DWithin` on `geography` uses meters. To include an area boundary, use a suitable coverage predicate such as `ST_Covers` when the rule calls for it.
3. Configure an index that matches the type and queried expression. Check plans at representative volumes and selectivity. Use an index-compatible predicate and verify exact results after approximate filtering. Transform an indexed column in a filter only when its expression has a suitable index.
4. Test known distances, boundary points, points inside holes and outside coverage, reversed axes, an incorrect CRS, and invalid polygons. Include the poles or antimeridian when in scope. Compare results with a reference and measure performance. Use `database-performance-optimization` to analyze plans and `data-quality-validation` to automate recurring checks.

Deliver the schema and coordinate conventions, the pilot or proposed query, boundary rules, and functional and performance results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To find stores within 5 km, store coordinates using a geographic type with a spatial index, confirm GeoJSON longitude-latitude order, compute distance in meters, and test a point on the boundary and a store outside the search area.

See [address-validation-and-geocoding](../address-validation-and-geocoding/SKILL.md).

In a partial installation, apply equivalent checks and record pending items.
