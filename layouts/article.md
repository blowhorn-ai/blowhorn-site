{{ with partial "capture-markdown.md" . -}}
# {{ .Title }}

{{ .Params.summary }}

{{ .RawContent }}
{{ end -}}
