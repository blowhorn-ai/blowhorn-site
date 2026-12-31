{{ define "_partials/inline/markdown/video-category.md" -}}
# {{ .Title }}

> {{ .Description }}

{{- range .RegularPages.ByDate.Reverse }}
- [{{ .Title }}]({{ .Permalink }}) - {{ .Description }}{{ with .Params.duration }} ({{ . }}){{ end }}
{{- end }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/video-category.md") -}}
