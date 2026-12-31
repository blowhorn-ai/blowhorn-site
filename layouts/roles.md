{{ define "_partials/inline/markdown/roles.md" -}}
{{- partial "cast-index-md.md" (dict "page" . "kind" "role") -}}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/roles.md") -}}
