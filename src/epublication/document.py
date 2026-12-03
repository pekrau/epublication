"""Defines the Document class containing metadata and the sections
to output as an EPUB3 file.
"""

import datetime as dt
import zipfile

import minixml

from .utils import safe


class Document:
    "Document class containing metadata, stylesheets and sections with content."

    def __init__(
        self,
        title: str,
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
        basic_style: bool = True,
    ):
        """Dublin Core metadata items are denoted (DC).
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
        """
        if not title:
            raise ValueError("'title' may not be empty")
        self.title = title
        if not identifier:
            raise ValueError("'identifier' may not be empty")
        self.identifier = identifier
        self.language = language
        self.creators = creators
        self.contributors = contributors
        self.type = type
        self.source = source
        self.description = description
        self.subject = subject
        self.publisher = publisher
        self.rights = rights
        self.date = date
        self.styles = {}  # Key: name, value: stylesheet (CSS code).
        if basic_style:
            self.add_basic_style()
        self.toc = toc
        # By default, use all styles used for TOC. Else style name(s).
        self.toc_style = True
        self.sections = {}  # Key: name, value: Section instance.

    def add_style(self, name: str, stylesheet: str):
        """Add the code for the named stylesheet (CSS code).
        Will overwrite any previously defined stylesheet with that name.
        """
        if not name:
            raise ValueError("'name' may not be empty")
        if name != safe(name):
            raise ValueError("'name' may not contain non-safe characters")
        self.styles[name] = stylesheet

    def add_basic_style(self):
        "Add a simple stylesheet named 'basic'; for convenience."
        self.add_style(
            "basic",
            """body {
  font-family: sans-serif;
  background-color: white;
}
blockquote {
  font-family: serif;
  margin: 2em;
  padding-left: 1em;
  border-left: 0.5em solid lightgray;
}
mark {
  font-family: monospace;
  background-color: white;
}
ol.toc {
  list-style-type: none;
}
li.toc {
  list-style-type: none;
}
""",
        )

    def set_toc_style(self, name: str):
        """Set the explicit style for the TOC.
        A string of white-space delimited stylesheet names.
        """
        for n in name.split():
            if n not in self.styles:
                raise ValueError(f"stylesheet '{n}' not defined in document")
        self.toc_style = name

    def add_section(self, section):
        """Add a Section instance having name, title, stylesheets and XHTML content.
        The order of addition is significant for the TOC.
        """
        assert section.document is None
        section_names = set(section.get_all_names())
        document_names = set(self.get_all_names())
        names = ", ".join(
            [f"'n'" for n in section_names.intersection(document_names)]
        )
        if names:
            raise ValueError(f"section name(s) {names} already in document")
        self.sections[section.name] = section
        section.document = self

    def get_all_names(self):
        "Get names for all sections and their subsections, recursively."
        result = []
        for section in self.sections.values():
            result.extend(section.get_all_names())
        return result

    def get_all_sections(self):
        "Get a list of all sections, including subsections, recursively."
        result = []
        for section in self.sections.values():
            result.append(section)
            result.extend(section.get_all_sections())
        return result

    def get_container_xml(self):
        "Return XML content for the `container.xml` file to be part of the EPUB3 file."
        root = minixml.Element(
            "container",
            version="1.0",
            xmlns="urn:oasis:names:tc:opendocument:xmlns:container",
        )
        rootfile = root.create("rootfiles").create("rootfile")
        rootfile["media-type"] = "application/oebps-package+xml"
        rootfile["full-path"] = "OEBPS/content.opf"
        return minixml.unparse(root)

    def get_content_opf(self):
        "Return XML content for the `content.opf` file to be part of the EPUB3 file."
        root = minixml.Element(
            "package", xmlns="http://www.idpf.org/2007/opf", version="3.0"
        )
        root["xmlns:dc"] = "http://purl.org/dc/elements/1.1/"
        root["unique-identifier"] = "identifier"
        metadata = root.create("metadata")
        metadata.create("dc:title", id="title").append(self.title)
        metadata.create("dc:identifier", id="identifier").append(self.identifier)
        metadata.create("dc:language").append(self.language)
        for pos, creator in enumerate(self.creators, start=1):
            metadata.create("dc:creator", id=f"creator{pos}").append(creator)
        for pos, contributor in enumerate(self.contributors, start=1):
            metadata.create("dc:contributor", id=f"contributor{pos}").append(
                contributor
            )
        if self.type:
            metadata.create("dc:type").append(self.type)
        if self.source:
            metadata.create("dc:source").append(self.source)
        if self.description:
            metadata.create("dc:description").append(self.description)
        if self.subject:
            metadata.create("dc:subject").append(self.subject)
        if self.publisher:
            metadata.create("dc:publisher").append(self.publisher)
        if self.rights:
            metadata.create("dc:rights").append(self.rights)
        if self.date:
            metadata.create("dc:date").append(self.date)
        metadata.create("meta", property="dcterms:modified").append(
            dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        )
        manifest = root.create("manifest")
        if self.toc:
            item = manifest.create("item", id="toc", href="toc.xhtml", properties="nav")
            item["media-type"] = "application/xhtml+xml"
        for name in self.styles:
            item = manifest.create("item", id=f"{name}_css", href=f"CSS/{name}.css")
            item["media-type"] = "text/css"
        for section in self.get_all_sections():
            item = manifest.create(
                "item", id=section.name, href=f"{section.name}.xhtml"
            )
            item["media-type"] = "application/xhtml+xml"

        spine = root.create("spine")
        if self.toc:
            spine.create("itemref", idref="toc")
        for section in self.get_all_sections():
            spine.create("itemref", idref=section.name)
        return minixml.unparse(root)

    def get_toc_xhtml(self):
        "Return the XHTML content for the TOC."
        assert self.toc
        root = minixml.Element("html", xmlns="http://www.w3.org/1999/xhtml")
        root["xmlns:epub"] = "http://www.idpf.org/2007/ops"
        head = root.create("head")
        head.create("title").append("Table Of Content")
        if self.toc_style is True:
            styles = list(self.styles.keys())
        elif isinstance(self.toc_style, str):
            styles = self.toc_style.split()
        else:
            styles = []
        for style in styles:
            if style not in self.styles:
                raise ValueError(
                    f"TOC stylesheet '{style}' is not present in document"
                )
            head.create(
                "link", href=f"CSS/{style}.css", rel="stylesheet", type="text/css"
            )
        nav = root.create("body").create("nav", id="toc")
        nav["epub:type"] = "toc"
        h1 = nav.create("h1")
        h1["class"] = "toc"  # XXX or frontmatter?
        h1.append("Table of contents")
        ol = nav.create("ol")
        ol["class"] = "toc"
        for section in self.sections.values():
            ol.append(self.get_toc_section_li(section))
        return minixml.unparse(root)

    def get_toc_section_li(self, section):
        "Return the entry in the table of contents for this section, recursively."
        li = minixml.Element("li")
        li["class"] = "toc"
        li.create("a", href=f"{section.name}.xhtml").append(section.title)
        if section.subsections:
            ol = li.create("ol")
            ol["class"] = "toc"
            for subsection in section.subsections.values():
                ol.append(self.get_toc_section_li(subsection))
        return li

    def write(self, file_or_path):
        "Write the EPUB3 file."
        with zipfile.ZipFile(
            file_or_path, mode="w", compression=zipfile.ZIP_DEFLATED, compresslevel=9
        ) as zip:
            zip.writestr(
                "mimetype",
                "application/epub+zip",
                compress_type=zipfile.ZIP_STORED,
                compresslevel=0,
            )
            zip.writestr("META-INF/", "")
            zip.writestr("META-INF/container.xml", self.get_container_xml())
            zip.writestr("OEBPS/", "")
            zip.writestr("OEBPS/CSS/", "")
            for name, content in self.styles.items():
                zip.writestr(f"OEBPS/CSS/{name}.css", content)
            zip.writestr("OEBPS/content.opf", self.get_content_opf())
            if self.toc:
                zip.writestr("OEBPS/toc.xhtml", self.get_toc_xhtml())
            for section in self.get_all_sections():
                zip.writestr(f"OEBPS/{section.name}.xhtml", section.output())
