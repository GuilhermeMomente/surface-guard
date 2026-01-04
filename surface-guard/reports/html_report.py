
def html_report(path,data):
    with open(path,"w") as f:
        f.write("<h1>Backend Surface Scanner v0.1</h1>")
        for fd in data["findings"]:
            f.write(f"<p><b>{fd['severity']}</b> ({fd['score']}): {fd['title']} - {fd['detail']}</p>")
