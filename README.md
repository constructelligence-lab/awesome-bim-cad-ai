# Awesome BIM, CAD and AI

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Open-source tools for **BIM, architecture and engineering**, and the AI that is starting to drive them: IFC and open BIM, Blender, CAD and code-CAD, computational design, simulation, point clouds, and assistants, text-to-CAD and generative tools for buildings. Each entry has an honest caveat, because this field is moving fast, much of the AI side is under a year old, and "works in the demo" is not the same as "safe on your live project."

Every GitHub project is checked against the GitHub API for its licence, language, last commit, archived status and canonical address, and every plain link must answer. A weekly job re-checks all of it, and validation fails if the README is edited by hand.

## How to read this list

- **Licence and activity are read from the API, not typed by hand.** "None declared" means all rights are reserved by default: you may read the code but not assume you can reuse it. GPL and AGPL reach anyone who distributes the software or offers it as a service, and **Blender add-ons are generally GPL because Blender is**.
- **The caveat column is the point.** It says what catches people out: age, licence, what a tool needs, what it can change.
- **We have not run most of these.** Descriptions come from each project's own README and repository description. Tool counts, speeds and accuracy figures are the authors' own.
- **Stars measure attention, not safety.** The list is ordered by stars within a category only because that is a cheap signal of use. A popular server can still run arbitrary code in your CAD session.
- **AI entries can act on your files.** Most MCP servers here can change an open document or run code inside it. Work on a copy.
- **Projects we maintain are labelled** "Maintained by us". They are listed because they fit, and held to the same format.
- **Nothing here is an endorsement or a security review.**

## Where to start

These are starting points, not recommendations for your project.

