{{ define "_partials/inline/markdown/solutions.md" -}}
{{- partial "cast-index-md.md" (dict "page" . "groups" (partial "solution-groups.html" .)) -}}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/solutions.md") -}}
