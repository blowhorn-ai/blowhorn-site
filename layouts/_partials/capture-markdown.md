{{- /* Record the same rendered Markdown that is written to index.md.
     The full LLM export reads it after all page outputs finish rendering. */ -}}
{{- $markdown := templates.Inner . -}}
{{- .Store.Set "llmsMarkdown" $markdown -}}
{{- $markdown -}}
