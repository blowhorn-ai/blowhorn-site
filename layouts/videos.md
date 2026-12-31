{{ define "_partials/inline/markdown/videos.md" -}}
# {{ .Title }}

> {{ .Params.lead }}

{{- range .Sections.ByWeight }}

## {{ .Title }}
{{- range .RegularPages.ByDate.Reverse }}
- [{{ .Title }}]({{ .Permalink }}) - {{ .Description }}{{ with .Params.duration }} ({{ . }}){{ end }}
{{- end }}
{{- end }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/videos.md") -}}
