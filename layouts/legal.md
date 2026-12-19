{{ with partial "capture-markdown.md" . -}}
# {{ .Params.heading }}
{{ with .Params.notice }}
> {{ . }}
{{ end }}
> {{ .Params.lead }}

{{ .RenderShortcodes }}
{{ end -}}
