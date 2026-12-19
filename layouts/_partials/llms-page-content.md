{{- with .Store.Get "llmsMarkdown" -}}
  {{- . -}}
{{- else -}}
  {{- /* Some eligible pages have only HTML output (for example taxonomy terms). */ -}}
  {{- with .RawContent -}}{{ . }}{{- else -}}{{ $.Params.description | default ($.Summary | plainify) }}{{- end -}}
{{- end -}}
