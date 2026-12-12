Stratigraphic Nodes
===================

.. _stratigraphicunits:

General background on stratigraphic units (``StratigraphicNode``)
-----------------------------------------------------------------

A stratigraphic unit in some academic scholarships is also known as locus or context. It indicates the result of an action that occurred at a specific moment in time. The result (the construction of a wall, the destruction of a roof, is the silt deposited on top of structures following a flood, the chemical change of surfaces due to a fire) in turn have a life span that ends with the moment it is defunctionalized (destroyed, abandoned, buried). It has a spatio-temporal nature: temporal persistence of a geometry in a given point in space. When the position change, the US will change its nature.

.. tip:: Stratigraphic Units as Storytelling Tools
   
   Think of stratigraphic units as a specialized alphabet for telling the story of a place through time. Just as a writer uses words to craft a narrative, archaeologists and heritage specialists use stratigraphic units to document the biography of a site, piece by piece:

   - Each wall, window, column base, and architectural element is a character in the story
   - Every destruction event (collapse, fire, removal) marks a dramatic turning point
   - Each reconstruction or restoration represents a new chapter
   - Additional elements (lanterns, furniture, decorations) enrich the setting
   - Even historical figures who inhabited the space can be part of the narrative

   Stratigraphic units are remarkably versatile - they can express both tangible and intangible concepts. As you read through the following node types, think of them as letters in your storytelling alphabet. Each node represents a moment in time that created a result, whether physical (like a new wall) or conceptual (like a change in function).

   By combining these "letters" into "words" and "sentences," you can document everything from major architectural transformations to subtle changes in how spaces were used and perceived through time. This makes stratigraphy not just a technical tool, but a powerful narrative device for understanding and communicating the complete life story of a cultural heritage site.

.. note::
  More details about the stratigraphic approach can be found  `here <stratigraphic_approach.html>`_

.. admonition:: SU or US? Call it in your own language
   :class: note

   This manual writes **SU** (Stratigraphic Unit), the international form. In
   Italian, Romanian, French or Spanish the same unit is a **US** (*unità
   stratigrafica*, *unitate stratigrafică*, *unité stratigraphique*, *unidad
   estratigráfica*): use the abbreviation of the language you work in, and the
   glyphs, which read "US", mean the same thing. The virtual units keep their
   name everywhere: **USV**.

Stratigraphic units can be classified into main categories:
-----------------------------------------------------------

1. Physical Stratigraphic Units
-------------------------------

These are tangible units that either still exist or have left clear stratigraphic evidence. They can be directly observed, measured, and analyzed in the field. Physical stratigraphic units include existing walls, floors, deposits, or archaeological remains that have been documented through proper stratigraphic methods.

.. _usnode:

