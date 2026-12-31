{{ define "_partials/inline/markdown/agent.md" -}}
# {{ .Title }}

> {{ .Params.lead }}

## How it works

{{ with .Params.steps }}{{ range $i, $st := . }}{{ add $i 1 }}. {{ $st.t }}: {{ $st.b }}
{{ end }}{{ else }}1. Install Blowhorn for Mac and the Blowhorn browser extension.
2. {{ .Params.wire_title }}: {{ .Params.wire_body }}
3. Say what you want. {{ .Params.tool }} turns it into blowhorn commands, and you approve what publishes.
{{ end }}
`{{ .Params.wire_file | default "" }}`

```{{ .Params.wire_lang | default "" }}
{{ .Params.wire_code | default "" }}
```
{{ with .Params.extra_file }}
`{{ . }}`

```{{ $.Params.extra_lang }}
{{ $.Params.extra_code }}
```
{{ end }}
{{- with .Params.prompts }}
## Try saying
{{ range . }}
- "{{ . }}"
{{- end }}
{{ end }}
## {{ .Params.commands_title | default "Commands" }}

```{{ .Params.commands_lang | default "bash" }}
{{ .Params.commands | default "" }}
```

## Where it pays off
{{ range .Params.uses }}
- **{{ .t }}**: {{ .b }}
{{- end }}

## What {{ cond (eq .File.ContentBaseName "cli") "the CLI" (.Params.who | default .Params.tool) }} can do on each platform
{{ range where (partialCached "registry.html" . "registry").platforms "status" "supported" }}
{{- $pl := . }}
### {{ $pl.name }}

{{ $pl.reach }}. [{{ $pl.name }} docs]({{ $pl.docs | absURL }})
{{ range $act := $pl.resolved }}
- **[{{ $act.name }}]({{ $pl.docs | absURL }}#{{ $act.slug }})**: {{ $act.description }}{{ with $act.limits }} Limits: {{ . }}{{ end }}
{{- end }}
{{ end }}
## Frequently Asked Questions {#questions}
{{ range .Params.faq }}
**{{ .q }}** {{ .a }}
{{ end }}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/agent.md") -}}
