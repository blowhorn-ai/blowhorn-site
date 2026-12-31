{{ define "_partials/inline/markdown/default-list.md" -}}
# {{ .Title }}
{{ with .Params.description }}
> {{ . }}
{{- end }}

{{ if .RawContent }}{{ .RenderShortcodes }}{{ else }}{{ .Params.description }}{{ end }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/default-list.md") -}}
