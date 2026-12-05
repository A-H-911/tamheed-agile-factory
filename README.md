<p align="center">
  <img src="assets/logo.svg" alt="Tamheed Agile Factory logo: three tiles step up to a delivered release" width="96" height="96">
</p>

<h1 align="center">Tamheed Agile Factory</h1>

<p align="center">A standalone agent server that runs Agile project work for coding agents.</p>

<p align="center">
  <img alt="Status: design phase" src="https://img.shields.io/badge/status-design%20phase-c97a10">
  <img alt="Licence: Apache-2.0" src="https://img.shields.io/badge/licence-Apache--2.0-0c6670">
</p>

[English](#english) · [العربية](#arabic)

<a id="english"></a>

## What it is

Tamheed Agile Factory is a server that one machine runs for many coding agents at the same time.
Each consumer repo is its own isolated tenant.
A main agent is the only point of contact.
It directs sub-agents: an analyst, an architect, a planner, a verifier, a scrum master, a release manager, a curator and a screener.

The work model follows the Azure DevOps Agile process: Epics, Features, User Stories, Tasks, Bugs and their links.
Gates close work only on tested proof.

Consumer agents connect through MCP and A2A.
The first connectors are for Claude Code and OpenCode.
A web control plane in English and Arabic shows boards, approvals, health and cost.

## Status

The project is in its design phase.
No code exists yet, and nothing installs yet.
The design is in [`.claude/specs/`](.claude/specs/):

- [`decisions-log.md`](.claude/specs/decisions-log.md): every binding decision, newest rules last.
- [`design/01-process-model/`](.claude/specs/design/01-process-model/): the work item types, states, links, gates and releases.
- [`design/06-product-design/`](.claude/specs/design/06-product-design/): architecture, agents and access, interfaces, security and operations, roadmap.
- [`design/08-subprojects/`](.claude/specs/design/08-subprojects/): the designs of the six sub-projects.

## Relation to tamheed

[tamheed](https://github.com/A-H-911/tamheed) is the original project.
It lives inside each consumer repo as a plugin.
Tamheed Agile Factory is its standalone successor.
A migration utility moves a repo from tamheed to Tamheed Agile Factory.
The design keeps their names, tools and environment variables apart, so that both can run in one repo during the move.
Tests must still prove this.

## Licence

Apache License 2.0. See [LICENSE](LICENSE).

<a id="arabic"></a>

<div dir="rtl" lang="ar">

## ما هو المشروع

‏Tamheed Agile Factory خادم وكلاء مستقل يدير عمل المشاريع بأسلوب Agile لوكلاء البرمجة.
يعمل خادم واحد على كل جهاز، ويخدم عدة مستودعات في الوقت نفسه، ولكل مستودع مساحة معزولة خاصة به.
الوكيل الرئيسي هو نقطة التواصل الوحيدة، وهو يوجّه وكلاء فرعيين: محلل، ومعماري، ومخطط، ومتحقق، وScrum Master، ومدير إصدارات، وأمين معرفة، ومدقق نصوص.

يتبع نموذج العمل منهجية Agile في Azure DevOps: الملاحم والميزات وقصص المستخدمين والمهام والأخطاء والروابط بينها.
لا يُغلق أي عمل إلا بدليل اختبار موثّق.

تتصل الوكلاء المستهلكة عبر MCP وA2A، وأول الموصلات لـ Claude Code وOpenCode.
وتعرض لوحة تحكم على الويب، بالعربية والإنجليزية، اللوحات والموافقات وحالة النظام والتكلفة.

## الحالة

المشروع في مرحلة التصميم، ولم يُبنَ أي كود بعد، ولا يوجد ما يُثبَّت حاليًا.
وثائق التصميم موجودة في المجلد [`.claude/specs/`](.claude/specs/).

## العلاقة بمشروع tamheed

‏[tamheed](https://github.com/A-H-911/tamheed) هو المشروع الأصلي، ويعمل إضافةً داخل كل مستودع.
‏Tamheed Agile Factory خليفته المستقل، ومعه أداة ترحيل تنقل المستودع من tamheed إليه.

## الترخيص

رخصة Apache 2.0. راجع ملف [LICENSE](LICENSE).

</div>
