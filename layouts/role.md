{{ define "_partials/inline/markdown/role.md" -}}
{{- $item := partial "role-data.html" (dict "page" . "kind" "role") -}}
{{- partial "cast-page-md.md" (dict "item" $item "kind" "role") -}}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/role.md") -}}
