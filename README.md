# epublication

Simple package for generating a publication in EPUB3 format file.

The `Publication` instance contains metadata, named CSS stylesheets
and content in the form of instances of `Section`.

The table of contents is generated automatically for a `Publication`
instance if the initialization argument `toc` is True.

A `Section` instance must have a non-empty title, which will be shown
in the table of contents, and is by default displayed at the top of
the content.

The XHTML content of a `Section` can be added by the initialization
argument `conten t`, which must be either an `minixml.Element`
instance (usually having children) or a string which is parsed into an
`minixml.Element` instance. More content can be added by the `append`
method.

The stylesheet(s) to use for a `Section` instance is set by the
initialization argument `styles`. This is a blank-delimited list of
the stylesheet names added to the `Publication` instance.

A `Section` instance may contain subsections, which are added by
`add_section`.

This code was written using the minimal EPUB3 example in
https://github.com/thansen0/sample-epub-minimal as a guide.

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

The `minixml` will be installed automatically since it is a requirement.

# Usage

```
import epublication
import minixml

publication = epublication.Publication(
    "Example document",
    "some_id",
    creators=["Per Kraulis"],
    language="en",
)

# Add content in the form of pre-made XHTML.
chapter1 = epublication.Section(
    "Chapter 1",
    content="""<p>Add some text in the form of <code>XHTML</code> code.</p>"""
)
publication.add_section(chapter1)

# Create `minixml.Element` tree explicitly and append to the section content.
ol = minixml.Element("ol")
ol.create("li").append("The first item.")
ol.create("li").append("The second item.")
ol.create("li").create("strong").append("The very important third item.")
chapter1.append(ol)

chapter2 = epublication.Section(
    "Chapter 2",
    content="""<p>The second chapter text.</p>"""
)
publication.add_section(chapter2)

# Add a subsection to chapter 2.
section = epublication.Section(
    "A subsection of chapter 2",
    add_title=False,        # Do not automatically add the title.
    content="""<h2>Use this title</h2><p>The text for the subsection.</p>"""
)
chapter2.add_section(section)

publication.write("example.epub")
```

