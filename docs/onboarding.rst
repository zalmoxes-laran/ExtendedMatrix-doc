.. _emonboarding:
.. _contributing:

Contributing to Extended Matrix
===============================

Extended Matrix is one formal language, used by many communities. Each records
its own qualities, reads its sources in its own way, and keeps its data in
programs that existed long before it met EM. This page is for whoever wants to
bring something of their own: the data of a program or a database, a list of
terms, a piece of code. It says which road is yours and where it begins. The
rest you can do by yourself, by reading.

You do not need permission to start. What you make works on your own computer
from the first file. Publishing it comes later, with a pull request.

Three roads
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 36 30

   * - You bring
     - What you make
     - Where
   * - **Data** from a program, a database, a spreadsheet, XML records
     - a *package* with the mapping of your fields onto EM
     - `em-profiles <https://github.com/ExtendedMatrix/em-profiles>`__
   * - **Vocabularies**: lists of controlled terms
     - a *module*, with labels, definitions and sources
     - `vocabularies <https://github.com/ExtendedMatrix/vocabularies>`__
   * - **Code or interface**: a command, a reader, a panel, a link with another
       program
     - a *plugin*
     - `em-extensions <https://github.com/ExtendedMatrix/em-extensions>`__

Many contributions use two of them. pyArchInit has its mappings in the first
repository and its lists of terms in the second. If you hesitate between data and
code, begin with data.

.. _contributing-data:

1 · You bring data
------------------

Someone keeps an excavation in a database and wants it in EM without typing it
again. What is needed is a **mapping**: a file that says, for each field, where it
arrives in the graph, or why it stays in the database. It is written in a text
editor or at EMStudio's mapping desk, with your own table beside it, and it
requires no programming. It does require knowing what each field means to the
people who fill it in.

**Start here:** `The data provider's guide
<https://github.com/ExtendedMatrix/em-profiles/blob/main/docs/data-provider.md>`__
(in Italian: `La guida di chi porta i dati
<https://github.com/ExtendedMatrix/em-profiles/blob/main/docs/data-provider.it.md>`__).
It goes from an empty folder to an installed package, and works through the first
two providers:

- **pyArchInit**: the tables of a QGIS plugin, into the graph and back. See also
  :doc:`cookbook/pyarchinit_integration`.
- **STARC** (The Cyprus Institute): the XML records of an icon, with its
  examinations and restorations, read onto the classes of CIDOC CRM.

The package can also carry what your community records in its own way: properties
with their terms, kinds of extractor (:doc:`extractor_nodes`) and of document
(:doc:`source_node`), a recording sheet, colour schemes, labels in your languages.
The specification is `EM Profiles, SPEC.md
<https://github.com/ExtendedMatrix/em-profiles/blob/main/SPEC.md>`__; the EMStudio
manual has a tutorial, `Extending EMStudio
<https://docs.extendedmatrix.org/projects/emstudio-doc/en/1.6/extending/index.html>`__.

.. _contributing-vocabularies:

2 · You bring vocabularies
--------------------------

A vocabulary is a list of terms with their definitions: the consistencies of a
layer, the classes of finds, the kinds of sample. In EM the lists are published in
SKOS, the common format for vocabularies, and each module has an address of its own,
``https://w3id.org/extendedmatrix/vocab/<module>/``.

#. **Look first at what exists.** If the term already lives in the Getty AAT, in
   PeriodO or in a national thesaurus, the module aligns with it instead of
   restating it.
#. **Open an issue** in `vocabularies
   <https://github.com/ExtendedMatrix/vocabularies/issues>`__: what you need to
   record, with an example, and why no existing list covers it.
#. **Send a pull request.** Every term carries a label, a definition in your own
   words and its source. An alignment with another vocabulary stays *proposed*
   until somebody with standing in that vocabulary has checked it.

The rules are in the repository's `CONTRIBUTING
<https://github.com/ExtendedMatrix/vocabularies/blob/main/CONTRIBUTING.md>`__. A
list that only your package uses may travel inside the package.

