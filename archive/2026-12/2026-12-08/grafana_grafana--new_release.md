# grafana/grafana 发布 v13.4.0

来源: https://github.com/grafana/grafana/releases/tag/v13.4.0

---

[Download page](https://grafana.com/grafana/download/13.4.0)
[What's new highlights](https://grafana.com/docs/grafana/latest/whatsnew/)

### Security

- Security: Fix CVE-2026-88965

### Features and enhancements

- **Alerting:** Ignore Threshold expression evaluators in rule fingerprint [#136385](https://github.com/grafana/grafana/pull/136385), [@yuri-tceretian](https://github.com/yuri-tceretian)
- **AuthN:** Fetch tenant quota settings (Enterprise)
- **BrowseDashboards:** Stop the request per selected search result [#139695](https://github.com/grafana/grafana/pull/139695), [@Clarity-89](https://github.com/Clarity-89)
- **Combobox:** Truncate clipped values with an ellipsis [#135856](https://github.com/grafana/grafana/pull/135856), [@Clarity-89](https://github.com/Clarity-89)
- **Command palette:** Ignore Shift+Enter for result activation [#137579](https://github.com/grafana/grafana/pull/137579), [@Clarity-89](https://github.com/Clarity-89)
- **Dashboards:** Keep ad hoc multi-value operators after a version restore, JSON save or discard [#137380](https://github.com/grafana/grafana/pull/137380), [@nicwestvold](https://github.com/nicwestvold)
- **Dashboards:** Restore deleted dashboards when their legacy ID was taken [#138152](https://github.com/grafana/grafana/pull/138152), [@Clarity-89](https://github.com/Clarity-89)
- **Data Source:** Add series_limit option to fail Prometheus queries with too many series [#137921](https://github.com/grafana/grafana/pull/137921), [@adamyeats](https://github.com/adamyeats)
- **Folders:** Enable starred folders for all users [#136846](https://github.com/grafana/grafana/pull/136846), [@Clarity-89](https://github.com/Clarity-89)
- **Folders:** Remove the foldersAppPlatformAPI feature toggle [#136936](https://github.com/grafana/grafana/pull/136936), [@Clarity-89](https://github.com/Clarity-89)
- **Git Sync:** Track queue entries separately and exclude retry backoff [#134741](https://github.com/grafana/grafana/pull/134741), [@ferruvich](https://github.com/ferruvich)
- **Home:** Show your next on-call shift up to six months ahead [#139206](https://github.com/grafana/grafana/pull/139206), [@Clarity-89](https://github.com/Clarity-89)
- **Homepage:** Show the redesigned homepage to all users [#136272](https://github.com/grafana/grafana/pull/136272), [@Clarity-89](https://github.com/Clarity-89)
- **Log Details Stack Trace:** Add support to display full screen [#137088](https://github.com/grafana/grafana/pull/137088), [@matyax](https://github.com/matyax)
- **Log Details:** Fully deprecate displayed fields controls - #136291 [#136332](https://github.com/grafana/grafana/pull/136332), [@matyax](https://github.com/matyax)
- **Log Line:** Show in the list when a log line containts log-related fields or a stack trace [#136039](https://github.com/grafana/grafana/pull/136039), [@matyax](https://github.com/matyax)
- **Logs Panel:** Extract infinite scroll log line renderer for better performance [#136345](https://github.com/grafana
