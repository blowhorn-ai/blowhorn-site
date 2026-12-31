{{ define "_partials/inline/markdown/use-case.md" -}}
{{- $item := partial "role-data.html" (dict "page" . "kind" "use-case") -}}
{{- partial "cast-page-md.md" (dict "item" $item "kind" "use-case") -}}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/use-case.md") -}}
