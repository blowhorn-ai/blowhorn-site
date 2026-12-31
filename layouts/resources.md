{{ define "_partials/inline/markdown/resources.md" -}}
# {{ .Title }}

> {{ .Params.lead }}

## Videos

{{- $videosSection := site.GetPage "/resources/videos" }}
{{- range $videosSection.RegularPagesRecursive.ByDate.Reverse }}
- [{{ .Title }}]({{ .Permalink }}) - {{ .Description }}
{{- end }}

## Product intelligence

Articles are in the works.

## Field Manual

[Field Manual]({{ (site.GetPage "/field-manual").Permalink }}) - what each feed rewards and punishes.

## Docs

[Docs]({{ (site.GetPage "/docs").Permalink }}) - set up, how-to guides and reference.
{{ end -}}
{{- partial "capture-markdown.md" (dict "page" . "body" "inline/markdown/resources.md") -}}
