---
title: Research
permalink: /research/
description: "Entanglement, symmetries, and observable algebras in quantum field theory: research by Isaí E. Dávila-Cuba."
---
{% if site.data.profile.research_summary != empty %}
{{ site.data.profile.research_summary | markdownify }}
{% endif %}

My central question is how quantum information measures reveal the symmetries
and algebraic structure of a quantum field theory. I am particularly interested
in what entanglement retains about observable algebras, how boundaries and
defects affect this information, and what information-theoretic quantities can
tell us about a theory across scales.

## Past and current research

{% for theme in site.data.research %}
<section class="research-theme{% if theme.figures.size > 0 %} research-theme-with-figures{% endif %}">
  <div class="research-theme-copy">
    <h3>{{ theme.title | escape }}</h3>
    {{ theme.summary | markdownify }}
    {% if theme.url and theme.url != empty %}<a class="text-link" href="{{ theme.url | relative_url }}">Read the paper</a>{% endif %}
  </div>
  {% if theme.figures.size > 0 %}
  <div class="research-figures">
    {% for figure in theme.figures %}
    <figure class="research-figure">
      <a href="{{ figure.original | relative_url }}" aria-label="View full-size {{ figure.caption | escape }}{% if figure.original contains '.pdf' %} (PDF){% endif %}">
        <img src="{{ figure.image | relative_url }}" alt="{{ figure.alt | escape }}" loading="lazy">
      </a>
      <figcaption>{{ figure.caption | escape }}</figcaption>
    </figure>
    {% endfor %}
  </div>
  {% endif %}
</section>
{% endfor %}

## Future research directions

### Entanglement, symmetries, and observable algebras

I would like to investigate which features of an inclusion of algebras can be
detected through replica observables beyond the limiting Jones index. Tractable
rational CFTs and theories with defects offer settings in which to compare the
entropic signatures of different observable algebras. I am also interested in
whether symmetry-resolved entropies can reveal complementary algebraic
information, with any such connection established model by model.

### Boundaries, defects, and extended operators

I would like to study how boundaries and defects modify entanglement and its
symmetry-sector structure. A concrete starting point is an Ising or free-fermion
theory with a tractable boundary or defect, examining how the allowed conditions
enter replica partition functions and the resulting entanglement measures.

### Entropic constraints and changes of scale

My interests include renormalization-group flows and entropic approaches to the
c-, F-, and a-theorems. In the finite-density model, I would like to determine
whether the numerically observed increase of number and configurational
entropies can be proved using the sine-kernel description, and whether it
persists with a boundary or at nonzero temperature. This interval-size
dependence is not itself an RG theorem; it offers a controlled setting for
studying how information measures behave with scale. I am also interested in
how conformal-bootstrap constraints may complement entropic methods.

### Comparing states and connections to gravity

I would like to understand how distinguishability depends on the state, the
region, and the chosen observable algebra, beginning with explicit free-boson
CFT calculations. The roles of algebras and relative entropy in holography and
gravity are further directions I would like to learn about and explore from
my field-theory background.
