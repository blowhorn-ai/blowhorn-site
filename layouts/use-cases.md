{{ with partial "capture-markdown.md" . -}}
{{- partial "cast-index-md.md" (dict "page" . "kind" "use-case") -}}
{{ end -}}