1.1. SU - Stratigraphic Unit (``StratigraphicUnit``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/US.*
  :width: 128px
  :align: left

**An SU is something you can see and touch on site, made by one action: a wall, a floor, a layer of rubble, a pit.**

*Example.* On the Great Temple of Sarmizegetusa, SU001 is the foundation of the
temple's podium: a stone platform you can still walk on.

The SU is the result of the action, found still *in situ* and read with the
methods of stratigraphy. It can be observed, measured and drawn in the field.

SU as Container
^^^^^^^^^^^^^^^

A Stratigraphic Unit can also act as a **container** for Special Finds (SF), Virtual Special Finds (VSF) or Repositioned Special Finds (RSF). This represents the physical containment of elements within a stratigraphic unit -- for example, a reused capital (:ref:`RSF <rsfnode>`) embedded inside a wall (SU).

In the yEd GraphML editor, this is represented by drawing the SU as a **group node** with a dark red background (``#9B3333``) and placing the contained elements inside it. On import, each contained element receives an ``is_part_of`` edge pointing to the SU container. The SU retains all its normal stratigraphic relationships.

.. figure:: img/containment/us_container.png
   :width: 200
   :align: center

   A Stratigraphic Unit (US10101) acting as a container for a Special Find (SF10102). In the GraphML, the SF is nested inside the US group node.

.. seealso::
   :ref:`ispartof` for details on the ``is_part_of`` connector.

How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/US.rst

.. TRY-IN-EMSTUDIO: US

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.


.. _serusnode:

1.2. serSU - Serial Stratigraphic Unit (``SeriesOfStratigraphicUnit``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/serSU.*
  :width: 128px
  :align: left

**A serSU is one unit made of single objects that repeat and do not touch each other: column bases, capitals, beams.**

*Example.* A portico has twenty identical column bases, still in place. Instead
of twenty SU you record one serSU, "column bases of the portico", and the
twenty bases are its physical elements.

Three rules keep the series useful:

* **The objects are the same.** A serSU is for repetition: the same base, the
  same capital, the same tile. If every capital is different — a Romanesque
  church where each one is carved on its own — each capital is an SU.
* **The objects do not touch.** Elements bonded together in one structure are
  one SU, not a series.
* **The series replaces the single units.** Do not create the twenty SU and
  then link them to the serSU: that makes the series useless, and nothing is
  linked to a serSU with ``is_part_of``. If one base turns out to be special
  (a different decoration, a repair), take it out of the series and record it
  as an SU of its own; you can split the series at any time.

A serSU can itself sit inside a container, like any SU.

How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/serSU.rst

.. TRY-IN-EMSTUDIO: serSU

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.


.. _usdnode:

2. USD - Documentary Stratigraphic Units (``DocumentaryStratigraphicUnit``)
---------------------------------------------------------------------------

**A USD is a unit you cannot see on site, or cannot see directly, but that a reliable source shows you: an old photograph, a drawing, an excavation report, a geophysical map.**

*Example.* On the Great Temple, USD001 are drainage channels running north–south
along the natural slope: they are known from the excavation report, not from
what is visible today.

These units are identified through indirect documentation, such as historical records, geophysical surveys, and other analytical techniques. Their existence is substantiated by methods including geophysics, thermography, remote sensing, and by reliable historical sources such as photographs, paintings, artistic representations, written descriptions, maps, plans, and oral histories. Although not physically present, these units can be confidently positioned within the stratigraphic sequence based on documentary evidence. This category also encompasses repositioned elements (anastylosis) when their original placement is verified through historical documentation.

.. image:: img/2D/USD.*
  :width: 128px
  :align: left

It connects to these properties:
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- existence
- geometry
- placement
- material
- color
- etc..

USD as Container
^^^^^^^^^^^^^^^^

Like the SU, a Documentary Stratigraphic Unit can act as a **container** for Special Finds. This represents a documentary context that includes specific elements -- for example, a documentary unit identified from archival sources that is known to have contained a particular artifact.

In yEd, this is represented as a **group node** with an orange background (``#D86400``). On import, contained elements receive ``is_part_of`` edges pointing to the USD container.

.. seealso::
   :ref:`ispartof` for details on the ``is_part_of`` connector.

How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/USD.rst

.. TRY-IN-EMSTUDIO: USD

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.


.. _serusdnode:

2.1. serUSD - Serial Documentary Stratigraphic Unit (``SeriesOfDocumentaryStratigraphicUnit``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/serUSD.*
  :width: 128px
  :align: left

**A serUSD is the serSU of the documentary units: single objects that repeat and do not touch each other, known from a source and not from the site.**

*Example.* An eighteenth-century engraving shows a row of identical columns
along a street that has since disappeared. One serUSD records the row.

The rules are those of the serSU: identical objects, not touching, and a
series that replaces the single units (take one out and make it a USD when it
needs its own record).

How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/serUSD.rst

.. TRY-IN-EMSTUDIO: serUSD

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.


.. _usvsection:

3. Virtual Stratigraphic Units (USV)
------------------------------------

These represent elements that no longer exist and must be reconstructed. Their existence is inferred through presence of physical gaps on archaeological evidence, analysis of surrounding structures, architectural necessity, and comparative studies. Virtual units are essential for understanding the complete stratigraphic sequence, even though they cannot be directly observed. Their reconstruction requires careful analysis and interpretation of available evidence. 

They are divided into:

.. _usvnodes:

3.1 USV/s - Structural Stratigraphic Unit (``StructuralVirtualStratigraphicUnit``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/USVs.*
  :width: 128px
  :align: left

**A USV/s puts back the missing part of something that still exists in part.** The fragment is on site (an SU), a negative unit (US-, written -SU in older texts) records what took the rest away, and the USV/s is the hypothesis of what is missing.

*Example.* On the Great Temple the foundation SU001 survives only in part,
because a later destruction (SU019) took its upper part away. USV100 completes
the foundation: it is after SU001 (it sits on the surviving part) and it rests
on the evidence of SU001 itself. See :doc:`reading_a_graph`.

Because the fragment is there, the existence of a USV/s is physically proven:
what is hypothetical is its shape, not the fact that it existed.

.. figure:: img/B01.png
  :width: 600
  :align: center 
  
  Example: On top of a podium SU01 there is a SU02 (in situ), fragmented due to a -SU03 (destruction of the upper part of the column). A USV/s 100 hypothetical reconstruction is provisioned in order to restore the action of destruction -SU03.

How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/USVs.rst

.. TRY-IN-EMSTUDIO: USVs

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.



3.2 USV/n - Non-Structural Stratigraphic unit (``NonStructuralVirtualStratigraphicUnit``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/USVn.*
  :width: 128px
  :align: left

**A USV/n is a reconstruction with no fragment on site: you propose it from comparisons, treatises and general rules.**

*Example.* Only the podium of a temple survives. You propose the columns on top
of it because every temple of that type had them, not because a piece of
column was found. Each proposed column is a USV/n.

A USV/n is not connected to a negative unit: there is no trace of a removal,
so its existence rests only on the sources.

.. figure:: img/B02.png
  :width: 600
  :align: center 

  Example: There are only the remains of a podium SU01. A USV/n 100 hypothetical reconstruction is provisioned (without physical destruction signs that prove the presence of a column).

How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/USVn.rst

.. TRY-IN-EMSTUDIO: USVn

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.


.. _usvseries:

3.3 serUSVn - Serial NonStructural Virtual Stratigraphic Unit (``SeriesOfNonStructuralVirtualStratigraphicUnit``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/serUSVn.*
  :width: 128px
  :align: left

**A serUSVn is a series of identical reconstructed objects with no fragment on site: the columns of a colonnade, a row of acroteria.**

*Example.* On a podium with no trace of its columns you propose a peristasis of
twelve equal columns: one serUSVn instead of twelve USV/n.

The rules are those of the serSU: identical objects, not touching, one series
instead of many units. This node *stands for* the whole group.

.. note::

   **"Proxy" in two senses — do not confuse them.** Here the word is used
   informally: a seriation node *stands for* a group of objects. The other sense
   — the 3D *proxy* of a stratigraphic unit, the segmented volume — is, since
   EM 1.6, a **property** of that unit (the quale ``geometry``) and not a node of
   its own: the geometry attaches to the US as a property, carrying its own
   paradata chain, with the numbers held in a semantic shape. See
   :ref:`geometry`.

.. figure:: img/B03.png
  :width: 600
  :align: center 

  Example: There are only the remains of a podium SU01. A USV/n 100 hypothetical reconstruction series of columns is provisioned (without physical destruction signs that prove the presence of a column). The series node allows to instance several USV/n at once.

.. figure:: img/B04.png
  :width: 400
  :align: center 

  Example: On top of a podium SU01 there is a column SU02 (in situ) fragmented due to a -SU03 (destruction of the upper part of the column). A USV/s 100 hypothetical reconstruction is provisioned in order to restore the destruction’s action -SU03. A series USV/n 101 is provided in order to complete the peristasis of the temple.

How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/serUSVn.rst

.. TRY-IN-EMSTUDIO: serUSVn

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.


.. _serusvsnode:

3.4 serUSVs - Serial Structural Virtual Stratigraphic Unit (``SeriesOfStructuralVirtualStratigraphicUnit``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/serUSVs.*
  :width: 128px
  :align: left

**A serUSVs is a series of identical USV/s: the same missing part, completed on many fragments that repeat.**

*Example.* Twenty column bases survive, each broken at the same height: one
serUSVs completes the twenty shafts instead of twenty USV/s.

How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/serUSVs.rst

.. TRY-IN-EMSTUDIO: serUSVs

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.



4. Special Finds, Virtual Special Finds and Repositioned Special Finds (SF, VSF and RSF):
-----------------------------------------------------------------------------------------

These three categories describe the life of an object that can be told apart from the layers around it — a block, a column drum, a tile, a coin — from the moment it is found to the moment it is put back, physically or virtually.

* The **Special Find (SF)** is the object as it was **found and documented**: movable, found erratic or inside a layer, taken out during the excavation.
* The **Repositioned Special Find (RSF)** is an object **fixed and immovable**, intentionally put back into a stable unit or into a new functional placement.
* The **Virtual Special Find (VSF)** is the object **as it was**: a hypothesis supported by paradata, which holds the fragments or completes what was restored.

The invariant between SF and RSF is **movable / immovable**. Neither the distance travelled nor what we know about the original position decides the category.

.. note:: **How the object lay is an attribute, not a class.**

   Archaeological usage has codified none of these words, so Extended Matrix fixes them here and keeps to them.

   **In situ**: the object lies where it was made to lie.

   **Redeposited**: a process moved it where it was found — dumping, levelling, erosion. A block in secondary deposition lying inside a layer is redeposited.

   **Fallen in position**: a collapse found where it fell — the stones of a vault on the floor beneath it. The position is accidental but measurable, and it documents the collapse.

   In all three cases the object is a **Special Find (SF)**: these are ways of lying, recorded on the find, not kinds of node. In particular a collapse found in position is an SF, never a "repositioned" find.

   **Repositioned** is no longer said of an SF. An object put back *intentionally* and fixed — a spolium in a wall, a column drum set as street furniture, a historical physical anastylosis — is an **RSF** (section 4.3). An object put back *virtually*, in a position argued from evidence, is a **VSF** reconstructed from the SF (section 4.2): every anastylosis we propose is a VSF.

   A find is attached to the unit that holds it with an ``is_part_of`` edge. The unit does not change type — there is no container node type and no "US node group": containment is a relation, and the presence of ``is_part_of`` edges is the only thing that makes a unit a container. A redeposited find gives that unit a *terminus post quem* and nothing further; the chronological statement travels on the epoch edges, never on the containment.

.. _sfnodes:

4.1 SF - Special Find (``SpecialFindNode``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/SF.*
  :width: 128px
  :align: left

A **movable** physical object, found erratic or inside a layer and taken out during the excavation, documented **where it was found**. The definition is positive: the SF is what was observed — its findspot, its way of lying, its colour, material, dimensions — and not "an object whose original position is unknown". Fragmented or intact, in situ, redeposited or fallen in position, it is an SF.

.. figure:: img/B05.png
  :width: 400
  :align: center

  Example: Consider a collapsed column (SF01) found near a podium (SU01). The SF documents the actual found piece, while its corresponding VSF represents the column as it was, completing the missing parts. This pairing allows clear distinction between the original element (SF) and its reconstruction (VSF).

.. figure:: img/B06.png
  :width: 400
  :align: center

  Example: There are only the remains of a podium SU01 with a collapsed column SF01 (special find 01). A USV/n 100 series hypothetical reconstruction of the colonnade is provisioned using the SF as a source.

**The SF in an earlier epoch.** The same object can be drawn in more than one epoch (see :ref:`instancechains`). An earlier instance is an **SF** only when the piece we have today can be estimated **equal** to the ancient one — a very good state of preservation. Otherwise the ancient object is a **VSF**. The representation models of an SF and of its VSF are almost always different: the SF is the surveyed piece, the VSF the object as it was.


How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/SF.rst

.. TRY-IN-EMSTUDIO: SF

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.

4.2 Virtual Special Find (``VirtualSpecialFindNode``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/VSF.*
  :width: 128px
  :align: left

A Virtual Special Find (VSF) is the object **as it was**, a hypothesis supported by paradata. It has **two roles**:

(a) **The VSF that holds the fragments.** The SF are part of it (``is_part_of``; in RDF the VSF ``em:reconstructsFrom`` each SF): the column reassembled from its drums, the moulding from its blocks. The VSF is one whole proxy; no boolean is needed.

(b) **The VSF that completes what was restored.** The missing part around the piece that survives: the capital completed around its preserved half, the roof around the tile that was put back.

Two schools of work are both correct, and Extended Matrix records either:

* **restore the block** — the surveyed piece is integrated where it is missing;
* **remodel the ancient version under control** — a new model of the intact object, with a correct topology (splines, clean surfaces) and the surveyed piece as its reference.

In both cases the difference between the piece that survives (SF) and the intact ancient one (VSF) is obtained by a **boolean** operation: the VSF minus the SF is the integration, the VSF alone the object as it was.

Like other virtual stratigraphic units (VSU/s), a VSF inherits specific physical properties from its corresponding SF, such as material characteristics, certain dimensions, decorative features, and construction techniques. This inheritance of properties ensures that the reconstruction remains coherent with the original element's characteristics.

An **anastylosis** — putting a find back where it stood — is always a VSF, a whole block put back virtually included (a VSF with one member). The passage of each fragment from its findspot to its place is carried by a document of type "anastylosis" (section :ref:`anastylosis_document`).

VSF as Container (Group Node)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A Virtual Special Find can also act as a **container** for Special Finds. This represents the part--whole relationship where fragments (SF) belong to a reconstructed whole (VSF).

For example: fragments of tiles (SF) that belong to a reconstructed roof (VSF), or individual moulding elements (SF) that compose a complete architectural moulding (VSF). In these cases the relationship is **mereological** (``is_part_of``), not stratigraphic.

In the yEd GraphML editor, this is represented by drawing the VSF as a **group node** with a gold background (``#B19F61``) and placing the SF nodes inside it. On import, each contained SF receives an ``is_part_of`` edge pointing to the VSF container.

.. figure:: img/containment/vsf_container.png
   :width: 200
   :align: center

   A Virtual Special Find (USV140) acting as a container for a Special Find (T43). The moulding base (T43) is part of the complete moulding (USV140).

The VSF container maintains all its normal stratigraphic relationships (epoch connections, temporal edges with other units, etc.) in addition to the containment relationships with its parts.

.. seealso::
   :ref:`ispartof` for details on the ``is_part_of`` connector.


How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/VSF.rst

.. TRY-IN-EMSTUDIO: VSF

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.

.. _servsfnode:

4.2.1 serVSF - Serial Virtual Special Find (``SeriesOfVirtualSpecialFindUnit``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/serVSF.*
  :width: 128px
  :align: left

A series of Virtual Special Finds is the **repetition of one and the same object**. Like the other series (serSU, serUSD, serUSV/n, serUSV/s), the series is itself a unit.

*Example*: a broken tile found in the collapse (SF) is completed with a VSF; the roof is then covered with that same tile, instanced over its whole surface with a **serVSF**. The repaired tile (the VSF) is part of the series (``is_part_of``); the series says "this, repeated", and its paradata say where and how many.

.. warning::
   A serVSF is **not** for pieces that are all different. The drums of a column that tapers are each a VSF of their own (or an SF), held by the VSF of the column: the discriminant is the identity of form, not the number of pieces.

A serVSF is drawn as an **ellipse** (the shape of every series) with the colours of the VSF.


How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/serVSF.rst

.. TRY-IN-EMSTUDIO: serVSF

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.

.. _rsfnode:

4.3 RSF - Repositioned Special Find (``ReusedSpecialFindNode``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/RSF.*
  :width: 128px
  :align: left

A **Repositioned Special Find (RSF)** is a physical object, **fixed and immovable**, that has been **intentionally** put back:

- into a **stable unit** — a wall, a pavement: the typical *spolia* case, an inscription cemented into the masonry of a later church;
- or into a **new functional placement** — a column drum set in a square as street furniture.

A historical **physical anastylosis** (the blocks of a temple put back on site by a restoration of the past) is an RSF too. Reuse, the *spolia*, is one case within this definition, not the definition itself.

The defining property is **immobility**. Having travelled is not the criterion: a redeposited block lying in a layer has moved just as far, and a collapse fallen in position lies in a measurable place too, but nobody put them there and they can be lifted: they are SF.

.. note::
   The node keeps its historical identifiers — the class ``ReusedSpecialFind`` and the
   ontology URI ``em:ReusedSpecialFind`` — so that every file and every triple already
   written still resolves. What changed is its label and its definition.

Distinction from Special Find (SF)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The boundary between SF and RSF is *physical mobility*, not curatorial
status:

- An architectural block in a museum exhibition or in a storage
  facility — even if it once stood in a different position — is still
  a **Special Find (SF)**. It is movable, can be transported for a
  temporary exhibition, can be re-displayed elsewhere. The same applies
  to objects merely resting on the archaeological site, and to a
  collapse found where it fell.

- An ancient inscription cemented into the masonry of a later building,
  a frieze fragment embedded as filler in a Roman wall, a column drum
  re-used as a threshold and locked into place, a drum fixed in a square
  as a bollard — these are **Repositioned Special Finds (RSF)**. Their
  immobility is *structural*: removing them means destroying or
  dismantling what holds them.

Container relationship
^^^^^^^^^^^^^^^^^^^^^^

An RSF put back into a stable unit belongs to that unit as a
**container** — typically the later wall or masonry that physically
incorporates it. The relationship is expressed via the
standard ``is_part_of`` connector, exactly like an SF inside an SU
container:

- **container SU** → contains → **RSF**

The container SU may itself belong to any epoch and any reconstructive
status; the RSF carries its own dating and provenance, independent
from the host.

.. seealso::
   :ref:`ispartof` for details on the ``is_part_of`` connector, and
   the *SU as Container* paragraph in section 1.1 for the
   group-node rendering convention.

Visual representation
^^^^^^^^^^^^^^^^^^^^^

In yEd the RSF is rendered as an **octagon with a red border**
(``#9B3333``) and a white fill — visually distinct from SF (also
octagon, but with the SF gold border ``#AF8208``) and from VSF (gold
border ``#70581E``). The red border signals that the object has been
put back and fixed, and makes it immediately readable in the matrix.

Archaeological examples
^^^^^^^^^^^^^^^^^^^^^^^

- An ancient inscription bearing a dedication, originally part of a
  Roman temple, cemented into the wall of a medieval church built on
  the temple's ruins.
- A column capital re-used as the base of a sundial in a later
  courtyard.
- A frieze fragment from a destroyed building, embedded as filler
  during the construction of a Byzantine fortification wall.
- A column drum set upright in a modern square as street furniture.
- The blocks of a temple front put back on site by a restoration of the
  early twentieth century.

In each case the same physical object is recorded as an RSF for the
later context (where it is now immobile); if its earlier life is
documented, the RSF can carry additional links back to its original
context as paradata.


How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/RSF.rst

.. TRY-IN-EMSTUDIO: RSF

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.

.. _anastylosis_document:

4.4 The anastylosis as a dynamic document
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An anastylosis moves nothing in the record: the SF keeps the position where it was found, the VSF holds the position where the object stood. What passes from one to the other is a **document of type "anastylosis"**: for each fragment, the trajectory from its findspot to its original position, in **versions** (each version the output of the step that made it, in the digital chain of the project).

The Extended Matrix reads it in three parts:

* **the argument** is the *paradata of the VSF*: one extractor for each join read on an SF — the fracture surfaces that match, the dowel holes, the modules, the measures — and the combiner that puts them together into the position of the VSF;
* **the act** is an *activity group* "Anastylosis": who did it, when, and which version of the document;
* **the same reading backwards** — from the original position to the findspot — is the **simulation of the collapse**, a Stratigraphic Event (SE) whose 3D simulation is a paradata of its own.

*Example.* The vault of room 44 is found fallen in position on the floor: its fragments are SF, inside the collapse layer (``is_part_of``). The vault as it was is a VSF that holds them. The anastylosis document "Room 44 — vault, v2" carries, for each SF, its trajectory to the vault; the paradata group of the VSF holds the extractors of the joins (two fracture surfaces, a dowel hole, the module of the coffers) and the combiner that proposes the position; the activity group "Anastylosis 2026" says who made version 2 and when. Read backwards, the trajectories give the SE "collapse of the vault", whose kinematic simulation is a paradata of the event.

Cumulative example of different USV nodes used together
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: img/B07.png
  :width: 600
  :align: center 
  
  USV/s and USV/n are used together. Different -SU allow to propose different USV/s.

5. Transformation Stratigraphic Unit (``TransformationStratigraphicUnit``):
---------------------------------------------------------------------------

.. image:: img/2D/TSU.*
  :width: 128px
  :align: left

**A TSU records a change on a surface that is already there: a stain, a crust, a loss of material, a crack.** It is not a new object; it is something that happened to one.

*Example.* The plaster of a wall blackened by a fire: the wall is an SU, the
blackening is a TSU on it.

These units represent the record of chemical, physical, or biological changes that have occurred over time on a specific surface or material. TSUs allow for the documentation and visualization of not only the current state of preservation but also the chronological sequence of transformative processes within a historic structure. This provides a dynamic perspective that captures all transformations affecting stratigraphic objects.
By mapping these transformations, it becomes possible to analyze the life cycle of historic structures in greater detail, offering insights that support the planning of conservation and restoration strategies.

Typologies of Transformation Stratigraphic Units
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

According to the international standards for identifying and classifying surface degradation pathologies [`ICOMOS-ISCS Glossary of Stone Terms (PDF) <http://openarchive.icomos.org/434/1/Monuments_and_Sites_15_ISCS_Glossary_Stone.pdf>`_
], four primary types of transformations have been identified. These typologies are grouped based on the type of modification they produce on the surface, following the principles of stratigraphy:

- **Colour Change**:
  Refers to alterations in the color of a surface due to chemical, biological, or environmental factors.

- **Negative/Subtractive Transformation**:
  Includes processes like detachment or material loss, where portions of the surface are removed due to factors such as erosion, spalling, or mechanical damage.

- **Positive/Additive Transformation**:
  Encompasses processes where material is added to the surface, such as deposits of dust, salts, or bio-colonization like moss and lichens.

- **Translational Transformation**:
  Includes deformations or displacements such as cracks, shifts, or warping of the surface, which may result from structural movement, thermal expansion, or other stress factors.



How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/TSU.rst

.. TRY-IN-EMSTUDIO: TSU

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.


.. _usnnode:

6. Negative and neutral units: US- and USNt
-------------------------------------------

Some units are empty spaces. Extended Matrix tells two kinds apart, because
they mean opposite things.

6.1 US- - Negative Stratigraphic Unit (``NegativeStratigraphicUnit``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/USN.*
  :width: 128px
  :align: left

**A US- is an empty space left by a removal: a pit cut into a layer, an opening broken through a wall, an erosion surface, a demolition.** Something was there and was taken away. Older texts write it -SU; in the graph its type is ``USN``.

*Example.* On the Great Temple, the destruction that took away the upper part
of the foundations is the negative unit that USV100–USV108 complete (see
:doc:`reading_a_graph`).

A US- is evidence of an **act**, and it can be dated: it is after everything it
cuts.

How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/USN.rst

.. TRY-IN-EMSTUDIO: USN

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.


.. _usntnode:

6.2 USNt - Neutral Stratigraphic Unit (``NeutralStratigraphicUnit``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/2D/USNt.*
  :width: 128px
  :align: left

**A USNt is an empty space that was built on purpose: a door or window opening, a niche, the empty volume of a room.** Nothing was ever removed: the wall was built around it.

*Example.* The opening of a door left in a wall while the wall was being built.
It is as old as the wall, and no later act made it.

A USNt is evidence of an **intention**. Reading it as a US- would date it to a
removal that never happened. Being a void, it cannot cut, fill, abut or be
bonded to anything: it takes only "is after" in either direction.

How it connects
^^^^^^^^^^^^^^^

.. include:: _generated/connections/USNt.rst

.. TRY-IN-EMSTUDIO: USNt

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.


See :ref:`continuity_node` in the Auxiliary Stratigraphic Nodes section for the temporal semantics that govern how real and virtual units persist across epochs.

