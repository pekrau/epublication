"Defines the Section class; a chapter or subsection in a Document instance."

import minixml

from .utils import safe


class Section:
    "Section in Document; XHTML code container."

    def __init__(
        self,
        title: str,
        add_title: int = 1,
        name: None | str = None,
        content: None | str | minixml.Element = None,
        styles: bool | str = True,
    ):
        """- `title`: must be unique in the document.
        - `name`: if provided, must be safe, e.g. contain only ASCII letters, digits,
           underscore and dash.
        - `add_title`: if positive, `title` is added in an `h` element as
           the first element in the XHTML `body` element, where the value
           determines the `h` level.
        - `styles`: if True, then all styles defined for the `Document`
           instance are used. If a string, must contain white-space delimited
           stylesheet names to be used.

        NOTE: The XHTML `body` element is automatically created.
        """
        if not title:
            raise ValueError("Section title must be non-empty string")
        self.title = title
        if name and name != safe(name):
            raise ValueError("Section name must be safe, if given explicitly")
        self.name = name or safe(title)
        if isinstance(styles, str):
            self.styles = styles
        else:
            self.styles = styles
        self.body = minixml.Element("body")
        if add_title > 0:
            self.body.create(f"h{min(add_title, 6)}").append(self.title)
        if content:
            self.append(content)
        self.document = None
        self.subsections = {}

    def output(self):
        """Return the XHTML for this section.
        The XHTML `html` and `head` elements are created, the styles added
        and the pre-existing `body` element is appended.
        """
        root = minixml.Element("html", xmlns="http://www.w3.org/1999/xhtml")
        root["xmlns:epub"] = "http://www.idpf.org/2007/ops"
        head = root.create("head")
        head.create("title").append(self.title)
        styles = []
        if self.styles is True:
            if self.document:
                styles = list(self.document.styles.keys())
        elif isinstance(self.styles, str):
            styles = self.styles.split()
        for style in styles:
            if self.document and style not in self.document.styles:
                raise ValueError(
                    f"section style '{style}' is not present in Document"
                )
            head.create(
                "link", href=f"CSS/{style}.css", rel="stylesheet", type="text/css"
            )
        root.append(self.body)
        return minixml.unparse(root)

    def append(self, content: str | minixml.Element):
        """Append `content` to the `body` element.

        - `content` is either a str or an `minixml.Element` instance.
          If str, then it will be parsed using `minixml.parse`.
          It must *not* contain the `html`, `head` and `body` elements;
          those are created automatically and wrapped around the content.
        """
        if isinstance(content, str):
            for elem in minixml.parse(f"<tmp>{content}</tmp>").children:
                if isinstance(elem, minixml.Element):
                    elem.free()
                self.body.append(elem)
        elif isinstance(content, minixml.Element):
            self.body.append(content)
        else:
            raise ValueError(f"invalid content type: {type(content)}")

    def add_section(self, section: Section):
        """Add a `Subsection` instance to this section.
        The order of addition is significant for the table of contents.
        """
        if section.document:
            raise ValueError(
                f"subsection '{section}' is already part of '{document}'"
            )
        if self.document is None:
            if section.name in self.get_all_names():
                raise ValueError(
                    f"subsection name '{section.name}' is already in section"
                )
        else:
            if section.name in self.document.get_all_names():
                raise ValueError(
                    f"subsection name '{section.name}' is already in document"
                )
        self.subsections[section.name] = section
        section.document = self.document

    def get_all_names(self):
        "Get all names for this section and its subsections, recursively."
        result = [self.name]
        for subsection in self.subsections.values():
            result.extend(subsection.get_all_names())
        return result

    def get_all_sections(self):
        "Get all subsections recursively as list of sections."
        result = []
        for subsection in self.subsections.values():
            result.append(subsection)
            result.extend(subsection.get_all_sections())
        return result
