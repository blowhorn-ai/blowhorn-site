{{ define "_partials/inline/markdown/field-manual.md" -}}
# {{ .Params.heading | default .Title }}
{{ with .Params.notice }}
> {{ . }}
{{ end }}
> {{ .Params.lead }}
{{ if .Params.matrix }}{{ $fm := partial "field-matrix.html" . }}
| Platform |{{ range $fm.columns }} {{ .name }} |{{ end }}
| --- |{{ range $fm.columns }} --- |{{ end }}
{{ range $fm.rows }}| {{ .platform }} |{{ range .cells }} {{ .label }}{{ with .text }}: {{ . }}{{ end }}{{ range .refs }} [{{ . }}]{{ end }} |{{ end }}
{{ end }}
{{ range $grade := slice "safe" "care" "risky" }}- {{ $grade }}: {{ index $fm.grades $grade }}
{{ end }}{{ end }}
{{ .RenderShortcodes }}
{{ if .Params.matrix }}
## Notes and sources

{{ range (partial "field-matrix.html" .).notes }}{{ .number }}. {{ with .quote }}{{ . }} {{ end }}[{{ .title }}]({{ .url }})
{{ end }}{{ end }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/field-manual.md") -}}
