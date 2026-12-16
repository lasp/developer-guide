# LASP Developer Guide

How software is built at LASP, for anyone who writes it: flight software, mission operations, web or data systems.
Each page covers how LASP applies a common practice in its own work, and links to the tool's own documentation for the
rest. A team without its own standards can start from these.

```{admonition} New here?
:class: tip

[Start here](about.md) explains what the guide is for, what it covers, and how to use it.
```

## [Writing Code](programming_languages/index.md)

Conventions, packaging and terminology for the languages LASP teams write.

- [Python Best Practices](programming_languages/python/best_practices.md): Style, anti-patterns, testing and exception handling.
- [Packaging and Distribution](programming_languages/python/packaging_and_distribution.md): Building, versioning and publishing a Python package.
- [Java Terminology](programming_languages/java/terminology.md): Java terms as LASP projects use them.

## [Development Workflow](workflows/index.md)

How LASP developers collaborate on code and set up their environments, whatever the language or team.

- [Pull Requests and Review](workflows/open_source/pull_requests.md): The checklist for opening a pull request and what reviewers look for.
- [LASP GitHub Organization](workflows/open_source/lasp_github_org.md): What belongs in the public `lasp` organization.
- [A Beginner's Guide to Docker](workflows/docker/beginner_guide_to_docker.md): What Docker is and how to run containers, then Compose and devcontainers.
- [Generative AI Tools](workflows/generative_ai_tools/index.md): Using generative AI tools at LASP.

## [Working with Data](data_management/index.md)

Planning, describing, storing and preserving data, from telemetry to science products.

- [The FAIR Principles](data_management/fair_principles.md): Findable, accessible, interoperable and reusable data.
- [Managing Data](data_management/data_management.md): Storage, format and access choices.
- [Metadata](data_management/metadata.md): Describing data so people and machines can use it.

## [Publishing and Sharing](publishing/index.md)

Releasing code or data so others can use and cite it.

- [Licensing](licensing.md): Choosing a license for code and data.
- [Citing Software](workflows/open_source/citing_software.md): Archiving a release and making it citable.
- [Digital Object Identifiers](data_management/digital_object_identifiers.md): What a DOI is and how to get one.

---

## [Contributing](contributing.md)

Add what your team does, what it tried and what worked. Use "Edit on GitHub" on any page, or
[suggest a page](https://github.com/lasp/developer-guide/issues/new/choose).

```{toctree}
:hidden:

Start here <about>
Writing Code <programming_languages/index>
Development Workflow <workflows/index>
Working with Data <data_management/index>
Publishing and Sharing <publishing/index>
Contributing <contributing>
```
