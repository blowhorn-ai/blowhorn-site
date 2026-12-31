{{ define "_partials/inline/markdown/legal.md" -}}
# {{ .Params.heading }}
{{ with .Params.notice }}
> {{ . }}
{{ end }}
> {{ .Params.lead }}

{{ .RenderShortcodes }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/legal.md") -}}
