{{- define "control-plane.name" -}}
control-plane
{{- end }}

{{- define "control-plane.fullname" -}}
{{ include "control-plane.name" . }}-{{ .Release.Name }}
{{- end }}
