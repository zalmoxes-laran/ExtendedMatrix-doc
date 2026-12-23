Connectors
==========

.. _emconnectors:

In the Extended Matrix formal language, connectors (or edges) represent relationships between different nodes in the stratigraphic documentation. These connections help establish temporal sequences, show relationships between elements, and document data provenance. Each connector type has specific rules about which kinds of nodes it can connect, ensuring that the resulting graph maintains logical consistency.

Connector Types
---------------

1. Chronological Relationships
------------------------------

These connectors establish temporal relationships between stratigraphic units.

.. _isafter:

.. _isbefore:

1.1. Is After (``is_after``) — the arrow goes down
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**The arrow always goes from the more recent unit to the older one, and you read
it "is after".** In the matrix the recent units sit higher, so the arrow points
down.

.. figure:: img/connectors/is_after.*
   :width: 480px
   :align: center

   Left: SU2 sits on top of SU1, so SU2 *is after* SU1 and the arrow goes down
   from SU2 to SU1. Right: the most common mistake, an arrow that climbs from
   the older unit to the more recent one. It says the opposite of what you see
   on site.

Read every arrow aloud, from where it starts to where it ends: *"SU2 is after
SU1"*. If the sentence sounds wrong, the arrow is the wrong way round.

*A practical example.* On the Great Temple of Sarmizegetusa a restoration of the
late 1970s and 1980s (SU020) rebuilt the walls on top of a destruction surface (SU019), which
in turn cuts the Roman foundations (SU001–SU004). The arrows run
SU020 → SU019 → SU001: each one says "is after" the unit below it. See
:doc:`reading_a_graph` for the whole excerpt.

**Why "is after" and not "is before".** The same fact can be said both ways:
"SU2 is after SU1" and "SU1 is before SU2". The graph stores it once, in the
direction of the arrow you draw, and that direction is ``is_after``. Earlier
versions of this manual called the arrow ``is_before``: that name survives only
as the *reverse reading*, the one a tool uses when it walks the arrow backwards
(from the older unit to the more recent one). You never draw it.

.. include:: _generated/connections/edge_is_after.rst

.. _hassametime:

