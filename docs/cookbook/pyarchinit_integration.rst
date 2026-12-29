pyArchInit and Extended Matrix
==============================

`pyArchInit <https://www.pyarchinit.org/>`_ is a QGIS plugin for the management of
archaeological data, widely used in Italy. An excavation recorded there can enter
Extended Matrix with its units, its relations and its finds, be studied and
reconstructed, and go back into the sheets it came from. This page says how, from the
point of view of whoever works on the dig.

.. note::

   This page describes the way that begins with EM 1.6 and the community package
   *pyArchInit* 0.2.0 (29 December 2026). It needs a version of s3Dgraphy later than
   1.6.0.dev251. The pyArchInit plugin asks for a fixed version of s3Dgraphy: until
   that is raised, the plugin itself keeps reading the unit sheets with the older
   mapping. If you work with EM 1.5, read `the page of the 1.5 manual
   <https://docs.extendedmatrix.org/en/1.5/cookbook/pyarchinit_integration.html>`__.

One file between the two
------------------------

What ties pyArchInit to EM is a **mapping**: for every column of a table it says where
it arrives in the graph, or why it stays in the database. The mappings, one for each
table, are in a package of their own, `pyarchinit
<https://github.com/ExtendedMatrix/em-profiles/tree/main/profiles/pyarchinit>`__. The
description of each field is by Enzo Cocca, who develops pyArchInit.

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - In pyArchInit
     - In Extended Matrix
   * - the SU sheet (``us_table``)
     - a stratigraphic unit, with its properties, its relations, its places and epochs
   * - periods and phases
     - epochs
   * - structures
     - functional units, which gather the stratigraphic units
   * - finds, samples, bags
     - special finds, samples, bags of finds, each tied to its unit
   * - documents
     - documents (:doc:`../source_node`)
   * - site, topographic units
     - the place of the site, topographic units
   * - staff, attendance, equipment, expenses
     - the people, activities, things and expenses of the study, with the classes of
       CIDOC CRM

Pottery, stone elements, fauna, burials and individuals are drafts, still to be
decided: no tool offers them for import. Of the staff only the names enter the graph;
tax codes, bank details, pay and sickness stay in the database.

From the database to the graph
------------------------------

#. **Install the package.** In EMStudio, ``Settings… ▸ Extensions``, from the official
   repository or from its archive with **Install from disk…**. For a script:

   .. code-block:: sh

      python -m s3dgraphy.extensions install pyarchinit-0.2.0.zip

#. **Import the units.** ``File ▸ Import ▸ Table with a mapping…``, then choose the
   ``.sqlite`` database. EMStudio proposes the mapping, says how many columns it covers,
   and asks for the short code of the site. A database with several sites becomes one
   graph for each. The steps are in the EMStudio manual, `Read a table through a mapping
   <https://docs.extendedmatrix.org/projects/emstudio-doc/en/1.6/how-to/bring-in/read-a-table-through-a-mapping.html>`__.
#. **Import the other tables into the same graph**, after the units, so that every find
   and every sample meets its layer. When the unit is not there, the import counts the
   case and says it: it does not invent one.
#. **Read the warnings.** They speak of the data: a word where a code was expected, a
   period that no table declares.

pyArchInit can also write the em.json of a site by itself, for EMStudio to open, and
bring the site with its images into a room of a `StratiGraph node
<https://docs.stratigraph-eccch.eu/projects/node/en/latest/>`__, where the team works on
it together. No live connector is needed between the two programs: the file, or the
room, is the meeting place.

And back
--------

The way back reads the same mapping, reversing each rule. Three things follow, and they
are what makes it safe to try:

- a column the mapping does not name is never touched;
- a graph nobody has changed writes nothing in the database;
- when a value has changed, only its cell is written.

On pyArchInit's sample database, the unit sheets and the thirteen other tables,
imported and sent back unchanged, leave every cell as it was. Work on a copy of the
database all the same, the first time.

Some data have no place in the graph and therefore do not return from it: they never left
the database. The date in words (``datazione``) is one of these, because pyArchInit writes
it again from the period and the phase.

Photographs and plans
---------------------

The graph cites the images, it does not contain them. The files are deposited on a node,
each with its author, its date and its licence. In pyArchInit's sample database these
three are empty: when they are, whoever deposits must state them. How to group the files,
and how to tie them to a layer or a find, is in `the data provider's guide, §9
<https://github.com/ExtendedMatrix/em-profiles/blob/main/docs/data-provider.md#9-photographs-plans-and-other-files>`__.

When the mapping is wrong
-------------------------

You know the dig, and a field arrives in the wrong place, or does not arrive. Correct it:
the mapping is a file, and changing it does not need a programmer. `The data provider's
guide <https://github.com/ExtendedMatrix/em-profiles/blob/main/docs/data-provider.md>`__
(`in Italian
<https://github.com/ExtendedMatrix/em-profiles/blob/main/docs/data-provider.it.md>`__) uses
this very sheet as its example, column by column.

When to use it
--------------

- You already record with pyArchInit, and want to reason on the stratigraphy and the
  reconstruction with EM without typing the data again.
- You want to study or publish an excavation recorded some time ago.
- You work with a team in which some use pyArchInit and others EMStudio or Blender.

Neither system replaces the other. pyArchInit remains the place of the recording on the
dig, EM the place where the interpretation is built and its reasons are kept.

See also
--------

- :doc:`../onboarding`, if you want to bring the data of another program.
- :doc:`../ecosystem`, the tools that use s3Dgraphy, with their maintainers and licences.
- `pyarchinit.org <https://www.pyarchinit.org/>`__, the `API documentation
  <https://pyarchinit-api.readthedocs.io/>`__ and the `source repository
  <https://github.com/pyarchinit/pyarchinit>`__ of pyArchInit.
