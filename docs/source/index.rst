LASP Developer Guide
====================

Guidelines for software development at LASP: how we apply common practices in our own work, with links to each
tool's documentation for the rest.

.. grid:: 1 2 2 3
   :gutter: 3

   .. grid-item-card:: Python
      :link: programming_languages/python/index
      :link-type: doc

      Best practices, packaging and distribution, and terminology.

   .. grid-item-card:: Docker
      :link: workflows/docker/index
      :link-type: doc

      From a first container to Compose, multi-stage builds, devcontainers and IDL.

   .. grid-item-card:: Data management
      :link: data_management/index
      :link-type: doc

      FAIR data, metadata, stewardship, DOIs and publishing datasets.

   .. grid-item-card:: Open source
      :link: workflows/open_source/index
      :link-type: doc

      The LASP GitHub organization, pull requests, codes of conduct and citing software.

   .. grid-item-card:: Licensing
      :link: licensing
      :link-type: doc

      Choosing a license for code and data.

   .. grid-item-card:: Generative AI tools
      :link: workflows/generative_ai_tools/index
      :link-type: doc

      Using generative AI tools within LASP and CU guidance.

   .. grid-item-card:: Contribute
      :link: how_to_write_docs
      :link-type: doc

      How to write a page, and how to suggest or fix one.

Purpose
-------

The purpose of this website is to provide a collection of documented guidelines for software development workflows and
processes commonly used within Data Systems in order to assist developers in accomplishing their work. The developer
guide is managed within a version-controlled `GitHub repository <https://github.com/lasp/developer-guide>`_ as to allow
for the collaborative creation and maintenance of the guidelines.

Motivation
----------

The motivation for this effort is two-fold:
 - We are motivated by Goal 3.1 from the 2024-2027 Data Systems Strategic Plan, which states "Create a set of living DS best practices and training
   guides that include standard processes and expectations for common tasks".
 - With the push towards open science and access (see `NASA’s directive SPD-41a <https://science.nasa.gov/researchers/science-information-policy/>`_)
   we hope to also embody this openness in our internal processes.

Historically, such documentation has been spread over multiple pages and spaces within confluence and specific projects.
The developer guide endeavors to bring these resources together in one centralized space, allowing for collaboration
across individuals and teams. We can collectively determine "how we work best" and document such guidelines in a
version-controlled repository with access to the collaborative tools that GitHub provides.

Through this guide, we seek to promote a culture of continuous improvement, where feedback is encouraged, and processes
are regularly reviewed and updated to reflect evolving industry standards and emerging technologies - these are living
documents!

Another goal is to provide an equal footing for all people, regardless of their background and skill levels. Having
accessible, well-documented guidelines available to all people associated with the lab is a way to ensure all employees
(and students), regardless of background, have the same access to information. The lack of diversity within the fields
represented in Data Systems can be accounted for, in part, by how accessible - or not - the fields are. Prohibitive
costs, dearth of mentorship, strict mores and norms (think: expectations when finding an advisor or going to a
conference), and equal access to information all play a part in this overall accessibility. We can start to address
the last item on the list within our own workplace. In building this developer guide, we hope to create a successful
start for those new to the job or learning new skills.

Scope
-----

The developer guide aims to provide guidelines and recommendations, not mandates. It also aims to provide information
in a non-redundant way, and avoid re-writing what may already be well-documented somewhere on the internet. Instead of
describing a topic in detail, the developer guide attempts to answer the question -- *"How do I apply this concept in
the context of my work in Data Systems?"*

.. toctree::
   :hidden:

   how_to_write_docs
   licensing
   programming_languages/index
   data_management/index
   workflows/index
