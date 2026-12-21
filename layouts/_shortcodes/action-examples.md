{{- $platform := .Get "platform" | default (.Get 0) -}}
{{- $action := .Get "action" -}}
{{- $reg := partialCached "registry.html" . "registry" -}}
{{- $want := cond (ne $action nil) (slice $action) slice -}}
{{- if not $action -}}
  {{- with index $reg.byId $platform }}{{ $want = .actionIds }}{{ end -}}
{{- end -}}
{{- range $want }}
{{- $id := . -}}
{{- $resolved := index $reg.vocab $id -}}
{{- $ex := false -}}
{{- range hugo.Data.action_examples.examples -}}
  {{- if and (eq .platform $platform) (eq .action $id) }}{{ $ex = . }}{{ end -}}
{{- end }}
### {{ $resolved.name }}

{{- with $ex.surfaces.cli }}
{{- if eq .status "available" }}

```bash
{{ .command }}
```
{{ with .notes }}{{ . }}{{ end }}
{{- else }}

{{ .notes | default "Not in the CLI yet." }}
{{- end }}
{{- end }}
{{ end -}}
