set inputPath to POSIX file "/Users/liliang/Documents/New project 3/输出/任职总结融合稿/李楠任职以来工作总结及意见建议（上报融合稿）.docx"
tell application "Microsoft Word"
	activate
	open inputPath
	set pdfPath to "/Users/liliang/Documents/New project 3/输出/任职总结融合稿/word-export.pdf"
	set macroText to "ActiveDocument.ExportAsFixedFormat OutputFileName:=" & quote & pdfPath & quote & ", ExportFormat:=17"
	do Visual Basic macroText
	close active document saving no
end tell
