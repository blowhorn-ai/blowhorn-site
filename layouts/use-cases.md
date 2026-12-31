{{ define "_partials/inline/markdown/use-cases.md" -}}
{{- partial "cast-index-md.md" (dict "page" . "kind" "use-case") -}}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/use-cases.md") -}}
