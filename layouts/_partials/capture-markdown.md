{{- /* Render the named inline partial, then record that Markdown: the full LLM
     export reads it after all page outputs finish rendering. Do not switch to
     templates.Inner: Hugo compiles its block as HTML and escapes the output.
     Usage: partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/x.md") */ -}}
{{- $markdown := partial .body .page -}}
{{- .page.Store.Set "llmsMarkdown" $markdown -}}
{{- $markdown -}}
