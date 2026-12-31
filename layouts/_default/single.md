{{ define "_partials/inline/markdown/default-single.md" -}}
# {{ .Title }}
{{ with .Date }}
date: {{ .Format "2006-01-02" }}
{{- end }}
{{ with .Params.description }}
> {{ . }}
{{- end }}

{{ if .RawContent }}{{ .RenderShortcodes }}{{ else }}{{ .Summary | plainify }}{{ end }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/default-single.md") -}}
