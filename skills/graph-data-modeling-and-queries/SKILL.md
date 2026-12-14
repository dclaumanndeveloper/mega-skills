---
name: graph-data-modeling-and-queries
description: "Use when designing graph data models or validating multi-hop queries with cycles, multiple paths, or high-degree nodes. Use ao modelar bancos de grafos ou testar consultas que percorrem relações."
---

# Graph data modeling and queries

## Part 1 — Review and diagnosis

1. Identify questions that require traversing relationships. Compare the cost and clarity of a graph with the current model and record which queries justify the change. Decide whether the graph is authoritative or a derived view. For a derived view, identify sources and maximum acceptable lag.
2. For knowledge graphs, model entities and relationships using a simple, versioned ontology of types, allowed relationships, and synonyms. Record each fact's source and date, resolve duplicate entities, and, when using document retrieval (RAG), retrieve the relevant subgraph and cite fact sources. Map node and edge types, stable identities, properties, direction, and cardinality. Define when parallel edges represent distinct facts and how to handle cycles, missing records, updates, and deletions.
3. Define query contracts covering the starting point, allowed types and directions, maximum depth, and whether results represent unique nodes, paths, or shortest distance. Define tie-breaking, truncation policy, and time and expansion limits. Document authorized nodes, edges, and properties. In read-only mode, deliver the model, proposed queries, and tests.

## Part 2 — Implementation and validation

1. Build a pilot graph with the available engine. Use keys and uniqueness constraints consistent with the chosen identities. Ensure that repeated loads or synchronization preserve distinct legitimate relationships and never duplicate nodes or edges. For derived graphs, verify how updates, deletions, and missing references appear.
2. Start queries from a selective entry point. Limit depth and expansion and apply type, direction, and access filters during traversal. Use visitation rules appropriate to node reachability or path enumeration. For reachability queries, return each destination once even if several valid paths lead to it. Explain result coverage when an operational limit is reached.
3. Compare against a small set of known results. Test a product reachable by two paths from one supplier, a cycle, a disconnected node, and a path just beyond the depth limit. Include a high-degree node and verify that out-of-scope data stays out of results and intermediate paths.
4. Check plans and metrics with representative data, including fan-out, latency, and intermediate rows. Measure the impact of indexes, filters, and limits. Use `entity-resolution-and-record-linkage` for cross-source identities and `database-performance-optimization` for further performance diagnosis.

Deliver the node and edge model, traversal contract, pilot or proposed queries, and functional and performance test results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To recommend products bought by customers who bought the same item, model customers, products, and purchases as nodes and edges. Start from one customer, cap depth at two hops, account for highly connected nodes, and compare results with a known sample and the relational query.