- **Author IFC for free:** [Bonsai](https://bonsaibim.org) in Blender, built on [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell), or [FreeCAD](https://github.com/FreeCAD/FreeCAD)'s BIM workbench. Ask questions at [OSArch](https://osarch.org).
- **Script a model:** [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) for IFC, [build123d](https://github.com/gumyr/build123d) or [CadQuery](https://github.com/CadQuery/cadquery) for solids, [ezdxf](https://github.com/mozman/ezdxf) for DXF.
- **Show a model on the web:** [That Open Engine](https://github.com/ThatOpen/engine_web-ifc) or [ifc-lite](https://github.com/LTplus-AG/ifc-lite) (check [xeokit](https://github.com/xeokit/xeokit-sdk)'s AGPL terms first).
- **Let an AI assistant drive a modeller:** [Blender MCP](https://github.com/ahujasid/mcp-for-blender), [FreeCAD MCP](https://github.com/neka-nat/freecad-mcp), [RhinoMCP](https://github.com/jingcheng-chen/rhinomcp) or [agentcad](https://github.com/jdilla1277/agentcad). For Revit, Archicad and Tekla servers see our [construction MCP list](https://github.com/constructelligence-lab/awesome-construction-mcp-servers).
- **Go from text to CAD:** [text-to-cad](https://github.com/earthtojake/text-to-cad) and [CADAM](https://github.com/Adam-CAD/CADAM) for products; [Text2BIM](https://github.com/dcy0577/Text2BIM) is the research reference for buildings.

<!-- begin:index -->
*194 entries (182 GitHub projects and 12 links) checked on 2026-12-28. Licence, language, last commit and archived status are read from the GitHub API, not typed by hand.*

**Contents:** [Open BIM and IFC](#open-bim-and-ifc) · [Blender for architecture and BIM](#blender-for-architecture-and-bim) · [CAD and parametric modelling](#cad-and-parametric-modelling) · [Computational design: Grasshopper, Dynamo and Speckle](#computational-design-grasshopper-dynamo-and-speckle) · [Viewers and web 3D](#viewers-and-web-3d) · [File formats and interoperability](#file-formats-and-interoperability) · [GIS, site and cities](#gis-site-and-cities) · [Energy, daylight and fire simulation](#energy-daylight-and-fire-simulation) · [Structural and engineering analysis](#structural-and-engineering-analysis) · [Point clouds, scans and reality capture](#point-clouds-scans-and-reality-capture) · [AI assistants and MCP servers for CAD and BIM](#ai-assistants-and-mcp-servers-for-cad-and-bim) · [Text-to-CAD and generative CAD](#text-to-cad-and-generative-cad) · [AI for buildings: text-to-BIM, floor plans and design](#ai-for-buildings-text-to-bim-floor-plans-and-design) · [AI image and 3D tools for architecture](#ai-image-and-3d-tools-for-architecture) · [Datasets and benchmarks](#datasets-and-benchmarks) · [Drawings, PDFs and takeoff](#drawings-pdfs-and-takeoff) · [Related lists, standards and communities](#related-lists-standards-and-communities)

### Open BIM and IFC

The core of open BIM: reading, writing, checking and viewing IFC without a commercial BIM application. IfcOpenShell is the centre of gravity; most other projects here sit on it or beside it.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Pascal Editor](https://github.com/pascalorg/editor) | Local-first, MIT-licensed 3D building editor in the browser: sites, levels, walls, slabs, roofs, openings and furniture, scan-to-BIM reference layers, and an MCP server so agents can read and edit scenes | A young and fast-growing project, so its interfaces and file format may change. It uses its own scene format rather than authoring IFC | MIT | TypeScript | 2026-12-28 |
| [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) | The reference open-source IFC toolkit: a C++ geometry engine with Python bindings, IfcConvert, IfcPatch, IfcTester and the code behind Bonsai | LGPL, so linking is fine but changes to the library itself stay open. The monorepo is large; most people start with the Python package and the docs site | LGPL-3.0 | C++ | 2026-12-28 |
| [BIMserver](https://github.com/opensourceBIM/BIMserver) | An open-source BIM model server: stores IFC models, queries them and supports plugins and versioning | AGPL-3.0 and a Java server stack to run | AGPL-3.0 | Java | 2026-03-13 |
| [That Open Engine: web-ifc](https://github.com/ThatOpen/engine_web-ifc) | Reads and writes IFC files in JavaScript and WebAssembly at native speed; the parser under That Open's viewers | Parsing and geometry only: you build the interface yourself. MPL-2.0 is file-level copyleft | MPL-2.0 | TypeScript | 2026-12-28 |
| [xeokit SDK](https://github.com/xeokit/xeokit-sdk) | WebGL toolkit for viewing high-detail, full-precision BIM and AEC models in the browser | AGPL-3.0: use in a networked product has obligations, so check whether you need a different licence before you build on it | AGPL-3.0 | HTML | 2026-12-21 |
| [That Open Engine: components](https://github.com/ThatOpen/engine_components) | Browser BIM toolkit on top of web-ifc and three.js: loaders, clipping, measurements, classification, IFC properties and more | A developer toolkit, not an application. APIs have changed between major versions, so pin a version | MIT | TypeScript | 2026-12-21 |
| [xBIM Essentials](https://github.com/xBimTeam/XbimEssentials) | A .NET library for reading, writing and validating IFC data, the core of the xBIM toolkit | Licence shows as custom: read it before using it commercially. .NET only | custom | C# | 2026-12-07 |
| [xeokit BIM Viewer](https://github.com/xeokit/xeokit-bim-viewer) | A ready-made IFC, BIM and point-cloud viewer built on the xeokit SDK, with a model tree, sectioning and storey views | Same AGPL-3.0 terms as the SDK. Models are converted to xeokit's own format first | AGPL-3.0 | JavaScript | 2026-12-15 |
| [ifc-lite](https://github.com/LTplus-AG/ifc-lite) | Parses, views, queries, edits, validates and exports IFC (IFC2X3, IFC4, IFC4X3 and IFC5 draft) in the browser, with a Rust core compiled to WASM and a WebGPU renderer, plus a CLI and an MCP interface | A young project, so expect change. Its IFC5 support follows a draft standard | MPL-2.0 | TypeScript | 2026-12-28 |
| [BIMsurfer](https://github.com/opensourceBIM/BIMsurfer) | A WebGL viewer for IFC models, designed to work with BIMserver | Designed around BIMserver rather than as a standalone IFC viewer | MIT | JavaScript | 2025-12-30 |
| [Hypar Elements](https://github.com/hypar-io/Elements) | A .NET library of building elements and geometry for generating BIM-like models in code and exporting glTF and IFC | Test how its IFC and glTF output opens in the tools you use | MIT | C# | 2026-12-28 |
| [xBIM Geometry](https://github.com/xBimTeam/XbimGeometry) | The C++ and CLR geometry engine that xBIM uses to compute 3D shapes from IFC | CLR interop libraries and a C++ engine: check platform support before choosing it for a cross-platform product | custom | C++ | 2026-12-21 |
| [That Open Engine: fragments](https://github.com/ThatOpen/engine_fragment) | The Fragments format and library for fast, light loading of large BIM models in the browser | Young and moving quickly. Its GitHub description is empty, so rely on the That Open docs | MIT | TypeScript | 2026-12-08 |
| [Pascal Blender add-on](https://github.com/pascalorg/blender-addon) | Imports Pascal scenes (GLB) into Blender with their levels, zones and doors | Small and young; an import path, not a round trip | GPL-3.0 | Python | 2026-09-15 |
| [Bonsai](https://bonsaibim.org) | Native IFC authoring inside Blender (formerly BlenderBIM): model, annotate, schedule and export IFC without a separate BIM application | Lives in the IfcOpenShell repository, not its own. A real BIM authoring tool, but the workflow is different from Revit or Archicad and the learning curve is steep | n/a | n/a | n/a |

### Blender for architecture and BIM

Blender is a general 3D tool, so the architecture work happens in add-ons. Bonsai (inside IfcOpenShell) is the serious BIM one; the rest do massing, GIS, nodes and exchange.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Blender (official mirror)](https://github.com/blender/blender) | The 3D creation suite itself: modelling, geometry nodes, rendering, Python scripting. Bonsai, Sverchok and most tools in this section run inside it | This is a mirror: development happens at projects.blender.org. GPL, so add-ons that link to Blender's Python API are generally GPL too | custom | C++ | 2026-12-28 |
| [BlenderGIS](https://github.com/domlysz/BlenderGIS) *(no commits in 12+ months)* | Bridge between Blender and geographic data: import GIS files, OpenStreetMap, DEM terrain, satellite imagery and basemaps | Depends on third-party tile services whose terms you must follow. GPL | GPL-3.0 | Python | 2025-12-20 |
| [CAD Sketcher](https://github.com/hlorus/CAD_Sketcher) | Constraint-based 2D and 3D sketching for Blender, in the manner of a parametric CAD sketcher | Gives Blender a sketch workflow; it does not turn Blender into a full CAD kernel | GPL-3.0 | Python | 2026-12-02 |
| [Sverchok](https://github.com/nortikin/sverchok) | Node-based visual programming for parametric 3D modelling and computational geometry inside Blender, a Grasshopper-style workflow | Large node library and a learning curve; many nodes are geometry-focused rather than BIM-aware | GPL-3.0 | Python | 2026-12-25 |
| [Blosm (Blender-OSM)](https://github.com/vvoovv/blosm) | Imports OpenStreetMap data, terrain and (through paid tiers) Google 3D cities into Blender | The repository has no declared licence, so you may not assume you can reuse the code. Check which features are free before you rely on it | none declared | unknown | 2026-12-10 |
| [Building Tools](https://github.com/ranjian0/building_tools) | Add-on for quickly generating buildings: floorplans, floors, doors, windows, stairs and railings | Quick massing and visualisation, not documentation-grade BIM | MIT | Python | 2026-09-24 |
| [import_3dm](https://github.com/jesterKing/import_3dm) | Blender importer for Rhinoceros 3D (.3dm) files, by a Rhino developer | Import only. Rhino-side features such as history and Grasshopper are not carried across | MIT | Python | 2026-02-24 |
| [BlenderKit](https://github.com/BlenderKit/Blendkit) | Official add-on for BlenderKit, an online library of models, materials and brushes you can use inside Blender | The add-on is open source; the library is a service with free and paid tiers and its own licences per asset | GPL-2.0 | Python | 2026-12-28 |
| [Speckle for Blender](https://github.com/specklesystems/speckle-blender) | Speckle's Blender connector: send and receive models between Blender and other AEC tools through Speckle | Needs a Speckle account or server. The connector is small compared with the platform behind it | Apache-2.0 | Python | 2026-12-27 |

### CAD and parametric modelling

General CAD, from 2D drafting to code-driven solid modelling. Code-CAD (CadQuery, build123d, OpenSCAD) matters here because it is what language models can write most reliably.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [FreeCAD](https://github.com/FreeCAD/FreeCAD) | Free, open-source parametric 3D modeller with a built-in BIM workbench (IFC, walls, structures, drawings), FEM and a Python API | Capable but quirky: the topological naming problem was long a pain point, and the BIM workbench is less polished than commercial BIM tools | LGPL-2.1 | C++ | 2026-12-28 |
| [OpenSCAD](https://github.com/openscad/openscad) | Script-based solid modeller: describe geometry in code and render it | Great for parametric parts and repeatable geometry, awkward for free-form architecture. Not a BIM tool | custom | C++ | 2026-12-27 |
| [LibreCAD](https://github.com/LibreCAD/LibreCAD) | Cross-platform 2D CAD that reads and writes DXF, for drafting and plans | 2D only. DWG support is limited, so plan on DXF exchange | custom | C++ | 2026-12-28 |
| [CadQuery](https://github.com/CadQuery/cadquery) | Python parametric CAD scripting framework built on the OpenCascade kernel (OCCT) | Code-CAD: no GUI model tree. Popular as the target language for text-to-CAD research | custom | Python | 2026-12-21 |
| [build123d](https://github.com/build123d/build123d) | Python CAD programming library on OpenCascade, with a more Pythonic API than CadQuery | Code-CAD again, and younger than CadQuery, so examples and LLM training data are thinner | Apache-2.0 | Python | 2026-12-27 |
| [SolveSpace](https://github.com/solvespace/solvespace) | Small parametric 2D and 3D CAD with a constraint solver | Compact feature set; a good way to learn constraints, less so for large assemblies | GPL-3.0 | C++ | 2026-12-23 |
| [OpenCascade (OCCT)](https://github.com/Open-Cascade-SAS/OCCT) | The open-source solid-modelling kernel that FreeCAD, CadQuery, build123d and others are built on | A C++ library with a big API; most people reach it through a wrapper | LGPL-2.1 | C++ | 2026-12-24 |
| [Fornjot](https://github.com/hannobraun/fornjot) *(archived)* | An early-stage b-rep CAD kernel written in Rust | Early stage: of interest for the Rust CAD ecosystem, not for production use | custom | Rust | 2026-06-19 |
| [pythonocc-core](https://github.com/tpaviot/pythonocc-core) | Python bindings for OpenCascade for 3D geometry, CAD, BIM and CAM scripting | SWIG-generated and lower level than CadQuery or build123d | LGPL-3.0 | SWIG | 2026-12-01 |
| [MLightCAD](https://github.com/mlightcad/mlightcad) | A web-based DXF and DWG viewer and editor | Test it on your own drawings before depending on it | MIT | TypeScript | 2026-12-28 |
| [CQ-editor](https://github.com/CadQuery/CQ-editor) | A desktop editor with a 3D viewer for writing CadQuery scripts | Aimed at CadQuery; build123d users usually prefer the VS Code viewer | Apache-2.0 | Python | 2026-12-07 |
| [Mitcad](https://github.com/mitcad/Mitcad) | Free, open-source parametric 3D CAD written in Rust for Windows, Linux and macOS | New and fast-moving; check its import and export coverage against your formats before relying on it | MIT | Rust | 2026-12-28 |
| [replicad](https://github.com/sgenoud/replicad) | A library for building browser-based 3D models in code, on OpenCascade compiled to WebAssembly | Code-CAD for the web. A single maintainer and a young API | MIT | TypeScript | 2026-12-09 |
| [PartCAD](https://github.com/partcad/partcad) | A package manager for CAD parts: share and reuse parametric parts as code | Aimed at mechanical hardware; the concept transfers to building components but the library does not | Apache-2.0 | Python | 2026-12-28 |
| [OCP CAD Viewer](https://github.com/bernhard-42/vscode-ocp-cad-viewer) | A VS Code viewer for OCP-based code-CAD (CadQuery, build123d) | A viewer, not a modeller. Needs VS Code | Apache-2.0 | TypeScript | 2026-12-01 |
| [QCAD](https://qcad.org) | 2D CAD for DXF drafting on Windows, macOS and Linux, with a scripting engine | Open-source community edition plus commercial add-ons. DWG needs the paid pro tools | n/a | n/a | n/a |

### Computational design: Grasshopper, Dynamo and Speckle

Visual and scripted design tools and the data-exchange layer between them. Many of these need Rhino or Revit, which are commercial.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [pyRevit](https://github.com/pyrevitlabs/pyRevit) | A rapid application development environment for Revit: write add-ins and scripts in Python and C# and share them as extensions | Needs Revit. It runs code inside your Revit session, so review scripts before running them | GPL-3.0 | Python | 2026-12-28 |
| [Dynamo](https://github.com/DynamoDS/Dynamo) | Open-source graphical programming for computational design and automation, best known as Revit's visual scripting tool | Most useful alongside Revit, which is commercial. Packages vary widely in quality | Apache-2.0 | HTML | 2026-12-28 |
| [RevitLookup](https://github.com/lookup-foundation/RevitLookup) | Interactive Revit database explorer: inspect elements, parameters and the API objects behind them | A developer's inspection tool for Revit, which is commercial | MIT | C# | 2026-12-28 |
| [Speckle Server](https://github.com/specklesystems/speckle-server) | The Speckle platform's server, frontend and 3D viewer: versioned exchange of geometry and data between AEC tools | Self-hosting is possible but the hosted service is the main path; licence shows as custom, so read it | custom | TypeScript | 2026-12-20 |
| [rhino3dm](https://github.com/mcneel/rhino3dm) | Libraries based on OpenNURBS to read and write Rhino (.3dm) files without Rhino, in Python, JavaScript and .NET | Read and write geometry, but no Rhino commands: calculations still need Rhino or Rhino.Compute | MIT | C# | 2026-12-27 |
| [Dynamo for Revit](https://github.com/DynamoDS/DynamoRevit) | The Dynamo libraries and nodes that connect Dynamo to Revit | Needs Revit, which is commercial software | Apache-2.0 | C# | 2026-12-27 |
| [Speckle Sharp](https://github.com/specklesystems/speckle-sharp) *(archived)* | The earlier .NET SDK and connectors for Revit, Rhino, Grasshopper, Dynamo, ETABS and AutoCAD | The connectors have moved to newer repositories: use this one for history, not new work | Apache-2.0 | C# | 2025-07-11 |
| [Rhino.Compute](https://github.com/mcneel/compute.rhino3d) | A REST geometry server built on RhinoCommon and headless Rhino, for running Grasshopper definitions as a service | Needs a Rhino licence on the server | custom | C# | 2026-12-12 |
| [COMPAS](https://github.com/compas-dev/compas) | Python framework for computational research in architecture, engineering and digital fabrication, with integrations for Rhino, Grasshopper and Blender | Research-grade and developer-oriented; pairs with COMPAS extensions for specific topics | MIT | Python | 2026-12-28 |
| [Rhino.Inside.Revit](https://github.com/mcneel/rhino.inside-revit) | Runs Rhino and Grasshopper inside Revit, with two-way geometry and parameter exchange | Needs both Rhino and Revit licences | MIT | C# | 2026-12-22 |
| [Ladybug](https://github.com/ladybug-tools/ladybug) | Core Ladybug Tools library for weather data analysis and environmental visualisation, the base of the Grasshopper and Python environmental plugins | AGPL-3.0: read what that means for software you distribute | AGPL-3.0 | Python | 2026-12-23 |
| [specklepy](https://github.com/specklesystems/specklepy) | Speckle's Python SDK for sending, receiving and automating model data | Needs a Speckle server and account | Apache-2.0 | Python | 2026-12-28 |
| [Ladybug Tools for Grasshopper](https://github.com/ladybug-tools/lbt-grasshopper) | The collection of Ladybug Tools plugins (Ladybug, Honeybee, Dragonfly) for Grasshopper | Needs Rhino and Grasshopper. AGPL-3.0 | AGPL-3.0 | Python | 2026-12-28 |

### Viewers and web 3D

Libraries for showing models and point clouds in a browser. A viewer is not a BIM tool: check what data it keeps from the model.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [three.js](https://github.com/mrdoob/three.js) | The JavaScript 3D library underneath most browser-based AEC viewers | A general graphics library: no BIM semantics of its own | MIT | JavaScript | 2026-12-28 |
| [CesiumJS](https://github.com/CesiumGS/cesium) | An open-source JavaScript library for 3D globes and maps, with 3D Tiles for streaming large models | Many streaming features are tied to Cesium ion's hosted services | Apache-2.0 | JavaScript | 2026-12-25 |
| [model-viewer](https://github.com/google/model-viewer) | A web component for displaying 3D models and AR on the web, from glTF and GLB | Good for sharing a model, not for working in one | Apache-2.0 | TypeScript | 2026-12-23 |
| [Potree](https://github.com/potree/potree) | A WebGL viewer for very large point clouds | Needs data converted with PotreeConverter first. Check the licence terms for your use | custom | JavaScript | 2026-11-20 |
| [Online 3D Viewer](https://github.com/kovacsv/Online3DViewer) | A viewer and embeddable library that opens many 3D formats in the browser, including OBJ, STEP, IFC and more | Not a BIM viewer: properties and classification are limited | MIT | JavaScript | 2026-06-24 |
| [iTwin.js](https://github.com/iTwin/itwinjs-core) | Bentley's open-source libraries for building web apps on infrastructure digital twins and large models | Designed around Bentley's iModel format and services, so the free parts only go so far | MIT | TypeScript | 2026-12-28 |
| [3D Tiles tools](https://github.com/CesiumGS/3d-tiles-tools) | Command-line tools for processing, validating and converting 3D Tiles | Developer tooling; the format has its own learning curve | Apache-2.0 | TypeScript | 2026-12-22 |
| [mago-3d-tiler](https://github.com/Gaia3D/mago-3d-tiler) | A Java 3D Tiles generator that converts models and IFC to 3D Tiles for streaming | Java toolchain; output quality depends on the source model | MPL-2.0 | Java | 2026-12-16 |
| [Bim Viewer (thingraph)](https://github.com/thingraph/bim-viewer) | A WebGL BIM viewer built on three.js and Vue that opens glTF, IFC, OBJ and more | A single-maintainer project: check its issue activity before building on it | MIT | JavaScript | 2026-02-05 |
| [cityjson-threejs-loader](https://github.com/cityjson/cityjson-threejs-loader) *(no commits in 12+ months)* | Loads CityJSON city models into three.js scenes | Small project aimed at city-scale data rather than building interiors | Apache-2.0 | JavaScript | 2025-07-29 |

### File formats and interoperability

Libraries for moving geometry between formats. DWG is a closed format, so support for it is reverse-engineered: always test your own files.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Open Asset Importer (assimp)](https://github.com/assimp/assimp) | A library that loads dozens of 3D file formats into one data structure | Import focused; IFC support through it is limited | custom | C++ | 2026-12-25 |
| [glTF](https://github.com/KhronosGroup/glTF) | The Khronos specification for efficient delivery of 3D assets, the common format for web viewers | A delivery format: it does not carry BIM data on its own | custom | HTML | 2026-12-22 |
| [OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) | Universal Scene Description: Pixar's scene format and tooling, increasingly used for digital twins and AEC interchange | A large and complex API. AEC schema support is still evolving | custom | C++ | 2026-12-24 |
| [trimesh](https://github.com/mikedh/trimesh) | Python library for loading and processing triangular meshes: load, repair, section, voxelise and export | Mesh-based: no parametric or BIM semantics | MIT | Python | 2026-12-22 |
| [meshio](https://github.com/nschloe/meshio) *(no commits in 12+ months)* | Input and output for many mesh formats, used in simulation and scientific meshing | Mesh data only, not CAD solids | MIT | Python | 2024-07-23 |
| [LibreDWG](https://github.com/LibreDWG/libredwg) | Free C library to read and write DWG files, with converters to DXF and other formats | GPL-3.0. DWG is a closed format, so support is reverse-engineered: verify on your own files | GPL-3.0 | C | 2026-12-28 |
| [ezdxf](https://github.com/mozman/ezdxf) | Python interface to DXF: read, write and modify drawings, with good documentation | DXF only. DWG needs a separate converter | MIT | Python | 2026-12-28 |
| [ifcJSON](https://github.com/buildingsmart-community/ifcJSON) *(no commits in 12+ months)* | A JSON representation of IFC, with schema and conversion code, from the buildingSMART community | A community specification, not an ISO standard | MIT | Python | 2024-04-08 |
| [realdwg-web](https://github.com/mlightcad/realdwg-web) | A JavaScript implementation for reading DWG and DXF in the browser | A young reimplementation: check fidelity on your drawings | MIT | TypeScript | 2026-12-28 |

### GIS, site and cities

Site, terrain and city-scale data around a building.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [QGIS](https://github.com/qgis/QGIS) | The open-source desktop GIS: map, analyse and process geographic data with plugins for terrain, cadastre and more | Large; for site analysis rather than building design | GPL-2.0 | C++ | 2026-12-28 |
| [GDAL](https://github.com/OSGeo/gdal) | Translator library for raster and vector geospatial formats, behind most GIS tools | A foundation library: usually used through QGIS or Python | custom | C++ | 2026-12-28 |
| [PROJ](https://github.com/OSGeo/PROJ) | Coordinate transformation and cartographic projection library | Getting coordinate systems right is the user's job: wrong CRS is the usual cause of misplaced models | custom | C++ | 2026-12-28 |
| [3DCityDB](https://github.com/3dcitydb/3dcitydb) | The 3D City Database: an open-source database schema and tools for storing and querying CityGML city models | Needs a PostgreSQL stack and some GIS know-how | Apache-2.0 | PLpgSQL | 2026-12-28 |
| [cjio](https://github.com/cityjson/cjio) *(no commits in 12+ months)* | Python command-line tool to process and manipulate CityJSON files | A command-line tool | MIT | Python | 2025-05-09 |
| [CityJSON specs](https://github.com/cityjson/specs) | Specifications for CityJSON, a JSON encoding of 3D city models | A specification (CC0), not software. Tools such as cjio implement it | CC0-1.0 | Bikeshed | 2026-05-12 |

### Energy, daylight and fire simulation

Engines and front ends for energy, daylight, airflow and fire. They are specialist tools: results need someone who can interpret them.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [OpenFOAM](https://github.com/OpenFOAM/OpenFOAM-dev) | The open-source CFD toolbox: airflow, ventilation and wind simulation | Steep learning curve and meshing effort; GPL | custom | C++ | 2026-12-24 |
| [EnergyPlus](https://github.com/NatLabRockies/EnergyPlus) | The US Department of Energy's whole-building energy simulation engine | Text-file driven and exacting; most people use it through OpenStudio, DesignBuilder or Honeybee. The repository now sits under the NatLabRockies organisation (formerly NREL) | custom | C++ | 2026-12-24 |
| [Fire Dynamics Simulator](https://github.com/firemodels/fds) | NIST's fire-driven fluid flow simulation (smoke, heat and fire spread) in buildings | Specialist and computationally heavy; results need an experienced fire engineer to interpret | custom | Fortran | 2026-12-28 |
| [OpenStudio](https://github.com/NatLabRockies/OpenStudio) | Cross-platform tools to model whole-building energy use, with an SDK, app and SketchUp-style tools that drive EnergyPlus | Licence shows as custom: read it. Now under the NatLabRockies organisation (formerly NREL) | custom | C++ | 2026-12-24 |
| [City Energy Analyst](https://github.com/architecture-building-systems/CityEnergyAnalyst) | Open-source urban building energy modelling: energy demand, solar potential and district system design | A research tool with a considerable data setup | MIT | Python | 2026-12-28 |
| [Radiance](https://github.com/LBNL-ETA/Radiance) | A validated lighting simulation tool for daylight and electric lighting | Command-line tool with a steep learning curve; the licence is not shown by the API, so read the repository's licence file | none declared | Shell | 2026-12-28 |
| [eppy](https://github.com/santoshphilip/eppy) | Python scripting for EnergyPlus input files: edit models and run simulations from code | Python-only wrapper; check it supports your EnergyPlus version | MIT | Python | 2026-08-26 |
| [Honeybee Energy](https://github.com/ladybug-tools/honeybee-energy) | Honeybee extension for energy simulation with EnergyPlus and OpenStudio | Needs EnergyPlus and OpenStudio installed. AGPL-3.0 | AGPL-3.0 | Python | 2026-12-23 |
| [Twin4Build](https://github.com/JBjoernskov/Twin4Build) | Dynamic simulation of buildings with differentiable, data-driven models, built for digital twin work | A research-style project with a small community | MIT | Python | 2026-12-15 |
| [Honeybee](https://github.com/ladybug-tools/honeybee-core) | Core library for describing detailed building models for energy and daylight simulation | Part of the Ladybug Tools stack. AGPL-3.0 | AGPL-3.0 | Python | 2026-12-23 |
| [Honeybee Radiance](https://github.com/ladybug-tools/honeybee-radiance) | Honeybee extension for daylight and lighting simulation with Radiance | Needs Radiance installed. AGPL-3.0 | AGPL-3.0 | Python | 2026-12-23 |
| [Dragonfly](https://github.com/ladybug-tools/dragonfly-core) | Core library for urban and district-scale building energy modelling in the Ladybug Tools family | Part of the Ladybug Tools family. AGPL-3.0 | AGPL-3.0 | Python | 2026-12-23 |

### Structural and engineering analysis

Finite element and section analysis. A professional engineer still has to verify results; none of this is code-checking software unless it says so.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [FEniCSx (DOLFINx)](https://github.com/FEniCS/dolfinx) | The current FEniCS environment for solving partial differential equations by finite elements | A research-oriented PDE framework: capable, but not structural-engineering-specific | LGPL-3.0 | C++ | 2026-12-28 |
| [OpenSees](https://github.com/OpenSees/OpenSees) | The Open System for Earthquake Engineering Simulation: nonlinear structural analysis | A research-grade framework. Licence shows as custom: read it before commercial use | custom | C++ | 2026-12-26 |
| [PyNite](https://github.com/JWock82/Pynite) | A 3D structural finite element library for Python: frames, plates and load combinations | A good tool for learning and checks. A professional engineer still has to verify results, and it is not code-checking software | MIT | Python | 2026-12-25 |
| [sectionproperties](https://github.com/robbievanleeuwen/section-properties) | Analyses arbitrary cross-sections by finite elements: areas, inertias, torsion and stress | Section analysis only. Needs the right units and meshing care | MIT | Python | 2026-12-28 |
| [anaStruct](https://github.com/anastruct/anaStruct) | 2D structural analysis in Python: beams, trusses and frames | 2D only; for teaching and quick checks | LGPL-3.0 | Python | 2026-12-22 |
| [XC](https://github.com/xcfem/xc) | Finite element analysis package for civil engineering structures, with code-check modules | GPL, a specialist tool with a modest community | GPL-3.0 | C++ | 2026-12-27 |
| [OpenSeesPy](https://github.com/zhuminjie/OpenSeesPy) | Python interface to OpenSees, with documentation and pip packages | Wraps the same research engine; check the licence note for your use | custom | C++ | 2026-12-09 |
| [concreteproperties](https://github.com/robbievanleeuwen/concrete-properties) | Calculates section properties and moment-curvature for reinforced concrete sections | Same author as sectionproperties; check design-code assumptions yourself | MIT | Python | 2026-09-17 |
| [Awatif](https://github.com/madil4/awatif) | An open-source harness for agentic structural engineering: a Claude Code and Codex plugin that models, solves and reports 3D frames, with deterministic model checks and a reviewer agent | An engineer reviews and signs everything: it is a workflow aid, not a substitute for engineering judgement. Licence shows as custom | custom | TypeScript | 2026-12-19 |
| [CalculiX](https://www.calculix.de) | A free finite element program for structural and thermal analysis | Source hosted on its own site rather than GitHub, GPL, with an Abaqus-style input format | n/a | n/a | n/a |
| [Code_Aster](https://www.code-aster.org) | EDF's open-source finite element solver for structural and thermo-mechanical analysis | Very capable and very heavy; documentation and community lean French | n/a | n/a | n/a |
| [Gmsh](https://gmsh.info) | A 3D finite element mesh generator with a built-in CAD engine and post-processor | Meshing only: pair it with a solver. GPL | n/a | n/a | n/a |

### Point clouds, scans and reality capture

Processing scans and photos into point clouds, meshes and splats. A scan is a record of a surface, not a BIM model.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [3D Gaussian Splatting (reference)](https://github.com/graphdeco-inria/gaussian-splatting) *(no commits in 12+ months)* | The original reference implementation of 3D Gaussian Splatting for real-time radiance field rendering | Non-commercial research licence: read it before using it in a product | custom | Python | 2025-10-17 |
| [Open3D](https://github.com/isl-org/Open3D) | Library for 3D data processing: point clouds, meshes, registration and reconstruction, in Python and C++ | A general 3D library: scan-to-BIM semantics are up to you | custom | C++ | 2026-12-20 |
| [COLMAP](https://github.com/colmap/colmap) | Structure-from-Motion and Multi-View Stereo: build 3D reconstructions from photos | Needs a good photo set and compute; licence shows as custom, so read it | custom | C++ | 2026-12-28 |
| [Meshroom](https://github.com/alicevision/Meshroom) | Node-based photogrammetry software built on AliceVision | Needs an NVIDIA GPU for some stages; licence shows as custom, so read it | custom | Python | 2026-12-25 |
| [nerfstudio](https://github.com/nerfstudio-project/nerfstudio) *(no commits in 12+ months)* | A collaboration-friendly framework for neural radiance fields and related methods | Research code that needs a GPU | Apache-2.0 | Python | 2025-07-29 |
| [PCL (Point Cloud Library)](https://github.com/PointCloudLibrary/pcl) | A C++ library for 2D and 3D point cloud processing | A large C++ API; Open3D is gentler for Python users | custom | C++ | 2026-12-27 |
| [SuperSplat](https://github.com/playcanvas/supersplat) | A 3D Gaussian splat editor in the browser: clean, crop and publish splat scenes | An editor for splats, which are visual records, not measurable BIM models | MIT | TypeScript | 2026-12-07 |
| [gsplat](https://github.com/nerfstudio-project/gsplat) | CUDA-accelerated rasterisation for Gaussian splatting | Needs an NVIDIA GPU. A library for researchers and developers | Apache-2.0 | Python | 2026-12-03 |
| [CloudCompare](https://github.com/CloudCompare/CloudCompare) | 3D point cloud and mesh processing: registration, cleaning, comparison and measurement | A desktop tool that rewards training; large clouds need a strong machine | custom | C++ | 2026-12-27 |
| [OpenMVS](https://github.com/cdcseacave/openMVS) | Dense reconstruction, mesh and texture generation from Structure-from-Motion output | AGPL-3.0, and typically used after COLMAP or OpenMVG | AGPL-3.0 | C++ | 2026-12-27 |
| [OpenSplat](https://github.com/WebODM/OpenSplat) | Production-grade 3D Gaussian splatting with CPU and GPU support | AGPL-3.0. Splats are not CAD or BIM geometry; scan-to-BIM still needs modelling on top | AGPL-3.0 | C++ | 2026-11-23 |
| [PDAL](https://github.com/PDAL/PDAL) | Point Data Abstraction Library, 'GDAL for point clouds': translate, filter and process lidar and scan data | Pipeline-based command line; no GUI | custom | C++ | 2026-12-25 |
| [PotreeConverter](https://github.com/potree/PotreeConverter) | Creates multi-resolution point cloud data for the Potree web viewer | Command-line preprocessing step; large clouds take time and disk | BSD-2-Clause | JavaScript | 2026-12-22 |

### AI assistants and MCP servers for CAD and BIM

Servers that let an AI assistant drive CAD, Blender or IFC tools. Most can change an open document or run code inside it, so work on a copy. For Revit, Archicad, Tekla and construction platforms see our sibling list.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Blender MCP](https://github.com/ahujasid/mcp-for-blender) | A community plugin and MCP server that lets an LLM (Claude, Cursor and others) control Blender: create and modify objects, materials, scenes and screenshots | Can execute arbitrary Python inside Blender, so save first and run it on files you can lose. Not affiliated with the Blender Foundation. Renamed from blender-mcp, so older links redirect | GPL-3.0 | Python | 2026-12-21 |
| [BlenderGPT](https://github.com/gd3kr/BlenderGPT) *(no commits in 12+ months)* | Control Blender in plain English through OpenAI's models | It targets OpenAI's API, and tools like it break when APIs change | MIT | Python | 2024-06-05 |
| [FreeCAD MCP (neka-nat)](https://github.com/neka-nat/freecad-mcp) | MCP server that lets an AI client create, edit and inspect FreeCAD documents | Runs actions in a live FreeCAD session: work on a copy and review changes | MIT | Python | 2026-12-24 |
| [RhinoMCP](https://github.com/jingcheng-chen/rhinomcp) | Connects Rhino 3D to an AI agent through the Model Context Protocol | Needs Rhino. It can create and modify geometry in an open document | MIT | Python | 2026-12-26 |
| [AutoCAD LT MCP (puran-water)](https://github.com/puran-water/autocad-mcp) | MCP server for AutoCAD LT with freehand AutoLISP execution and process-drawing helpers | Runs AutoLISP in your drawing: understand what it executes before connecting it to important files | MIT | Python | 2026-12-19 |
| [AutoCAD MCP (U-C4N)](https://github.com/U-C4N/Autocad-MCP) | MCP server for AI agents to draw in AutoCAD, with 240 or more tools by its own count | Needs AutoCAD. It acts on live drawings, so work on a copy. Tool counts are the author's own | MIT | Python | 2026-12-22 |
| [FreeCAD AI](https://github.com/ghbalf/freecad-ai) | An AI assistant workbench inside FreeCAD that generates 3D models from natural language | Inside FreeCAD rather than outside it. Check which model providers it calls and what it sends | LGPL-2.1 | Python | 2026-12-27 |
| [SketchUp MCP](https://github.com/mhyrr/sketchup-mcp) | Model Context Protocol server for SketchUp: manipulate components, materials and scenes, and evaluate Ruby | No licence is declared, so you may read the code but not assume you can reuse it. It can run Ruby in SketchUp | none declared | Ruby | 2026-04-25 |
| [agentcad](https://github.com/jdilla1277/agentcad) | CAD CLI and MCP server for AI agents: writes build123d (or CadQuery) scripts, exports STEP, renders PNGs, and reports geometric metrics, validation and diffs | Runs locally with no signup. Its own effectiveness posts are benchmarks by the author, so treat them as claims to test | Apache-2.0 | Python | 2026-12-27 |
| [build123d MCP](https://github.com/pzfreo/build123d-mcp) | MCP server that helps AI write better build123d CAD code, with execution and inspection tools | Code-CAD only; generated geometry still needs a person to check dimensions | Apache-2.0 | Python | 2026-12-28 |
| [blender-mcp-bridge](https://github.com/seehiong/blender-mcp-bridge) | MCP bridge for automating Blender with AI across modelling, sculpting and more, with 93 tools by its own count | Tool count is the author's own. A small community, so check it against your Blender version | MIT | Python | 2026-09-13 |
| [Cordyceps](https://github.com/brookstalley/cordyceps) | A Grasshopper MCP bridge that lets Claude take control of Grasshopper | A personal project with a small following; Grasshopper definitions can have side effects | MIT | C# | 2026-12-24 |
| [Grasshopper MCP (GH_mcp_server)](https://github.com/veoery/GH_mcp_server) *(no commits in 12+ months)* | An MCP server that lets an LLM interact with Rhino and Grasshopper | Check it works with your Rhino version | MIT | Python | 2025-10-05 |
| [FreeCAD-MCP (proximile)](https://github.com/proximile/FreeCAD-MCP) | A second FreeCAD MCP server, integrating FreeCAD with AI assistants | Small project; compare it with the more established neka-nat server | MIT | Python | 2026-01-26 |
| [MCP4IFC](https://github.com/Show2Instruct/mcp4ifc) | Research framework in which an LLM creates, edits and queries IFC through MCP, using IfcOpenShell and the Bonsai add-on in Blender | Early research code with no declared licence. Published alongside an academic paper | none declared | HTML | 2026-02-03 |
| [Awesome construction MCP servers](https://github.com/constructelligence-lab/awesome-construction-mcp-servers) | Our sibling list of MCP servers for Revit, Archicad, Tekla, AutoCAD, Civil 3D, Navisworks, Procore and more, with the same licence and activity checks | Maintained by us. It covers the construction software side; this list covers CAD, Blender and open BIM | CC-BY-4.0 | Python | 2026-12-21 |
| [keystone-aec-mcp](https://github.com/constructelligence-lab/keystone-aec-mcp) | Offline MCP server that reads IFC, DXF, Excel and PDF files, with RFI, submittal, spec revision, pay application and takeoff checks that cite page or cell | Maintained by us; checks were tested on generated sample files, so verify results against the source | Apache-2.0 | Python | 2026-12-28 |

### Text-to-CAD and generative CAD

Turning a description into a CAD model, mostly through code (CadQuery, build123d, OpenSCAD). Almost all of it is about mechanical parts; buildings are harder.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [text-to-cad](https://github.com/earthtojake/text-to-cad) | An agent plugin and CLI for designing physical products with AI: write the CAD, view it and export STEP and STL | Aimed at mechanical products rather than buildings. It installs with a curl-to-shell script: read it first | MIT | Python | 2026-12-24 |
| [Amagine3D](https://github.com/amagine-ai/Amagine3D) | Turns hardware requirements into editable 3D designs | Hardware-product focused; check which model APIs it calls | Apache-2.0 | Python | 2026-10-22 |
| [CADAM](https://github.com/Adam-CAD/CADAM) | Open-source text-to-CAD web app: natural language and images to parametric OpenSCAD models with sliders, exported as STL, SCAD or DXF | GPL-3.0. A hosted version exists, so check what the self-hosted build sends to model providers | GPL-3.0 | TypeScript | 2026-12-22 |
| [Multi-Agent CAD (MAC)](https://github.com/Pan-Chera/Multi-Agent-CAD) | A decoupled multi-agent framework for text-to-CAD generation using build123d | Research code; results depend on the model you plug in | MIT | Python | 2026-11-04 |
| [DeepCAD](https://github.com/rundiwu/DeepCAD) *(no commits in 12+ months)* | ICCV 2021: a deep generative network for computer-aided design models, with a dataset of CAD sequences | The foundation of much text-to-CAD research, but about mechanical parts | MIT | Python | 2024-04-12 |
| [SOMA](https://github.com/Kai-Jungsthoefel/SOMA) | A desktop app for designing parametric 3D models in CadQuery together with a coding assistant | GPL-3.0 and early stage | GPL-3.0 | TypeScript | 2026-12-18 |
| [Text2CAD](https://github.com/SadilKhan/Text2CAD) *(no commits in 12+ months)* | NeurIPS 2024 Spotlight: generating sequential CAD designs from beginner-friendly text prompts | Research code with a custom licence: read it. The dataset and weights have their own terms | custom | Python | 2025-05-15 |
| [BrepGen](https://github.com/samxuxiang/BrepGen) *(no commits in 12+ months)* | SIGGRAPH 2024: a diffusion model that generates boundary-representation (B-rep) CAD solids | Research code with a custom licence | custom | Python | 2024-09-13 |
| [BlenderLLM](https://github.com/FreedomIntelligence/BlenderLLM) *(no commits in 12+ months)* | A language model specialised for generating CAD scripts for Blender | Older than current general-purpose models, so compare it with them | Apache-2.0 | Python | 2024-12-23 |
| [CAD-Recode](https://github.com/filaPro/cad-recode) *(no commits in 12+ months)* | ICCV 2025: reverse-engineering CAD code from point clouds with a language model | Research code with a non-standard licence | custom | Jupyter Notebook | 2025-11-16 |
| [cadrille](https://github.com/col14m/cadrille) | Multi-modal CAD reconstruction with online reinforcement learning | Research code: read its licence and hardware needs | Apache-2.0 | Python | 2026-09-01 |
| [Text-to-CadQuery](https://github.com/Text-to-CadQuery/Text-to-CadQuery) | Code and data for fine-tuning language models to write CadQuery from text, extending Text2CAD | No licence is declared. Its headline accuracy figures come from the authors' own paper | none declared | Python | 2026-11-28 |

### AI for buildings: text-to-BIM, floor plans and design

Research and early tools that generate or recognise building layouts and models. Treat outputs as sketches that a person has to check.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [FloorplanTransformation](https://github.com/art-programmer/FloorplanTransformation) *(no commits in 12+ months)* | Raster-to-Vector: revisiting floor plan transformation, which turns a floor plan image into vector structure | A 2017 research project: the code may need updating for current Python and TensorFlow | MIT | Lua | 2022-06-21 |
| [FloorplanToBlender3d](https://github.com/grebtsew/FloorplanToBlender3d) *(no commits in 12+ months)* | Creates 3D rooms in Blender from floor plan images | GPL-3.0. Results from real drawings need cleaning | GPL-3.0 | Python | 2024-10-09 |
| [blueprint-js](https://github.com/aalavandhaann/blueprint-js) | A JavaScript (ES6) floor plan and room designer based on furnishup/blueprint3d | A UI starting point for a planner, not an AI model | MIT | JavaScript | 2026-11-11 |
| [ArchLang](https://github.com/ChanMeng666/archlang) | Floor plans as code: an MIT-licensed DSL that compiles .arch files to SVG, DXF and PDF with linting and geometry validation, designed to be written by LLMs and diffed | A young project. A drawing tool, not BIM, and it is the language's own validation that checks the plans | MIT | TypeScript | 2026-12-28 |
| [Arcada](https://github.com/mehanix/arcada) | React and pixi.js interior design software and floor plan creator | A small project with no BIM semantics | Apache-2.0 | TypeScript | 2026-10-14 |
| [RoomFormer](https://github.com/ywyue/RoomFormer) *(no commits in 12+ months)* | CVPR 2023: single-stage floor plan reconstruction from point clouds and images using two-level queries | Research code; training needs a GPU and its datasets | MIT | Python | 2025-04-02 |
| [HouseGAN](https://github.com/ennauata/housegan) *(no commits in 12+ months)* | House-GAN: relational generative adversarial networks for graph-constrained house layout generation | Research-paper code with a custom licence; layouts are schematic | custom | Python | 2024-03-28 |
| [HouseGAN++](https://github.com/ennauata/houseganpp) *(no commits in 12+ months)* | House-GAN++: generative adversarial layout refinement for floor plans | Research code with a custom licence | custom | Python | 2024-03-28 |
| [OpenHouse 3D](https://github.com/yunfanye/openhouse-3d) | Turns real-estate listing photos into a 3D house model and a walkthrough | Photo-derived models are indicative only, not measured. Check the image terms of the listings you feed it | MIT | Python | 2026-09-26 |
| [Text2BIM](https://github.com/dcy0577/Text2BIM) *(no commits in 12+ months)* | Implementation of Text2BIM: a multi-agent LLM framework that turns text into building models by calling BIM tool APIs, with rule-based model checking in a correction loop | Research code whose paper integrated it with Vectorworks, which is commercial software | MIT | Python | 2025-06-06 |
| [harnessbim](https://github.com/ReverseZoom2151/harnessbim) | A text-to-IFC agent harness that aims to use only open tools and open-weight models | Five stars and a personal repository: its own README says the open-weight path is not yet shown at frontier quality | Apache-2.0 | Python | 2026-07-14 |

### AI image and 3D tools for architecture

Diffusion and segmentation tools used in architectural visualisation. Output is pictures, not geometry, and every model brings its own licence.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Stable Diffusion web UI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | The popular web interface for Stable Diffusion, with img2img, inpainting and extensions | AGPL-3.0 and extension quality varies. Model licences are separate | AGPL-3.0 | Python | 2026-03-02 |
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | A modular, node-based diffusion model GUI and API, widely used for archviz render workflows | GPL-3.0. The models you load carry their own licences. Check them before commercial use | GPL-3.0 | Python | 2026-12-28 |
| [Segment Anything](https://github.com/facebookresearch/segment-anything) *(no commits in 12+ months)* | Meta's promptable segmentation model, used for masking elements in drawings, renders and photos | A command-line tool: see SAM 2 for the newer version | Apache-2.0 | Jupyter Notebook | 2024-09-18 |
| [ControlNet](https://github.com/lllyasviel/ControlNet) *(no commits in 12+ months)* | Adds spatial control (edges, depth, line drawings) to diffusion models, the technique behind sketch-to-render workflows | Most users reach it through the web UI or ComfyUI. Output is an image, not geometry | Apache-2.0 | Python | 2024-02-25 |
| [Stability generative-models](https://github.com/Stability-AI/generative-models) *(no commits in 12+ months)* | Reference code for Stability AI's generative models, including image and video diffusion | Model weights are under their own, sometimes non-commercial, licences | MIT | Python | 2025-12-16 |
| [SAM 2](https://github.com/facebookresearch/sam2) | Segment Anything for images and video | Needs a GPU for comfortable speed; segmentation does not know what a wall or a door is | Apache-2.0 | Jupyter Notebook | 2026-05-30 |
| [sd-webui-controlnet](https://github.com/Mikubill/sd-webui-controlnet) *(no commits in 12+ months)* | ControlNet extension for the Stable Diffusion web UI | GPL-3.0, and an extension that depends on the web UI it plugs into | GPL-3.0 | Python | 2024-08-12 |
| [Dream Textures](https://github.com/carson-katri/dream-textures) | Stable Diffusion built into Blender for generating textures and images | GPL-3.0. Needs a capable GPU for local use | GPL-3.0 | Python | 2026-09-17 |
| [BlenderProc](https://github.com/DLR-RM/BlenderProc) | A procedural Blender pipeline for photorealistic training images, used to create synthetic data for vision models | A research tool aimed at machine-learning datasets, not archviz | GPL-3.0 | Python | 2026-01-20 |
| [ZoeDepth](https://github.com/isl-org/ZoeDepth) *(archived)* | Metric depth estimation from a single image | Depth from one photo is an estimate: do not take dimensions from it | MIT | Jupyter Notebook | 2025-05-05 |
| [AI Render](https://github.com/benrugg/AI-Render) | Stable Diffusion inside Blender: turn viewport renders into stylised images | Sends your scene to a service or a local server depending on setup: check which | MIT | Python | 2025-12-28 |
| [Awesome AI archviz](https://github.com/QuantGeekDev/awesome-ai-archviz) | A curated list of open-source and source-available AI tools for architectural visualisation | A list, so each tool in it needs its own checking | CC0-1.0 | unknown | 2026-12-01 |

### Datasets and benchmarks

Data for training and testing floor plan, CAD and IFC tools. Each has its own terms: read them before you train or ship anything.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Fusion 360 Gallery](https://github.com/AutodeskAILab/Fusion360GalleryDataset) *(no commits in 12+ months)* | Data, tools and documentation of the Fusion 360 Gallery dataset of CAD designs | Custom licence. Mechanical parts rather than buildings | custom | Jupyter Notebook | 2022-04-23 |
| [Structured3D](https://github.com/bertjiazheng/Structured3D) *(no commits in 12+ months)* | ECCV 2020: a large photo-realistic dataset with structured 3D annotations of rooms and buildings | Synthetic interiors. Check the dataset's terms of use | MIT | Python | 2025-02-24 |
| [CubiCasa5k](https://github.com/CubiCasa/CubiCasa5k) | A floor plan image dataset of 5,000 samples annotated in more than 80 object categories, for recognition and multi-task analysis | Licence shows as custom: check it before commercial use. Limited diversity of plans, and aimed at recognition, not generation | custom | Jupyter Notebook | 2026-11-08 |
| [SketchGraphs](https://github.com/PrincetonLIPS/SketchGraphs) *(no commits in 12+ months)* | A dataset of 15 million CAD sketches with geometric constraint graphs | Mechanical sketches | MIT | Python | 2021-08-01 |
| [IFC test and sample files (buildingSMART)](https://github.com/buildingSMART/Certification-datasets) | Sample files of various formats and schema versions, used for software certification | Custom licence. Useful for testing IFC import, but not representative of messy real projects | custom | unknown | 2026-11-18 |
| [BRepNet](https://github.com/AutodeskAILab/BRepNet) *(no commits in 12+ months)* | A topological message-passing network for solid models | Research code with a custom licence | custom | Python | 2023-04-04 |
| [UV-Net](https://github.com/AutodeskAILab/UV-Net) *(no commits in 12+ months)* | Code for UV-Net: learning from boundary representations (B-rep) of CAD solids | Research code on mechanical B-rep solids, not buildings | MIT | Python | 2023-01-31 |
| [Modified Swiss Dwellings (MSD)](https://github.com/caspervanengelenburg/msd) *(no commits in 12+ months)* | ECCV 2024: a benchmark dataset for floor plan generation of building complexes, aimed at floor plan auto-completion | The repository has no declared licence, and the data is hosted separately, so check its terms | none declared | Jupyter Notebook | 2025-08-27 |
| [Community sample test files](https://github.com/buildingsmart-community/Community-Sample-Test-Files) | Community-created example files of IFC, BCF, IDS and more | No licence is declared, so check each file's terms before redistributing | none declared | Python | 2026-12-15 |

### Drawings, PDFs and takeoff

Working with drawings as documents: markup, measuring, quantities and conversion to data.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [OpenConstructionERP](https://github.com/datadrivenconstruction/OpenConstructionERP) | Open-source construction ERP with BOQ, PDF/CAD/BIM takeoff and AI cost matching | AGPL-3.0. Its cost data and scope claims are the project's own: test it on a real estimate | AGPL-3.0 | TypeScript | 2026-12-28 |
| [Open PDF Studio](https://github.com/OpenAEC-Foundation/open-pdf-studio) | Free, open-source PDF editor for drawings: markup, measuring to scale, quantities, floor plans, review, revision compare and CAD import, on desktop, Android and the web | LGPL-3.0. A markup and measuring tool; check its scale handling on your sheets | LGPL-3.0 | JavaScript | 2026-12-28 |
| [cad2data (DDC converters)](https://github.com/datadrivenconstruction/cad2data-Revit-IFC-DWG) | Converters from RVT, IFC and DWG files to open structured data (GLB, IFC4, JSONL, Excel and more) that run locally without CAD licences | Distributed as prebuilt converters, and the licence shows as custom, so read what you are running. Not affiliated with Autodesk | custom | Python | 2026-12-28 |
| [DDC skills for AI agents in construction](https://github.com/datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction) | A collection of 221 AI agent skills for construction tasks such as BIM analysis, cost estimation and scheduling, by its own count | A volume claim by the author; review any skill before an agent runs it on your project data | MIT | Python | 2026-12-28 |
| [Open Takeoff](https://github.com/constructelligence-lab/sheetmeasure) | Browser PDF takeoff: set the scale, measure lengths, areas and counts, export quantities, with an MCP server for Claude Code | Maintained by us. Measures what you click; it does not read drawings by itself | MIT | JavaScript | 2026-12-18 |

### Related lists, standards and communities

Other lists, the standards everything depends on, and the communities where this software is discussed.

| Project | What it is | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Curated Code CAD](https://github.com/Irev-Dev/curated-code-cad) *(no commits in 12+ months)* | A list of the various code-CAD projects out there | The last commit is from 2024, so newer tools are missing | MIT | Python | 2024-01-01 |
| [Awesome CAD](https://github.com/mlightcad/awesome-cad) | A curated list of valuable open-source CAD software, libraries and resources | Focused on CAD software and libraries rather than BIM | MIT | unknown | 2026-12-19 |
| [Awesome BIM (mitevpi)](https://github.com/mitevpi/awesome-bim) *(no commits in 12+ months)* | A curated collection of useful BIM resources, with Revit and Forge material | An older list with Revit and Forge material, partly out of date | MIT | unknown | 2019-12-12 |
| [Awesome build123d](https://github.com/phillipthelen/awesome-build123d) | A curated list of build123d code and resources | Specific to build123d | CC0-1.0 | unknown | 2026-12-07 |
| [Awesome AECO](https://github.com/awesome-aeco/Awesome-AECO) | Curated open-source tools for architecture, engineering, construction and operations | A broad list covering BIM, CAD, GIS and construction | CC0-1.0 | Python | 2026-12-28 |
| [Awesome BIM (SikongSphere)](https://github.com/SikongSphere/awesome-bim) *(no commits in 12+ months)* | A BIM list covering IFC specifications, software, IFC tools and libraries | A BIM-focused list | Apache-2.0 | unknown | 2023-08-15 |
| [buildingSMART standards](https://www.buildingsmart.org/standards/) | The home of IFC, IDS, BCF and bSDD, the open standards this whole ecosystem relies on | The official standards pages, a good place to start; the standards documents are long | n/a | n/a | n/a |
| [CityJSON](https://www.cityjson.org) | The home of CityJSON, a JSON encoding for 3D city models | Specification and tooling pages | n/a | n/a | n/a |
| [IFC 4.3 documentation](https://ifc43-docs.standards.buildingsmart.org/) | The official online documentation of IFC 4.3, an ISO standard that adds roads, rail and other infrastructure | A reference to look things up in, not a tutorial | n/a | n/a | n/a |
| [IfcOpenShell documentation](https://docs.ifcopenshell.org) | Documentation and tutorials for IfcOpenShell and its Python API | Large; start with the quickstart | n/a | n/a | n/a |
| [OSArch](https://osarch.org) | The Open Source Architecture community: forum, wiki and news on Bonsai, FreeCAD, Blender and openBIM | A community of volunteers with strong opinions; read threads critically | n/a | n/a | n/a |
| [That Open Company](https://thatopen.com) | The company and community behind That Open Engine's open-source BIM libraries | Commercial services sit beside the open-source work | n/a | n/a | n/a |
| [The Open Source Construction directory](https://opensource.construction) | A directory of open-source projects for construction, architecture and engineering, including Bonsai | A directory, so each project still needs checking | n/a | n/a | n/a |
<!-- end:index -->

## What is not here

- **Commercial products** (Revit, ArchiCAD, Rhino, SketchUp, Vectorworks) unless an open-source piece around them matters, such as Dynamo, pyRevit or an MCP server.
- **Download-spam repositories.** GitHub is full of repositories named "grasshopper-3d for Windows" or "nemetschek-allplan" with hundreds of stars that exist to redirect to downloads. They are not listed, and you should not run what they ship.
- **Generic AI tools** that are not aimed at building, CAD or engineering work.
- **Anything we could not verify.** A repository that no longer answers moves to a visible "Not verifiable right now" list instead of quietly disappearing.

## How this list is built

Candidates were found by searching GitHub topics (`ifc`, `bim`, `freecad`, `cadquery`, `build123d`, `text-to-cad`, `blender-addon`, `speckle`, `structural-engineering` and others), reading existing lists, and following papers' code links. We read each project's README before listing it.

`sources/projects.csv` holds the editorial part: name, address, category, a plain description and a caveat. `scripts/refresh.py` reads each repository through the API, requests each plain link, writes `index/projects.json` and regenerates the table between the markers above. `scripts/validate.py` fails the build on a hand-edited table, a duplicate, a missing caveat, marketing language, or a renamed repository. A weekly GitHub Action runs both.

## Related lists

- [Awesome construction MCP servers](https://github.com/constructelligence-lab/awesome-construction-mcp-servers): MCP servers for Revit, Archicad, Tekla, AutoCAD, Civil 3D, Procore and more.
- [Awesome construction takeoff and estimating AI](https://github.com/constructelligence-lab/awesome-construction-takeoff-and-estimating-ai): open-source takeoff, estimating and bill of quantities projects.
- [Open source construction tools](https://github.com/constructelligence-lab/open-source-construction-tools): the broader construction list.
- [Awesome AECO](https://github.com/awesome-aeco/Awesome-AECO), [Awesome CAD](https://github.com/mlightcad/awesome-cad) and [Awesome AI archviz](https://github.com/QuantGeekDev/awesome-ai-archviz): other people's lists, listed in the index above.

## Contributing

Suggest a project with the [new entry form](../../issues/new?template=suggest_project.md) or send a pull request that adds one row to `sources/projects.csv`. Give a plain description and an honest caveat, and say if you work on it. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Cite

See [CITATION.cff](CITATION.cff). The list is by [Constructelligence](https://constructelligence.co), a construction intelligence company.

## Licence

The list is [CC BY 4.0](LICENSE). Every listed project keeps its own licence and belongs to its authors; see [NOTICE.md](NOTICE.md).
