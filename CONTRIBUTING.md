# Contributing

[繁體中文](CONTRIBUTING.zh-Hant.md) · **English** · [Français](CONTRIBUTING.fr.md)

Teachers, librarians, social workers, and anyone else a family already trusts: add a source. The maintainer uses this same checklist. There is no lighter path for the person who owns the repo.

[Map home](README.md).

## What we take

- Free to read. No payment and no account required to see the advice.
- A named publisher. An article that only quotes a vendor is not a source. The source is who stands behind the page.
- One language per entry: `en`, `fr`, or `zh-Hant`. A French edition is a second entry. `lang` is the language of the page.
- `reviewed` is the date a person opened the page and was willing to hand it to a family. It is not the publication date. Put the publication date in `source` when you know it.
- Open it again within 365 days. After that the check fails until someone updates `reviewed`.
- `canada: true` when a Canadian government, school board, public library, public institution, or Canadian non-profit published it. Everyone else is `false`. Inside a section, Canadian entries come first.
- The page has to match the section. A memo written for staff, IT, or a security team does not go in a family section unless it also tells a parent or a child what to do.

## What stays out

- Paywalled pages, and PDFs that exist to collect an email address.
- A page whose job is to get someone to open an account.
- Screenshots or examples that contain a real family's name, photo, school, health, or location.
- A page you would not put in a parent's hands.

## How to add an entry

Put this outside a code fence, under the right heading, in all three language copies of that file. The title may be translated. The five fields may not differ.

```
- **Title**
  - url: https://
  - source: Publisher — document title (date)
  - lang: en
  - reviewed: YYYY-MM-DD
  - canada: true
```

The English, French, and Traditional Chinese copies of a file have to list the same URLs. One pull request can hold several entries if they belong to the same role or the same problem. Open the URL yourself on the day you set `reviewed`.

The same URL anywhere in the repo must carry the same source, language, review date, and canada flag. These five fields stay as they are. A later `data/` file will use them, not a new shape.

## Where it goes

- Role lists: [parents](lists/parents.md), [kids](lists/kids.md), [yourself](lists/self.md).
- Problem sections live in [README.md](README.md): scams and deepfakes, choosing an AI tool, family privacy, spotting AI-made content.
- A source can sit in one role list and in the matching problem section. It does not need to sit in every role.

## Handouts

A PDF goes in `handouts/` only with `human: true` and a review date, in all three copies of [handouts/README.md](handouts/README.md). One sheet, printable. No unreviewed file.

```
- **sheet.pdf**
  - file: sheet.pdf
  - source: Publisher — document title (date)
  - lang: en
  - reviewed: YYYY-MM-DD
  - human: true
```

## Checks

Pull requests run two checks:

- dead links
- source, language, review date, Canadian-first order, the 365-day window, and the match across the three language copies

Do not upload a family member's personal information to any AI tool, including in an example you add here.
