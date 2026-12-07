#!/usr/bin/env python3
# Split sitemap.xml into per-brand child sitemaps and replace it with a sitemap index.
import os, re, sys, collections

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
BASE = "https://servicetc.github.io"
CAP = 400

def write(path, s):
    with open(os.path.join(OUT, path), "w", encoding="utf-8") as f:
        f.write(s)

def main():
    path = os.path.join(OUT, "sitemap.xml")
    data = open(path, encoding="utf-8").read()
    urls = re.findall(r"<loc>([^<]+)</loc>", data)
    if not urls:
        print("no urls in sitemap.xml, aborting")
        return
    groups = collections.OrderedDict()
    for u in urls:
        p = u.replace(BASE + "/", "", 1)
        seg = p.split("/")[0] if p else ""
        if seg == "" or seg.endswith(".html"):
            seg = "root"
        groups.setdefault(seg, []).append(u)
    children = []
    for g, us in groups.items():
        chunks = [us[i:i + CAP] for i in range(0, len(us), CAP)]
        for n, ch in enumerate(chunks, 1):
            name = "sitemap-%s.xml" % g if len(chunks) == 1 else "sitemap-%s-%d.xml" % (g, n)
            body = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                    + "".join("<url><loc>%s</loc></url>\n" % x for x in ch)
                    + "</urlset>\n")
            write(name, body)
            children.append(name)
    idx = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join("<sitemap><loc>%s/%s</loc></sitemap>\n" % (BASE, n) for n in children)
           + "</sitemapindex>\n")
    write("sitemap.xml", idx)
    print(len(children), "child sitemaps,", len(urls), "urls")

main()
