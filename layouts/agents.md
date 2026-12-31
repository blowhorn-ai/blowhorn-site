{{ define "_partials/inline/markdown/agents.md" -}}
# {{ .Title }}

> {{ .Params.lead }}

{{ .Description }}
{{ range .Pages.ByWeight }}
- [{{ .Params.tool }}]({{ .Permalink }}): {{ .Params.hook }}
{{- end }}
{{ range .Params.pillars }}
- **{{ .t }}**: {{ .b }}
{{- end }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/agents.md") -}}
