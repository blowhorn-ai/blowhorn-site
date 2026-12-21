{{- /* Markdown output of supported-actions: same data, as a list. */ -}}
{{- $key := .Get 0 -}}
{{- $p := index (partialCached "registry.html" . "registry").byId $key -}}
{{- if not $p }}{{ errorf "supported-actions: %q is not a registry platform" $key }}{{ end -}}
{{- range $p.resolved }}
- **[{{ .name }}]({{ printf "#%s" .slug }})**: {{ .description }}{{ with .limits }} Limits: {{ . }}{{ end }}
{{- end }}
{{- range $p.planned }}
- **{{ .name }}** (coming soon): {{ .description }}
{{- end }}
