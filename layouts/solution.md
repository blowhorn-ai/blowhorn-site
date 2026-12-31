{{ define "_partials/inline/markdown/solution.md" -}}
{{- $item := partial "role-data.html" (dict "page" . "kind" "solution") -}}
{{- partial "cast-page-md.md" (dict "item" $item "kind" "solution") -}}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/solution.md") -}}
