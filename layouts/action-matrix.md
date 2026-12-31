{{ define "_partials/inline/markdown/action-matrix.md" -}}
{{- $mx := partialCached "action-matrix.html" . "action-matrix" -}}
{{- $copy := $mx.copy -}}
{{- $counts := partial "platform-counts.html" . -}}
# {{ $copy.headline }}

> {{ $copy.lede }}

{{ printf $copy.tally $counts.activities $counts.platforms }}
{{ range $mx.groups }}
## {{ .name }}

{{ .summary }}
{{ range .actions }}
- **{{ .name }}**: {{ $links := slice }}{{ range where .cells "status" "supported" }}{{ $links = $links | append (printf "[%s](%s)" .platformName .href) }}{{ end }}{{ delimit $links ", " }}
{{- $soon := slice }}{{ range where .cells "status" "soon" }}{{ $soon = $soon | append .platformName }}{{ end }}{{ with $soon }}{{ if $links }}; {{ end }}{{ index $mx.labels "soon" }}: {{ delimit . ", " }}{{ end }}
{{- end }}
{{ end }}
[{{ $copy.docsCta }}]({{ $copy.docsPath }})
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/action-matrix.md") -}}
