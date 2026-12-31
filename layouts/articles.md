{{ define "_partials/inline/markdown/articles.md" -}}
# {{ .Title }}

{{ .Description }}

{{ range .Pages.ByDate.Reverse }}
- [{{ .Title }}]({{ .Permalink }}) - {{ .Params.summary }}
{{ end }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/articles.md") -}}
