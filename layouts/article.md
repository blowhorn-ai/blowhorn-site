{{ define "_partials/inline/markdown/article.md" -}}
# {{ .Title }}

{{ .Params.summary }}

{{ .RawContent }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/article.md") -}}
