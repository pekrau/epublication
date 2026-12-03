"Example code for README."

import pytest
import epublication
import minixml


def test_example():
    "Test functions are not supposed to return anything."
    example()

def example(write=False):
    "Create a publication. Return the data."

    # By default, a CSS stylesheet named 'basic' is defined.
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

    if write:
        publication.write("example.epub")


if __name__ == "__main__":
    example(True)
