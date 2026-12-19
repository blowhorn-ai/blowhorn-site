{{ with partial "capture-markdown.md" . -}}
# {{ .Title }}

{{ .Description }}

{{ range .Pages.ByDate.Reverse }}
- [{{ .Title }}]({{ .Permalink }}) - {{ .Params.summary }}
{{ end }}
{{ end -}}
