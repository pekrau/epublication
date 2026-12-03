# epublication

Simple package for generating an EPUB3 format file.

The `Document` instance contains metadata and named CSS stylesheets.
The content is added in the form of instances of `Section`.

The table of contents can be generated automatically for a `Document`.
It is based on the order of the added `Section` instances.

A `Section` instance must have a non-empty title. It will be shown
in the table of contents, and is by default displayed at the top of
the content.

The XHTML content of a `Section` can be set at creation, and/or
appended to the instance. It can be a string of pre-made XHTML code,
or an instance of `minixml.Element`.

By default, all stylesheets defined in the `Document` instance
will be used for the content in a `Section`. It is possible to
set exactly which to use.

A `Section` instance may contain subsections, which will also
be included in the table of contents.

# Software

The code depends on the `minixml` package https://pypi.org/project/minixml/

This code has been lovingly hand-crafted. No AI tools were used in its development.

This code was written using the minimal EPUB3 example in
https://github.com/thansen0/sample-epub-minimal as a guide.


# License

[MIT](https://raw.githubusercontent.com/pekrau/epublication/refs/heads/main/LICENSE)

# To do

- 'add_image'

# Installation

```
pip install epublication
```

The `minixml` package will also be installed since it is a requirement.

# Usage

```
import epublication
import minixml

# By default, a CSS stylesheet named 'basic' is defined.
document = epublication.Document(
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
document.add_section(chapter1)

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
document.add_section(chapter2)

# Add a subsection to chapter 2.
section = epublication.Section(
    "A subsection of chapter 2",
    add_title=False,        # Do not automatically add the title.
    content="""<h2>Use this title</h2><p>The text for the subsection.</p>"""
)
chapter2.add_section(section)

document.write("example.epub")
```

The produced `example.epub` file can be found at the
[GitHub repository](https://github.com/pekrau/epublication).

# API

The `epublication` namespace contains the features most client software will need:

* [Document](#document-objects) (class)
* [Section](#section-objects) (class)

These are automatically imported into `epublication` from `epublication.document`
and `epublication.section`, which modules in most cases will not have to be
imported directly by client software.

The following was generated using **pydoc-markdown**
https://github.com/NiklasRosenstein/pydoc-markdown

<a id="epublication"></a>

# epublication

Simple package for generating a EPUB3 format file.

<a id="epublication.utils"></a>

# epublication.utils

Various utility functions.

<a id="epublication.utils.safe"></a>

#### safe

```python
def safe(s)
```

Make string safe: convert to ASCII and replace non-safe characters with '-'.

<a id="epublication.document"></a>

# epublication.document

Defines the Document class containing metadata and the sections
to output as an EPUB3 file.

<a id="epublication.document.Document"></a>

## Document Objects

```python
class Document()
```

Document class containing metadata, stylesheets and sections with content.

<a id="epublication.document.Document.__init__"></a>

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
- `title`: the title for the document; required. (DC)
- `identifier`: should be a unique identifier for the document; required. (DC)
- `language`: an ISO 639 language code. (DC)
- `creators`: a list of creator names (e.g. authors). (DC)
- `contributors`: a list of contributor names. (DC)
- `type`: specifies the type of the document. (DC)
- `source`: the source of the document. (DC)
- `description`: a brief description of the document. (DC)
- `subject`: a list of keywords for the document. (DC)
- `publisher`: the publisher of the document. (DC)
- `rights`: the rights affirmation for the document. (DC)
- `date`: a date for the document. Must be an ISO date `YYYY-MM-DD`. (DC)
- `toc`: whether a table of contents (TOC) is to be output.
- `basic_style`: if True defines a simple CSS stylesheet named 'basic'.

<a id="epublication.document.Document.add_style"></a>

#### add\_style

```python
def add_style(name: str, stylesheet: str)
```

Add the code for the named stylesheet (CSS code).
Will overwrite any previously defined stylesheet with that name.

<a id="epublication.document.Document.add_basic_style"></a>

#### add\_basic\_style

```python
def add_basic_style()
```

Add a simple stylesheet named 'basic'; for convenience.

<a id="epublication.document.Document.set_toc_style"></a>

#### set\_toc\_style

```python
def set_toc_style(name: str)
```

Set the explicit style for the TOC.
A string of white-space delimited stylesheet names.

<a id="epublication.document.Document.add_section"></a>

#### add\_section

```python
def add_section(section)
```

Add a Section instance having name, title, stylesheets and XHTML content.
The order of addition is significant for the TOC.

<a id="epublication.document.Document.get_all_names"></a>

#### get\_all\_names

```python
def get_all_names()
```

Get names for all sections and their subsections, recursively.

<a id="epublication.document.Document.get_all_sections"></a>

#### get\_all\_sections

```python
def get_all_sections()
```

Get a list of all sections, including subsections, recursively.

<a id="epublication.document.Document.get_container_xml"></a>

#### get\_container\_xml

```python
def get_container_xml()
```

Return XML content for the `container.xml` file to be part of the EPUB3 file.

<a id="epublication.document.Document.get_content_opf"></a>

#### get\_content\_opf

```python
def get_content_opf()
```

Return XML content for the `content.opf` file to be part of the EPUB3 file.

<a id="epublication.document.Document.get_toc_xhtml"></a>

#### get\_toc\_xhtml

```python
def get_toc_xhtml()
```

Return the XHTML content for the TOC.

<a id="epublication.document.Document.get_toc_section_li"></a>

#### get\_toc\_section\_li

```python
def get_toc_section_li(section)
```

Return the entry in the table of contents for this section, recursively.

<a id="epublication.document.Document.write"></a>

#### write

```python
def write(file_or_path)
```

Write the EPUB3 file.

<a id="epublication.section"></a>

# epublication.section

Defines the Section class; a chapter or subsection in a Document instance.

<a id="epublication.section.Section"></a>

## Section Objects

```python
class Section()
```

Section in Document; XHTML code container.

<a id="epublication.section.Section.__init__"></a>

#### \_\_init\_\_

```python
def __init__(title: str,
             add_title: int = 1,
             name: None | str = None,
             content: None | str | minixml.Element = None,
             styles: bool | str = True)
```

- `title`: must be unique in the document.
- `name`: if provided, must be safe, e.g. contain only ASCII letters, digits,
   underscore and dash.
- `add_title`: if positive, `title` is added in an `h` element as
   the first element in the XHTML `body` element, where the value
   determines the `h` level.
- `styles`: if True, then all styles defined for the `Document`
   instance are used. If a string, must contain white-space delimited
   stylesheet names to be used.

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
def append(content: str | minixml.Element)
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