1.2. Has Same Time (``has_same_time``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/connectors/has_same_time.png
   :width: 128px
   :align: left

Indicates that two elements are contemporaneous, meaning they existed or were created at the same time. This relationship helps establish horizontal relationships in the stratigraphic sequence.

.. include:: _generated/connections/edge_has_same_time.rst

.. _changedfrom:

1.3. Changed From (``changed_from``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/connectors/changed_from.png
   :width: 128px
   :align: left

Links two instances of the same object when the object **changes position in space**: the unit in the new position *changed from* the unit in the original one. The edge goes from the new position to the original one, so in the Matrix the arrow goes **down**, as the chronology does. It is drawn as a **dotted line**.

Use it **only when the object changes position**. A change of function where the object stands creates no instance: the same unit stays one node.

.. include:: _generated/connections/edge_changed_from.rst


.. _instancechains:

Instance Chains
^^^^^^^^^^^^^^^

When the same physical object moves across epochs -- it collapses, is carried away, ends up in a museum -- each position is a distinct stratigraphic unit, and the ``changed_from`` connector links these instances into a navigable **instance chain**. The chain is traversed transitively: if A ``changed_from`` B and B ``changed_from`` C, then A, B, and C form a single instance chain representing the complete biography of a physical object through time.

.. figure:: img/connectors/instance_chain_example.*
   :width: 560
   :align: center
   :alt: Three epoch bands, newer on top. Today: SF5000-A, the capital on the ground. After Rome, the collapse: USD5000-B, the capital collapsed, known from a source. Roman era: USM5000-C, the capital in its original place. Dotted arrows labelled changed from go down from SF5000-A to USD5000-B and from USD5000-B to USM5000-C.

   An instance chain: one capital in three positions. Today on the ground as a Special Find (SF5000-A), after Rome collapsed (USD5000-B), in the Roman era in its original place (USM5000-C). The dotted ``changed_from`` arrows go down, from each newer position to the one before it.

For example:

* A capital found on the ground today (Special Find, SF5000-A)
* The same capital as a collapsed element in a previous epoch (Documentary Stratigraphic Unit, USD5000-B)
* The same capital in its original Roman-era position (Stratigraphic Unit, USM5000-C)

These three nodes are connected by ``changed_from`` edges -- SF5000-A *changed from* USD5000-B, USD5000-B *changed from* USM5000-C -- forming a chain that documents the complete life of a single physical object. Never the other way round: an edge from USM5000-C to USD5000-B would say that the Roman capital changed from its own collapse.

**Each instance has its own position and its own state.** Being a unit, every instance of the chain has its epochs, its representation models — whose transformation is the position of the object in that epoch — and its *conservation state* property: the capital in its Roman place may be "excellent", the same piece found today "poor". The proxy of the object has **one geometry**, held by one instance; the others are drawn with it, each at its own position. An earlier instance is a Special Find only when the piece we have can be estimated equal to the ancient one; otherwise it is a Virtual Special Find (see :ref:`sfnodes`).

A unit that merely **survives** unchanged into later epochs is not a chain: it is one node that also *survives in* those epochs, with one position.

.. tip:: Naming Convention for Instance Chains

   A recommended (but not enforced) naming convention for instance chains is:
   ``{TYPE}{ID}-{LETTER}``: the same number, a letter for each instance.
   **The letters tell the instances apart; they are not necessarily in order.**
   Which instance is older is said by the epoch of each unit and by the
   direction of ``changed_from``, never by the letter.

   For example: ``SF5000-A``, ``USD5000-B``, ``USM5000-C``.

   This convention is purely organisational. The system relies solely on ``changed_from``
   edges to identify chains, never on name parsing.

.. note::
   The ``changed_from`` connector can link **any combination** of stratigraphic node types,
   including container nodes (US, USD, VSF acting as group nodes). Mixed-type chains
   (e.g., US to USD to SF) are fully supported and common in practice.

2. Provenance Relationships
---------------------------

.. _provenance:

2.1. Provenance (``provenance``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/connectors/provenance.png
   :width: 128px
   :align: left

Represents all data and property provenance relationships in the Extended Matrix. This connector type is used to document how properties are associated with stratigraphic units, how data is extracted from sources, and how information is combined or synthesized.

**The chain always passes through an extractor.** A document says nothing until
someone reads it: the reading is the extractor. So a combiner never points to a
document, and a property never points to a document: both go through the
extractors.

Read the chain from the unit down to the evidence:

*USV100 has the property* building_type *— which comes from the combiner C.01
— which combines two readings, the extractors D.35.01 and D.35.02 — which are
both extracted from the document D.35.*

Read it the other way, from the evidence up, and it becomes the argument:
*document → extractor → combiner → property → unit*.

.. figure:: img/connectors/paradata_chain.*
   :width: 600px
   :align: center

   Left: a real chain from the Great Temple of Sarmizegetusa. The combiner C.01
   joins two readings of the same document. Right: the mistake seen most often,
   a combiner drawn straight to the document. Nothing says *what* was read in
   it, and s3Dgraphy does not accept the link.

In the graph, "provenance" is four relations, one for each step of the chain:

``has_property`` (unit → property)

.. include:: _generated/connections/edge_has_property.rst

``has_data_provenance`` (property → extractor or combiner)

.. include:: _generated/connections/edge_has_data_provenance.rst

``combines`` (combiner → extractor)

.. include:: _generated/connections/edge_combines.rst

``extracted_from`` (extractor → document)

.. include:: _generated/connections/edge_extracted_from.rst

3. Special Relationships
------------------------

These connectors handle specific cases and general relationships.

.. _contrastswith:

3.1. Contrasts With (``contrasts_with``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/connectors/contrasts_with.png
   :width: 128px
   :align: left

Represents contrasting or mutually exclusive time branches in the documentation.

.. include:: _generated/connections/edge_contrasts_with.rst


.. _genericconnection:

4. Containment Relationships
----------------------------

These connectors express mereological (part--whole) relationships between stratigraphic units.

.. _ispartof:

4.1. Is Part Of (``is_part_of``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Indicates physical containment: a node is physically contained within another stratigraphic unit. This relationship is **mereological** (part--whole), not chronological or stratigraphic.

In the GraphML representation, containment is expressed through **group nodes**: a container (US, USD, or VSF) is drawn as a yEd group node, and the contained elements (typically SF or VSF) are placed visually inside it. On import, s3Dgraphy converts this visual nesting into explicit ``is_part_of`` edges.

.. figure:: img/connectors/containment_example.png
   :width: 200
   :align: center

   Example of containment: a wall (US10101) contains a reused capital (SF10102). The find is drawn inside the US group node in yEd. (A capital built into a wall, fixed and immovable, is a Repositioned Special Find, RSF: see :ref:`rsfnode`. The figure is older than that definition and still shows it as an SF.) On import, an ``is_part_of`` edge is created from SF10102 to US10101.

**Common use cases:**

* A wall (US) contains a reused capital (RSF) -- the RSF ``is_part_of`` the US
* A layer (US) contains a block fallen in position (SF) -- the SF ``is_part_of`` the US
* A reconstructed roof (VSF) is composed of tile fragments (SF) -- each SF ``is_part_of`` the VSF
* A documentary unit (USD) contains a special find (SF) identified through archival sources

.. include:: _generated/connections/edge_is_part_of.rst

.. note::
   The container node retains all its normal stratigraphic properties and relationships
   (epoch connections, temporal edges, activity membership, representation models, etc.).
   Containment is a relationship (edge), not a change in node type: a US that contains
   elements is still a US. The presence of ``is_part_of`` edges is the only discriminant
   that identifies a node as a container.

.. note:: **CIDOC CRM projection.**

   Every containment is exported as ``crm:P46i_forms_part_of``, the generic mereological
   property. When the container is a **US**, a second and more precise triple goes out
   beside it: ``crmarchaeo:AP21i_is_contained_in``, the CRMarchaeo shortcut for the path
   *E18 Physical Thing → A7 Embedding → A2 Stratigraphic Volume Unit*. This is the
   archaeologically correct statement for a find inside a deposit — the object is
   contained in the unit, not a constituent part of it — and it is a refinement rather
   than a correction, since CRMarchaeo declares ``AP18`` a subproperty of ``P46``.

   The refinement is withheld for the other containers on purpose: ``AP21i`` ranges
   strictly over ``A2 Stratigraphic Volume Unit``, and only the US maps to A2 (a USD and
   the virtual units map to ``A8``, a VSF to ``E89``/``E19``). Saying *how* an object sits
   in a deposit — embedded since the deposit formed, or intrusive — needs the full
   ``A7 Embedding`` node, which is not modelled and is an open point with CRMarchaeo.

.. note::
   The reverse relationship ``has_part`` is automatically generated by s3Dgraphy.
   When querying from the container's perspective, use ``has_part``; when querying
   from the contained element's perspective, use ``is_part_of``.


Technical Implementation Notes
------------------------------

Provenance Implementation in s3dgraphy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

While the Extended Matrix formal language defines a single "provenance" connector type, the s3dgraphy library internally differentiates this connection based on the types of nodes being connected:

* When connecting a Stratigraphic Unit to a Property Node, it's treated as a "has_property" relationship
* When connecting a Property Node to an Extractor/Combiner Node, it's handled as a "has_data_provenance" relationship
* When connecting an Extractor Node to a Document Node, it's processed as an "extracted_from" relationship
* When connecting a Combiner Node to an Extractor Node, it's managed as a "combines" relationship

This internal differentiation allows s3dgraphy to maintain appropriate validation rules and processing logic while presenting a simplified connection model to users. You draw one kind of provenance line; s3Dgraphy gives each one its precise name.

Swimlanes and Groups in the Multi-Knowledge Graph (MKG)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In the visualization of the Extended Matrix, swimlanes and groups are represented as visual containers. However, s3dgraphy internally interprets these as nodes with specific connections to the elements they contain:

1. **Epoch Swimlanes**
   * Nodes within an epoch swimlane are connected to that epoch through two possible relationships:

     - ``has_first_epoch``: Indicates the swimlane where a stratigraphic unit first appears
     - ``survive_in_epoch``: Used for subsequent swimlanes where the unit continues to exist

   * The survival of a unit in subsequent epochs depends on its relationship with chronologically later continuity nodes

2. **Activity Groups**
   * Elements within an activity group are connected to the group through the ``has_activity`` relationship
   * This allows for the organization and categorization of related stratigraphic units based on common activities or events

3. **Time Branch Groups**
   * Nodes within a time branch group are connected to that group through the ``has_timebranch`` relationship
   * This structure enables the representation of alternative interpretations or hypotheses about the stratigraphic sequence

4. **Stratigraphic Container Groups (US, USD, VSF)**
   * A group node with a specific background color identifies a stratigraphic container:

     - ``#9B3333`` (dark red): US container (Stratigraphic Unit)
     - ``#D86400`` (orange): USD container (Documentary Stratigraphic Unit)
     - ``#B19F61`` (gold): VSF container (Virtual Special Find)

   * On import, the group node is converted into a regular stratigraphic node of the appropriate type
   * Child nodes inside the group receive ``is_part_of`` edges pointing to the container
   * The container retains all normal stratigraphic relationships (epoch, activity, temporal edges)

These internal representations allow s3dgraphy to maintain the logical structure of the Extended Matrix while providing an intuitive visual representation through swimlanes and groups in the user interface.