.. _contributing-code:

3 · You bring code or interface
-------------------------------

A plugin is Python that runs in EMStudio, in Blender or on a StratiGraph node: a
command, a reader for a format nobody reads yet, a check, a panel, a computation. A
**connector** is a plugin that keeps a conversation going between two programs that
are open together, as EMStudio and EM Tools do.

**Start here:** the `CONTRIBUTING of em-extensions
<https://github.com/ExtendedMatrix/em-extensions/blob/main/CONTRIBUTING.md>`__, which
says when a package of data is enough and when code is needed. The tutorial is `A
command in Python
<https://docs.extendedmatrix.org/projects/emstudio-doc/en/1.6/extending/python-command.html>`__
and the reference is the `EMStudio Python API
<https://docs.extendedmatrix.org/projects/emstudio-python-api/en/latest/>`__.

Code asks for trust, data do not. A plugin says what it needs to do on the
computer, and is marked *not verified* until a person has read it.

When the language lacks a word
------------------------------

Sooner or later a field has no place in EM: a quality without a
:doc:`quale <qualia>`, a thing without a class, a node without a glyph. These belong
to the language, and the language is one for everybody. They are declared in
`s3Dgraphy <https://github.com/ExtendedMatrix/s3Dgraphy>`__, not in a package.

Open an `issue there <https://github.com/ExtendedMatrix/s3Dgraphy/issues>`__ with a
definition in one sentence, two or three real values, the class of CIDOC CRM if you
know it, and the reason the existing words do not serve. The editor of the language,
Emanuel Demetrescu, decides. In the meantime the field stays in your database, and
its note in the mapping says what is missing.

.. note::

   Earlier drafts let a community declare **node and edge types of its own**. In EM
   1.6 they are suspended: a type that changes what the core derives is where the
   language would split in two. A need of that kind is a proposal for the language,
   as above.

If you develop a recording program
----------------------------------

Your program can write EM's own file, em.json, and any tool of the ecosystem will
open it. There are two ways to do it well:

* **through s3Dgraphy**, the reference library in Python: install your package, and
  the library reads your tables with your mapping (see the `s3Dgraphy manual
  <https://docs.extendedmatrix.org/projects/s3dgraphy/en/v1.6/>`__);
* **with your own code**, following the `em.json specification
  <https://w3id.org/extendedmatrix/spec/em-json/>`__ and passing its public
  conformance suite.

A file made with a package names it in its header, with the version. A tool that does
not have the package opens the file all the same, and gives it back whole:

.. code-block:: json

   {"header": {
      "format": "em.json",
      "version": "1.1",
      "profiles": [{"iri": "https://w3id.org/extendedmatrix/profile/pyarchinit",
                    "name": "pyarchinit", "prefix": "pyarchinit", "version": "0.2.0"}]
   }}

Photographs, plans and models are not written in the file. They are deposited on a
`StratiGraph node <https://docs.stratigraph-eccch.eu/projects/node/en/latest/>`__,
each with the card of its provenance and its licence, and the graph cites them.

Once the integration works, ask for it to be listed in :doc:`ecosystem`.

How what you bring is versioned
-------------------------------

Three numbers, independent, never mixed:

* **the format**, ``header.version`` of em.json (1.1), changes only with the form of
  the document;
* **the core**, the EM language and its datamodels, changes with the language;
* **each package and each vocabulary** has its own version, and changes when its
  curators change it.

A published version is never used again for something different: every change is a
new version. So a study made today still says, years from now, which mapping and
which terms it was made with.

This manual, and questions
--------------------------

A page that is wrong or unclear is a contribution too: this manual lives in
`ExtendedMatrix-doc <https://github.com/zalmoxes-laran/ExtendedMatrix-doc>`__, and its
README says how to change it. For questions there is the `Telegram group
<https://t.me/UserGroupEM>`__.