The produced `example.epub` file can be found at the
[GitHub repository](https://github.com/pekrau/epublication).

# API

The `epublication` namespace contains the features most client software will need:

* [Publication](#publication-objects) (class)
* [Section](#section-objects) (class)

These are automatically imported into `epublication` from `epublication.publication`
and `epublication.section`, which modules in most cases will not have to be
imported directly by client software.

The following was generated using **pydoc-markdown**
https://github.com/NiklasRosenstein/pydoc-markdown

<a id="epublication"></a>

# epublication

Simple package for generating a publication in EPUB3 format file.

<a id="epublication.utils"></a>

# epublication.utils

Various utility functions.

<a id="epublication.utils.safe"></a>

#### safe

```python
def safe(s)
```

Make string safe: convert to ASCII and replace non-safe characters with '-'.

<a id="epublication.section"></a>

# epublication.section

Class Section; a chapter or subsection in a Publication instance.

<a id="epublication.section.Section"></a>

## Section Objects

```python
class Section()
```

Section in Publication; XHTML code container.

<a id="epublication.section.Section.__init__"></a>

#### \_\_init\_\_

```python
def __init__(title, add_title=1, name=None, content=None, styles=True)
```

- `title` must be unique in the publication.
- `name` if provided, must be safe, e.g. contain only ASCII letters, digits,
   underscore and dash.
- `add_title` if non-zero, 'title' is added in an 'h' element as
   the first element in the XHTML 'body' element, where the value
   determines the `h` level.
- `styles` if True, then all styles defined for the `Publication` instance are used.
   If a string (whitespace delimited), then use only those.

NOTE: The XHTML `body` element is automatically created.

<a id="epublication.section.Section.output"></a>

#### output

```python
def output()
```

Return the XHTML for this section.
The XHTML `html` and `head` elements are created, the styles added
and the pre-existing `body` element is appended.

<a id="epublication.section.Section.append"></a>

#### append

```python
def append(content)
```

Append `content` to the `body` element.

- `content` is either a str or an `minixml.Element` instance.
  If str, then it will be parsed using `minixml.parse`.
  It must *not* contain the `html`, `head` and `body` elements;
  those are created automatically and wrapped around the content.

<a id="epublication.section.Section.add_section"></a>

#### add\_section

```python
def add_section(section: Section)
```

Add a `Subsection` instance to this section.
The order of addition is significant for the table of contents.

<a id="epublication.section.Section.get_all_names"></a>

#### get\_all\_names

```python
def get_all_names()
```

Get all names for this section and its subsections, recursively.

<a id="epublication.section.Section.get_all_sections"></a>

#### get\_all\_sections

```python
def get_all_sections()
```

Get all subsections recursively as list of sections.

<a id="epublication.publication"></a>

# epublication.publication

Class Publication containing metadata and the sections to output as an EPUB3 file.

<a id="epublication.publication.Publication"></a>

## Publication Objects

```python
class Publication()
```

Publication class containing metadata, style sheets and sections with content.

<a id="epublication.publication.Publication.__init__"></a>

#### \_\_init\_\_

```python
def __init__(title: str,
             identifier: str,
             language: str = "sv",
             creators: list[str] = [],
             contributors: list[str] = [],
             type: None | str = None,
             source: None | str = None,
             description: None | str = None,
             subject: None | str = None,
             publisher: None | str = None,
             rights: None | str = None,
             date: None | str = None,
             toc: bool = True,
             basic_style: bool = True)
```

Dublin Core metadata items are denoted (DC).
- `title` is the title for the publication; required. (DC)
- `identifier` should be a unique identifier for the publication; required. (DC)
- `language` is an ISO 639 language code. (DC)
- `creators` is a list of creator names (e.g. authors). (DC)
- `contributors` is a list of contributor names. (DC)
- `type` is the type of the publication. (DC)
- `source` is the source of the publication. (DC)
- `description` is a brief description of the publication. (DC)
- `subject` contains a list of keywords for the publication. (DC)
- `publisher` is the publisher of the publication. (DC)
- `rights` is the rights affirmation for the publication. (DC)
- `date` is the date of publication. Must be an ISO date `YYYY-MM-DD`. (DC)
- `toc` indicates whether a table of contents (TOC) is to be output.
- `basic_style` if True includes a simple CSS stylesheet called 'basic'.

<a id="epublication.publication.Publication.add_style"></a>

#### add\_style

```python
def add_style(name: str, css: str)
```

Add the named style CSS code.

<a id="epublication.publication.Publication.add_basic_style"></a>

#### add\_basic\_style

```python
def add_basic_style()
```

Add a style CSS file named 'basic', for convenience.

<a id="epublication.publication.Publication.add_toc_style"></a>

#### add\_toc\_style

```python
def add_toc_style(name)
```

Set the explicit style for the TOC. Added to the current list, if any.

<a id="epublication.publication.Publication.add_section"></a>

#### add\_section

```python
def add_section(section)
```

Add a Section instance having name, title, styles and XHTML content.
The order of addition is significant for the TOC.

<a id="epublication.publication.Publication.get_all_names"></a>

#### get\_all\_names

```python
def get_all_names()
```

Get names for all sections and their subsections, recursively.

<a id="epublication.publication.Publication.get_all_sections"></a>

#### get\_all\_sections

```python
def get_all_sections()
```

Get a list of all sections, including subsections, recursively.

<a id="epublication.publication.Publication.get_container_xml"></a>

#### get\_container\_xml

```python
def get_container_xml()
```

Return XML content for the `container.xml` file to be part of the EPUB3 file.

<a id="epublication.publication.Publication.get_content_opf"></a>

#### get\_content\_opf

```python
def get_content_opf()
```

Return XML content for the `content.opf` file to be part of the EPUB3 file.

<a id="epublication.publication.Publication.get_toc_xhtml"></a>

#### get\_toc\_xhtml

```python
def get_toc_xhtml()
```

Return the XHTML content for the TOC.

<a id="epublication.publication.Publication.get_toc_section_li"></a>

#### get\_toc\_section\_li

```python
def get_toc_section_li(section)
```

Return the entry in the table of contents for this section, recursively.

<a id="epublication.publication.Publication.write"></a>

#### write

```python
def write(file_or_path)
```

Write the EPUB3 file.

