# epublication

Simple package for generating a publication in EPUB3 format file.

The `Publication` instance content is provided by adding `Section`
instances. Named CSS stylesheets are added to the `Publication`
instance for use by the `Section` instances.

A `Section` instance has a non-empty title. The initialization
argument `content` must be either an `minixml.Element` instance
(optionally with children) or a string which is parsed into an
`minixml.Element` instance. The stylesheets to use for a `Section`
instance is set by the initialization argument `styles` which is a
blank-delimited list of the stylesheet names.

A `Section` instance may contain subsections, which are added by
`add_section`. Content can be added using `append`.

The table of contents is generated automatically if the initialization
argument `toc` is True.

This code was written using the minimal EPUB3 example in
https://github.com/thansen0/sample-epub-minimal as guiding light.

# Software

The code depends on the minixml package https://pypi.org/project/minixml/

This code has been lovingly hand-crafted. No AI tools were used in its development.


# License

[MIT](https://raw.githubusercontent.com/pekrau/epublication/refs/heads/main/LICENSE)

# To do

- 'add_image'

# Installation

```
pip install epublication
```

# Usage

# API

