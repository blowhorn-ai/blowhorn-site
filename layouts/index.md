{{ define "_partials/inline/markdown/index.md" -}}
# {{ .Title | default site.Title }}
{{ with site.Params.metadata.description | default site.Params.description }}
> {{ . }}
{{- end }}

{{ if .RawContent }}{{ .RenderShortcodes }}{{ else }}{{ site.Params.description }}{{ end }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/index.md") -}}
