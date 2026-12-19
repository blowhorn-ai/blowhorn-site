{{ with partial "capture-markdown.md" . -}}
{{- partial "cast-index-md.md" (dict "page" . "groups" (partial "solution-groups.html" .)) -}}
{{ end -}}
