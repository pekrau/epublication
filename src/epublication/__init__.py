"""Simple package for generating a publication in EPUB3 format file.

The Publication instance content is provided by adding Section
instances. Named CSS stylesheets are added to the Publication instance
for use by the Section instances.

A Section instance has a non-empty title which. The
initialization' argument 'content' must be either an minixml.Element
instance, or a string which is parsed into an minixml.Element
instance. The stylesheets to use for a Section instance is set by the
initialization argument 'styles' which is a blank-delimited list of
the stylesheet names.

A Section instance may contain subsections, which are added by
'add_section'.  Content can be added using 'append'.

The table of contents is generated automatically if the initialization
argument 'toc' is True.

Based on the minimal EPUB3 example in https://github.com/thansen0/sample-epub-minimal

TODO:
- 'add_image'
"""

__version__ = "0.5.0"

import minixml

from publication import Publication
from section import Section
