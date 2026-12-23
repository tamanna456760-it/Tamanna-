# Coding Books Knowledge Pack

Status: curated study reference
Languages: English (en), বাংলা (bn)

## Purpose

This pack summarizes stable coding-book topics for retrieval. It is study
material, not a claim that any full book is copied here. Prefer the original
publisher or author source for quotations and verify time-sensitive APIs
against official documentation.

## Programming fundamentals

- Variables, types, expressions, operators, precedence, and control flow.
- Functions, parameters, return values, scope, exceptions, and pure versus
  stateful behavior.
- Modules, packages, imports, namespaces, and dependency management.
- Object-oriented design: classes, objects, encapsulation, composition,
  inheritance, interfaces, and polymorphism.
- Functional concepts: first-class functions, immutability, closures,
  higher-order functions, recursion, and lazy evaluation.
- Writing readable code: descriptive names, small functions, explicit
  boundaries, comments for intent, and tests for behavior.

## Data structures

- Arrays/lists: indexed access, iteration, insertion, deletion, and cost.
- Stacks and queues: LIFO and FIFO behavior and their common use cases.
- Hash tables/maps: key lookup, hashing, collisions, and average complexity.
- Linked lists: node traversal and insertion tradeoffs.
- Trees: binary trees, binary search trees, heaps, tries, balancing, and
  traversal orders.
- Graphs: vertices, edges, directed and undirected graphs, adjacency lists,
  adjacency matrices, breadth-first search, and depth-first search.

## Algorithms

- Search: linear and binary search.
- Sort: selection, insertion, merge, quick, heap, counting, and radix sorts.
- Complexity: time, space, best, average, and worst cases; asymptotic notation.
- Recursion: base case, recursive step, call stack, memoization, and possible
  stack overflow.
- Divide-and-conquer, greedy algorithms, dynamic programming, backtracking,
  and graph shortest-path algorithms.
- Measure and test performance; Big-O analysis does not replace benchmarks.

## Python

Recommended learning sequence:

1. Syntax, data types, strings, collections, comprehensions, and exceptions.
2. Functions, modules, virtual environments, packages, and type hints.
3. Classes, dataclasses, context managers, generators, decorators, and I/O.
4. Unit testing, debugging, profiling, logging, and dependency locking.
5. FastAPI, HTTP APIs, authentication, validation, SQLAlchemy, and async I/O.
6. Packaging, static analysis, security checks, and deployment.

Prefer official Python documentation for language and standard-library facts.

## JavaScript and Node.js

- Understand primitives, objects, scopes, closures, modules, promises, and
  asynchronous control flow.
- Browser JavaScript covers the DOM, events, fetch, Web Storage, and service
  workers.
- Node.js covers modules, streams, filesystem access, processes, HTTP,
  networking, workers, and package management.
- React and frontend frameworks are separate from JavaScript fundamentals:
  learn components, state, props, effects, accessibility, and testing.
- Avoid blocking the event loop and manage promise rejection and cancellation.

## Web and backend engineering

- HTTP methods, status codes, headers, cookies, caching, compression, CORS,
  CSRF, and content negotiation.
- REST resource design, versioning, pagination, idempotency, validation,
  rate limits, and structured errors.
- Databases: schemas, constraints, transactions, indexes, migrations,
  isolation levels, query plans, backups, and least-privilege access.
- Authentication proves identity; authorization decides permitted actions.
- API secrets, session secrets, and database credentials belong in a secret
  store or private environment, never in source or browser JavaScript.
- Add health checks, structured logs, metrics, tracing, and reproducible tests.

## Git and software engineering

- Commits should represent coherent, reviewable changes.
- Branches isolate work; rebase or merge according to team policy.
- Pull requests explain intent, evidence, risk, and test coverage.
- Resolve merge conflicts carefully and rerun tests after resolution.
- Use code review for correctness and security, not as an authority to ignore
  test results or requirements.
- Maintain a changelog and release notes for user-visible behavior changes.

## Testing and debugging

- Unit tests isolate functions and classes.
- Integration tests verify interactions among modules or services.
- Contract tests protect API boundaries.
- End-to-end tests cover important user flows.
- Property-based tests explore edge cases; fuzzing explores malformed input.
- A regression test should fail before the fix and pass after it.
- Debug systematically: reproduce, isolate, inspect evidence, form hypotheses,
  change one factor, and rerun the focused test.

## Security for programmers

- Validate types and bounds at external boundaries.
- Encode output for the receiving context.
- Parameterize database queries and avoid shell construction from user input.
- Apply least privilege to processes, credentials, and network access.
- Review dependencies and lock versions; dependency availability is not proof
  of security.
- Use threat models, static analysis, secret scanning, isolated test runners,
  sandboxing, audit logs, and rollback plans.
- Never execute downloaded code or apply an AI-generated patch blindly.

## Computer science and architecture

- Concurrency: threads, processes, locks, atomic operations, races, deadlocks,
  queues, and backpressure.
- Distributed systems: partial failure, retries, timeouts, idempotency,
  replication, consistency, and observability.
- System design: interfaces, components, data flow, capacity, storage,
  availability, latency, and operational cost.
- Clean architecture separates domain rules from frameworks and infrastructure,
  but avoid abstractions that are not justified by present requirements.

## Coding study plan

1. Learn Python or JavaScript syntax and build a small tested CLI.
2. Study arrays, maps, trees, graphs, sorting, searching, and complexity.
3. Learn Git, HTTP, databases, APIs, authentication, and authorization.
4. Add unit, integration, and end-to-end tests.
5. Build one local backend and one frontend, with documented setup.
6. Review security, performance, accessibility, logs, and deployment boundaries.
7. Repeat with increasingly complex projects and explain each tradeoff.

## Bengali study summary

### বাংলা
কোডিংয়ের ভিত্তি হলো ভাষার syntax, control flow, function, data structure,
algorithm ও testing। Python এবং JavaScript দুটোই শেখার সময় official
documentation, छोटे verified projects এবং focused tests ব্যবহার করতে হবে।
Git দিয়ে পরিবর্তন review ও rollback করা উচিত। Security, authorization,
dependencies এবং external code সব সময় untrusted হিসেবে পরীক্ষা করতে হবে।

## Source and safety rules

- Use official language and framework documentation for current APIs.
- Treat tutorials and community answers as leads, then verify important claims.
- Check source licenses before copying code or redistributing text.
- Distinguish book examples and tutorial code from trusted application rules.
- Do not present a retrieved passage as proof that code or a design is correct.
