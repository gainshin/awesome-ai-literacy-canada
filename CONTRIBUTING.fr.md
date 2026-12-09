# Contribuer

[繁體中文](CONTRIBUTING.zh-Hant.md) · [English](CONTRIBUTING.md) · **Français**

Personnel enseignant, bibliothécaires, travailleuses et travailleurs sociaux, et toute personne à qui une famille fait déjà confiance : ajoutez une source. La personne qui maintient la carte utilise la même liste. Il n'y a pas de voie plus légère pour qui possède le dépôt.

[Accueil de la carte](README.fr.md).

## Ce qu'on prend

- Gratuit à lire. Pas de paiement, pas de compte pour voir le conseil.
- Un éditeur nommé. Un article qui ne fait que citer un fournisseur n'est pas une source. La source, c'est qui répond de la page.
- Une langue par entrée : `en`, `fr` ou `zh-Hant`. Une édition française est une deuxième entrée. `lang` est la langue de la page.
- `reviewed` est la date à laquelle une personne a ouvert la page et accepterait de la remettre à une famille. Ce n'est pas la date de publication. Mettez la date de publication dans `source` quand vous la connaissez.
- Rouvrez la page dans les 365 jours. Passé ce délai, la vérification échoue jusqu'à ce que quelqu'un mette `reviewed` à jour.
- `canada: true` si l'éditeur est un gouvernement canadien, un conseil scolaire, une bibliothèque publique, un établissement public ou un organisme canadien sans but lucratif. Les autres : `false`. Dans une section, les entrées canadiennes viennent en premier.
- La page doit correspondre à la section. Une note écrite pour le personnel, les TI ou une équipe de sécurité n'entre pas dans une section familiale, sauf si elle dit aussi à un parent ou à un enfant quoi faire.

## Ce qui reste dehors

- Les pages payantes, et les PDF qui servent à recueillir une adresse courriel.
- Une page dont le travail est de faire ouvrir un compte.
- Des captures ou des exemples qui contiennent le nom, la photo, l'école, la santé ou le lieu d'une vraie famille.
- Une page que vous ne mettriez pas dans les mains d'un parent.

## Comment ajouter une entrée

Placez ceci hors d'un bloc de code, sous le bon titre, dans les trois versions linguistiques du fichier. Le titre peut être traduit. Les cinq champs ne peuvent pas diverger.

```
- **Titre**
  - url: https://
  - source: Éditeur — titre du document (date)
  - lang: fr
  - reviewed: YYYY-MM-DD
  - canada: true
```

Les copies anglaise, française et chinoise traditionnelle d'un fichier doivent lister les mêmes URL. Une demande de tirage peut contenir plusieurs entrées si elles appartiennent au même rôle ou au même problème. Ouvrez l'URL vous-même le jour où vous inscrivez `reviewed`.

Le même URL, partout dans le dépôt, doit porter la même source, la même langue, la même date de vérification et le même indicateur canada. Ces cinq champs restent tels quels. Un futur fichier `data/` les reprendra, sans nouveau format.

## Où ça va

- Listes par rôle : [parents](lists/parents.fr.md), [enfant](lists/kids.fr.md), [vous-même](lists/self.fr.md).
- Les problèmes sont dans [README.fr.md](README.fr.md) : arnaques et hypertrucages, choisir un outil d'IA, vie privée de la famille, reconnaître un contenu généré par l'IA.
- Une source peut être dans une liste de rôle et dans le problème correspondant. Elle n'a pas à être dans chaque rôle.

## Feuilles

Un PDF n'entre dans `handouts/` qu'avec `human: true` et une date de vérification, dans les trois copies de [handouts/README.fr.md](handouts/README.fr.md). Une feuille, imprimable. Pas de fichier non vérifié.

```
- **feuille.pdf**
  - file: feuille.pdf
  - source: Éditeur — titre du document (date)
  - lang: fr
  - reviewed: YYYY-MM-DD
  - human: true
```

## Vérifications

Les demandes de tirage lancent deux vérifications :

- liens morts
- source, langue, date de vérification, sources canadiennes en premier, fenêtre de 365 jours, et correspondance entre les trois versions linguistiques

Ne téléversez pas les renseignements personnels d'un membre de la famille dans un outil d'IA, y compris dans un exemple ajouté ici.
