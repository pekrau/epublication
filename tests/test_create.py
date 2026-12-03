"Test creating a publication."

import io
import zipfile

import pytest
import epublication
import minixml


def test_create():
    "Test functions are not supposed to return anything."
    create()

def create():
    "Create a publication and check contents of written file. Return the data."
    publication = epublication.Publication("Sample .epub Book", "isbn", language="en")
    publication.add_style(
        "template",
        """h1 {
  text-align: right;
}

h1, h2, h3, h4, h5 {
	color: #666;
	font-family: sans-serif;
	font-size: 2.2em;
}

p {
	color: #444;
	font-family: serif;
	font-size: 1.3em;
}

a {
	text-decoration: none;
	color: #1EAEDB;
}

li {
	list-style: upper-roman;
	color: #444;
	font-family: sans-serif;
	font-size: 1.2em;
	line-height: 1.4em;
}""",
    )
    publication.creators.append("Thomas Hansen")
    publication.creators.append("Per Kraulis")
    publication.contributors.append(f"epublication {epublication.__version__}")
    publication.description = "Testing a few chapters, a subsection, and a TOC."
    publication.add_section(
        epublication.Section(
            "Chapter 1",
            styles="template",
            content="""<p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. Morbi id lectus dictum, lobortis urna a, luctus libero. Integer ultricies nisi nec nisi gravida, sit amet tempor diam posuere. Morbi consequat libero fringilla pellentesque venenatis. Donec ut porta metus. Etiam condimentum cursus elit pulvinar gravida. Nulla consequat interdum leo sed tincidunt. Suspendisse potenti. Integer pretium cursus libero, eu ornare erat dictum eu. Cras ultrices mi vel odio tempus fringilla. Nulla tristique nisi nisl, id scelerisque risus gravida a. Proin neque tellus, efficitur eu dictum hendrerit, lacinia vel neque. Proin augue risus, maximus ac eros consectetur, finibus mattis metus. Donec ut dictum diam. Vestibulum tempor orci id ultrices lacinia. Praesent bibendum, mi vitae euismod condimentum, eros enim tincidunt odio, id semper erat nisl vitae nisi. Nunc convallis mi sit amet velit venenatis vestibulum ac at mauris.</p>

	<p>Duis vestibulum elit non tortor luctus ultrices. Nulla facilisi. Aliquam rhoncus, est at elementum semper, tortor risus pretium diam, eget condimentum ipsum felis eget sapien. Nullam elit urna, lacinia a metus luctus, varius ultrices lectus. In pellentesque erat sit amet magna fringilla, in luctus lectus accumsan. Nulla tincidunt dignissim eleifend. Duis lacinia risus facilisis lacus tempor, et facilisis est ornare. Quisque vel sem congue, varius eros in, consequat purus. Nulla sodales id dui ut fermentum. Vestibulum sed justo sed sapien placerat congue. Nam in bibendum purus.</p>

	<p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. In tincidunt, ex sed lobortis interdum, purus dui fermentum ex, non dictum ex quam eu nunc. Suspendisse potenti. Aenean ultricies commodo hendrerit. Etiam tristique sagittis tellus. Aliquam erat volutpat. Maecenas vitae tristique nulla. Sed vitae volutpat ex, et hendrerit ipsum. Nullam vehicula velit vitae vehicula maximus.</p>

	<p>Praesent ut nisi pellentesque, cursus nulla ac, vulputate leo. Fusce ultricies, magna cursus vestibulum viverra, erat eros maximus ex, id faucibus risus augue in sapien. Quisque tortor augue, pulvinar ac felis at, bibendum sollicitudin massa. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed mauris ipsum, sollicitudin facilisis velit non, tempus accumsan purus. Donec eget pharetra ipsum. Nullam vulputate malesuada ipsum sed mollis. Nulla porta elit nec egestas consequat. Fusce a purus viverra, ultrices sapien in, varius leo. Nam at tellus vel tortor pulvinar pulvinar sed sit amet ex. Quisque vestibulum placerat massa, ut porta eros blandit euismod. Nullam vitae nulla sed neque eleifend lobortis sed non lacus. Etiam vulputate mollis sapien sed ornare.</p>

	<p>Nullam eros diam, hendrerit vel nibh in, malesuada aliquet massa. Nam blandit egestas massa, sit amet efficitur erat luctus vel. In eu leo at nibh egestas venenatis vel nec eros. Nulla bibendum sapien vel velit iaculis, in feugiat risus vestibulum. Suspendisse placerat laoreet eros, et ullamcorper est ornare eu. Praesent imperdiet lacus vel vehicula accumsan. Donec fringilla odio velit. Cras tempus est in lacus eleifend, cursus pellentesque lorem vehicula. Ut metus turpis, posuere eget imperdiet eget, bibendum in tortor. Mauris id dolor tellus. Suspendisse at nisi tellus. Duis lectus arcu, pulvinar et pretium in, tincidunt facilisis nulla. Nulla ullamcorper aliquam ullamcorper. Nunc ultricies nibh vitae urna hendrerit varius.</p>""",
        ),
    )
    chapter2 = epublication.Section(
        "Chapter 2",
        styles="template",
        content="""<p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. Maecenas id ex urna. Quisque at fringilla ex. Aliquam erat volutpat. Nullam ac dignissim eros, sed iaculis dolor. Nullam sit amet libero convallis, porttitor nisl sed, pulvinar dolor. Vivamus ornare libero ipsum, eget interdum lorem viverra sed. Praesent sollicitudin viverra mauris ut gravida. Cras nec lorem id velit malesuada auctor. Pellentesque dignissim tortor vel tempus mattis. Integer sapien tortor, dignissim non purus eget, laoreet convallis dolor. Morbi vitae ante non tortor pharetra rutrum. Fusce pretium sapien nulla, sed pretium tortor ultrices sit amet.</p>

	<p>Morbi sed euismod est, ut sodales erat. In hac habitasse platea dictumst. Mauris ipsum diam, venenatis vitae turpis sit amet, blandit consectetur arcu. Aliquam non aliquet augue, in pharetra velit. Quisque dapibus bibendum lorem sed rutrum. Maecenas blandit sit amet lorem tempus viverra. Nulla commodo, orci sed eleifend efficitur, felis est dapibus felis, non mollis nibh tellus quis nunc. Curabitur vulputate velit orci. Duis laoreet erat augue. Maecenas nisi enim, congue vitae accumsan quis, tincidunt quis velit. Morbi vel leo ultricies, bibendum nibh at, posuere massa. Integer iaculis scelerisque elit.</p>

	<p>Cras id porttitor nulla, eget consequat dui. Praesent volutpat placerat lorem a semper. Nulla facilisi. Vestibulum at tincidunt velit, ac consectetur diam. Nunc non arcu eget orci bibendum fermentum sed eget sapien. Vivamus rutrum scelerisque consectetur. Mauris nec augue sed est dignissim sagittis. Praesent ac urna quis justo ornare convallis quis et justo. Proin nunc metus, malesuada a nibh sit amet, eleifend facilisis tortor.</p>

	<p>Curabitur at consequat lorem, sollicitudin consequat elit. Morbi tempor non justo non hendrerit. Donec sit amet consectetur odio. Mauris cursus elit a vestibulum rutrum. Aliquam varius sit amet nulla vel lobortis. Curabitur dictum arcu velit, id feugiat turpis blandit a. Mauris euismod urna ac metus fringilla, sit amet vestibulum neque sagittis. Aenean et luctus nibh. Suspendisse sit amet scelerisque lacus, eget rutrum augue. Sed finibus id dolor vitae tempor. Duis convallis sit amet lacus eu porttitor. Mauris tempus, mi ut porta faucibus, ex enim mattis ante, et efficitur ipsum lectus at diam. Nunc ut ullamcorper odio. Nunc varius pulvinar elit nec faucibus. Donec nec diam tempus, congue lorem vel, elementum justo. Mauris auctor enim non nisi finibus placerat.</p>

	<p>Fusce vel lobortis sem, id mollis dui. Fusce iaculis erat magna, quis dignissim sapien porttitor ultrices. Duis ornare ipsum neque, ut sodales nulla elementum vel. Ut quam nibh, laoreet in orci sit amet, tristique imperdiet arcu. Fusce vitae hendrerit metus, sit amet porta erat. Duis finibus egestas mauris, eu volutpat nisi tempus in. Sed porttitor leo massa, ut condimentum dui lacinia sed. Morbi varius, augue et dignissim venenatis, erat ligula luctus nibh, et vulputate quam arcu at quam. Praesent faucibus ex lorem, a volutpat quam varius eu. Fusce efficitur iaculis diam, non sagittis neque imperdiet volutpat. Ut in velit dignissim, malesuada nunc non, iaculis massa. In hac habitasse platea dictumst.</p>

	<p>In tincidunt urna in est dapibus, non gravida orci lobortis. Pellentesque quis sem nec felis dictum sollicitudin a in magna. Integer tristique placerat est ut congue. Maecenas tincidunt purus vel purus convallis, id molestie enim tincidunt. Curabitur lobortis ac sapien sed accumsan. Quisque dapibus lacus lacus, nec rhoncus mauris viverra at. Integer leo magna, porta at euismod vel, placerat at lorem. Cras consequat sapien et scelerisque faucibus. Integer ultrices fermentum lacus, sed posuere nisl lobortis efficitur. Morbi aliquet lorem ut ante consequat consectetur. Quisque vel velit sed nisi tristique placerat quis in massa.</p>

	<p>Cras in est sem. Aliquam feugiat odio lorem, vel tempor massa laoreet at. Fusce ac porttitor felis. Donec ultrices urna mi, vitae vulputate mi faucibus sed. Curabitur in dui diam. Class aptent taciti sociosqu ad litora torquent per conubia nostra, per inceptos himenaeos. Nam eu finibus elit. Aenean laoreet pharetra erat, sit amet fermentum erat interdum sodales. Vestibulum ut lectus condimentum, vestibulum mi non, venenatis nunc. Fusce elementum arcu leo, ac rhoncus neque eleifend a.</p>

	<p>Proin massa arcu, interdum quis nibh volutpat, mattis pharetra leo. Sed tempus elit ac nunc feugiat, vel pharetra lorem dapibus. Aenean gravida neque sed orci viverra sagittis. Nunc semper sed ipsum quis laoreet. Cras sodales lacinia ornare. Proin sed mauris tortor. Ut sagittis diam augue, nec porta ante vehicula id. Cras gravida magna sollicitudin felis consequat, gravida posuere diam pulvinar. Vestibulum aliquam justo luctus ultrices iaculis. Nam vel hendrerit libero.</p>

	<p>Integer tincidunt facilisis dapibus. Integer viverra porta risus, a sagittis nulla congue sit amet. Cras placerat pulvinar pharetra. Nam malesuada tempor odio at suscipit. Morbi est mauris, facilisis vel dolor in, tincidunt rutrum erat. Phasellus quis ex feugiat, pharetra nisi eu, dapibus lacus. Sed tempus a felis id rhoncus. Pellentesque vel pellentesque lacus. Ut ut consectetur diam. Maecenas vitae rutrum erat, quis porta massa. Proin in tellus at metus tempus condimentum. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam ac egestas est. Vivamus hendrerit tempor dui, eu vehicula elit. Quisque felis felis, faucibus sit amet ligula at, porta elementum metus. Suspendisse iaculis metus vitae enim tincidunt, quis fermentum leo cursus.</p>

	<p>Proin a lobortis justo. Morbi metus ante, tempor id augue sit amet, finibus luctus nibh. Sed efficitur vehicula posuere. Fusce rutrum placerat auctor. Vestibulum ut sollicitudin purus. Praesent ullamcorper ex nisi, vitae finibus risus congue eu. Fusce volutpat efficitur commodo. Fusce pulvinar lobortis sodales. Proin eget eros ac augue pulvinar efficitur. Mauris at condimentum mi. Sed sit amet mi vel tortor interdum cursus.</p>""",
    )
    publication.add_section(chapter2)
    chapter2.add_section(
        epublication.Section(
            "A subsection to chapter 2",
            add_title=False,
            styles="template",
            content="<h2>A different title</h2><p>Some more stuff.</p>",
        )
    )

    TITLE = "Copyright"
    CONTENT = """<p>You can create all sorts of pages that are not chapters as well, and simply give them different names.  As an idea you could use a page like this, and either list your name as the copyright or list it under another copyright, such as the <a href="https://en.wikipedia.org/wiki/GNU_General_Public_License">GNU License</a></p>
        <p>Original data from <a href="https://github.com/thansen0/sample-epub-minimal">https://github.com/thansen0/sample-epub-minimal</a></p>"""
    STYLENAME = "template"

    publication.add_section(
        epublication.Section(TITLE, styles=STYLENAME, content=CONTENT)
    )

    outfile = io.BytesIO()
    publication.write(outfile)
    outfile.flush()
    outfile.seek(0)
    data = outfile.read()

    infile = io.BytesIO(data)
    with zipfile.ZipFile(infile) as zip:
        names = zip.namelist()
        assert "mimetype" in names
        assert "META-INF/container.xml" in names
        assert "OEBPS/CSS/template.css" in names
        assert "OEBPS/content.opf" in names
        assert "OEBPS/toc.xhtml" in names
        assert f"OEBPS/{TITLE}.xhtml" in names
        zip_root = minixml.parse(zip.read(f"OEBPS/{TITLE}.xhtml").decode("utf-8"))
    
    # Create the document from scratch and compare roots.
    root = minixml.Element("html", xmlns="http://www.w3.org/1999/xhtml")
    root["xmlns:epub"] = "http://www.idpf.org/2007/ops"
    head = root.create("head")
    head.create("title").append(TITLE)
    head.create(
        "link", href=f"CSS/{STYLENAME}.css", rel="stylesheet", type="text/css"
    )
    body = root.create("body")
    body.create("h1").append(TITLE)
    for elem in minixml.parse(f"<tmp>{CONTENT}</tmp>").children:
        if isinstance(elem, minixml.Element):
            elem.free()
        body.append(elem)

    assert zip_root == root

    return data


if __name__ == "__main__":
    with open("minimal.epub", "bw") as outfile:
        outfile.write(create())
