{{ define "_partials/inline/markdown/docs-rest-apis.md" -}}
{{- $api := partial "rest-apis/catalog.html" . -}}
{{- printf "# %s\n\n" .Title -}}
{{- with .Params.description }}{{ printf "> %s\n\n" . }}{{ end -}}
{{- printf "%s\n\n" .RenderShortcodes -}}
{{- printf "> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.\n\n" -}}
{{- printf "%d operations in %d resources.\n\n" (len $api.ops) (len $api.groups) -}}

{{- range $api.groups -}}
  {{- printf "## %s\n\n" .label -}}
  {{- with .text }}{{ printf "%s\n\n" . }}{{ end -}}
  {{- range .ops -}}
    {{- $op := .data -}}
    {{- printf "### %s %s\n\n" (upper .method) .path -}}
    {{- with index $op "summary" }}{{ printf "%s\n\n" . }}{{ end -}}
    {{- with index $op "description" }}{{ printf "%s\n\n" . }}{{ end -}}
    {{- if index $op "deprecated" }}{{ printf "**Deprecated.**\n\n" }}{{ end -}}

    {{- with partial "rest-apis/auth-summary.html" (dict "operation" $op "schemes" $api.schemes) -}}
      {{- printf "#### Authentication\n\n%s\n\n" . -}}
    {{- end -}}

    {{- with index $op "parameters" -}}
      {{- $params := . -}}
      {{- $locations := slice (dict "key" "path" "label" "Path parameters") (dict "key" "query" "label" "Query parameters") (dict "key" "header" "label" "Header parameters") (dict "key" "cookie" "label" "Cookie parameters") -}}
      {{- range $locations -}}
        {{- $here := where $params "in" .key -}}
        {{- if $here -}}
          {{- printf "#### %s\n\n" .label -}}
          {{- $rows := slice -}}
          {{- range $here -}}
            {{- $p := . -}}
            {{- $ps := index $p "schema" | default dict -}}
            {{- $rows = $rows | append (dict "name" $p.name "schema" $ps "resolved" (partial "rest-apis/schema-resolve.html" (dict "schema" $ps "schemas" $api.schemas)) "required" (index $p "required" | default false) "description" (index $p "description" | default "")) -}}
          {{- end -}}
          {{- partial "rest-apis/markdown-fields.md" (dict "rows" $rows "schemas" $api.schemas) -}}
        {{- end -}}
      {{- end -}}
    {{- end -}}

    {{- with index $op "requestBody" -}}
      {{- printf "#### Request body\n\n" -}}
      {{- if index . "required" }}{{ printf "**Required.**\n\n" }}{{ end -}}
      {{- with index . "description" }}{{ printf "%s\n\n" . }}{{ end -}}
      {{- with index . "content" -}}
        {{- partial "rest-apis/markdown-media.md" (dict "content" . "schemas" $api.schemas) -}}
      {{- end -}}
    {{- end -}}

    {{- with index $op "responses" -}}
      {{- printf "#### Responses\n\n" -}}
      {{- range $code, $response := . -}}
        {{- printf "##### Response %v\n\n" $code -}}
        {{- with index $response "description" }}{{ printf "%s\n\n" . }}{{ end -}}
        {{- with index $response "content" -}}
          {{- partial "rest-apis/markdown-media.md" (dict "content" . "schemas" $api.schemas) -}}
        {{- end -}}
      {{- end -}}
    {{- end -}}
  {{- end -}}
{{- end -}}
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/docs-rest-apis.md") -}}
