---
layout: default
permalink: /blog/
title: blog
nav: true
nav_order: 1
pagination:
  enabled: true
  collection: posts
  permalink: /page/:num/
  per_page: 10
  sort_field: date
  sort_reverse: true
  trail:
    before: 1 # The number of links before the current page
    after: 3 # The number of links after the current page
---

<style>
  .post .header-bar {
    border-left: 2px solid var(--global-theme-color, #9d174d);
    padding: 0.15rem 0 0.15rem 0.95rem;
    margin-bottom: 0.85rem;
  }
  .post .header-bar h1 {
    font-size: clamp(1.85rem, 3.2vw, 2.35rem);
    font-weight: 600;
    line-height: 1.15;
    letter-spacing: -0.025em;
    margin: 0 0 0.25rem;
  }
  .post .header-bar h2 {
    font-size: 0.98rem;
    font-weight: 400;
    color: var(--global-text-color-light, #6b7280);
    margin: 0;
  }
  .post > p.text-muted {
    max-width: 66ch;
    font-size: 0.95rem;
    line-height: 1.6;
    margin-bottom: 1.1rem;
  }
  .post .tag-category-list ul {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    align-items: center;
    margin-bottom: 1.25rem;
  }
  .post .tag-category-list li {
    list-style: none;
  }
  .post .tag-category-list li > a {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    padding: 0.22rem 0.65rem;
    border: 1px solid var(--global-divider-color, #d4d4d8);
    background: var(--global-card-bg-color, rgba(0, 0, 0, 0.02));
    color: var(--global-text-color-light, #52525b);
    border-radius: 999px;
    font-size: 0.82rem;
    text-decoration: none;
    transition: border-color 0.15s ease, color 0.15s ease;
  }
  .post .tag-category-list li > a:hover {
    color: var(--global-theme-color, #9d174d);
    border-color: var(--global-theme-color, #9d174d);
  }
  .post .tag-category-list p {
    display: none;
  }
  .post .post-list {
    list-style: none;
    padding: 0;
    margin: 1.25rem 0 0;
    display: grid;
    gap: 0.85rem;
  }
  .post .post-list > li {
    border: 1px solid var(--global-divider-color, #e4e4e7);
    border-radius: 10px;
    padding: 1.1rem 1.3rem;
    background: var(--global-card-bg-color, var(--global-bg-color));
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
  }
  .post .post-list > li:hover {
    border-color: color-mix(in srgb, var(--global-theme-color, #9d174d) 45%, var(--global-divider-color, #e4e4e7));
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.04);
  }
  .post .post-list h3 {
    margin: 0 0 0.35rem;
    font-size: 1.12rem;
    font-weight: 600;
    display: flex;
    align-items: baseline;
    gap: 0.4rem;
  }
  .post .post-list h3 svg {
    width: 0.95rem !important;
    height: 0.95rem !important;
    flex-shrink: 0;
    opacity: 0.65;
  }
  .post .post-list > li > p {
    margin-bottom: 0.55rem;
    color: var(--global-text-color-light, #52525b);
    font-size: 0.95rem;
  }
  .post .post-meta {
    font-size: 0.82rem;
    color: var(--global-text-color-light, #71717a);
    margin-bottom: 0;
  }
  .post .post-list .card-img {
    border-radius: 8px;
    object-fit: cover;
    aspect-ratio: 4 / 3;
  }
</style>
<style>
  .post {
    --accent-green: #2f6f4e;
    --accent-teal: #1f6f78;
    --accent-orange: #c85a17;
    --global-theme-color: var(--accent-green);
  }
  html[data-theme="dark"] .post,
  body.dark-theme .post {
    --accent-green: #52a67a;
    --accent-teal: #4db6ac;
    --accent-orange: #f08a4b;
  }
  .post .header-bar {
    border-left: 3px solid var(--accent-green);
  }
  .post .post-list a.post-title,
  .post .featured-posts a {
    color: var(--accent-teal);
  }
  .post .tag-category-list li > a:hover,
  .post .post-list > li:hover {
    border-color: var(--accent-teal);
  }
  .post .featured-posts .fa-thumbtack,
  .post .tag-category-list li > a .fa-hashtag {
    color: var(--accent-orange);
  }
</style>

<div class="post">

  {% assign blog_name_size = site.blog_name | size %}
  {% assign blog_description_size = site.blog_description | size %}

  {% if blog_name_size > 0 or blog_description_size > 0 %}
    <div class="header-bar">
      <h1>{{ site.blog_name }}</h1>
      <h2>{{ site.blog_description }}</h2>
    </div>
  {% endif %}

  <p class="text-muted">Every post moves from the practical takeaway down into mechanism, limits, and full citations—read at whatever depth you need.</p>

  {% if site.display_tags and site.display_tags.size > 0 or site.display_categories and site.display_categories.size > 0 %}
    <div class="tag-category-list">
      <ul class="p-0 m-0">
        {% for tag in site.display_tags %}
          <li>
            <i class="fa-solid fa-hashtag fa-sm"></i> <a href="{{ tag | slugify | prepend: '/blog/tag/' | relative_url }}">{{ tag }}</a>
          </li>
          {% unless forloop.last %}
            <p>&bull;</p>
          {% endunless %}
        {% endfor %}
        {% if site.display_categories.size > 0 and site.display_tags.size > 0 %}
          <p>&bull;</p>
        {% endif %}
        {% for category in site.display_categories %}
          <li>
            <i class="fa-solid fa-tag fa-sm"></i> <a href="{{ category | slugify | prepend: '/blog/category/' | relative_url }}">{{ category }}</a>
          </li>
          {% unless forloop.last %}
            <p>&bull;</p>
          {% endunless %}
        {% endfor %}
      </ul>
    </div>
  {% endif %}

  {% assign featured_posts = site.posts | where: "featured", "true" %}
  {% if featured_posts.size > 0 %}
    <br>

    <div class="container featured-posts">
      {% assign is_even = featured_posts.size | modulo: 2 %}
      <div class="row row-cols-{% if featured_posts.size <= 2 or is_even == 0 %}2{% else %}3{% endif %}">
        {% for post in featured_posts %}
          <div class="col mb-4">
            <a href="{{ post.url | relative_url }}">
              <div class="card hoverable">
                <div class="row g-0">
                  <div class="col-md-12">
                    <div class="card-body">
                      <div class="float-right">
                        <i class="fa-solid fa-thumbtack fa-xs"></i>
                      </div>
                      <h3 class="card-title">{{ post.title }}</h3>
                      <p class="card-text">{{ post.description }}</p>

                      {% if post.external_source == blank %}
                        {% assign read_time = post.content | number_of_words | divided_by: 180 | plus: 1 %}
                      {% else %}
                        {% assign read_time = post.feed_content | strip_html | number_of_words | divided_by: 180 | plus: 1 %}
                      {% endif %}
                      {% assign year = post.date | date: "%Y" %}

                      <p class="post-meta">
                        {{ read_time }} min read &nbsp; &middot; &nbsp;
                        <a href="{{ year | prepend: '/blog/' | relative_url }}">
                          <i class="fa-solid fa-calendar fa-sm"></i> {{ year }}
                        </a>
                      </p>
                    </div>
                  </div>
                </div>
              </div>
            </a>
          </div>
        {% endfor %}
      </div>
    </div>
    <hr>
  {% endif %}

  <ul class="post-list">
    {% if page.pagination.enabled %}
      {% assign postlist = paginator.posts %}
    {% else %}
      {% assign postlist = site.posts %}
    {% endif %}

    {% for post in postlist %}
      {% if post.external_source == blank %}
        {% assign read_time = post.content | number_of_words | divided_by: 180 | plus: 1 %}
      {% else %}
        {% assign read_time = post.feed_content | strip_html | number_of_words | divided_by: 180 | plus: 1 %}
      {% endif %}
      {% assign year = post.date | date: "%Y" %}
      {% assign tags = post.tags | join: "" %}
      {% assign categories = post.categories | join: "" %}

      <li>
        {% if post.thumbnail %}
          <div class="row">
            <div class="col-sm-9">
        {% endif %}

              <h3>
                {% if post.redirect == blank %}
                  <a class="post-title" href="{{ post.url | relative_url }}">{{ post.title }}</a>
                {% elsif post.redirect contains '://' %}
                  <a class="post-title" href="{{ post.redirect }}" target="_blank">{{ post.title }}</a>
                  <svg width="2rem" height="2rem" viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg">
                    <path d="M17 13.5v6H5v-12h6m3-3h6v6m0-6-9 9" class="icon_svg-stroke" stroke="#999" stroke-width="1.5" fill="none" fill-rule="evenodd" stroke-linecap="round" stroke-linejoin="round"></path>
                  </svg>
                {% else %}
                  <a class="post-title" href="{{ post.redirect | relative_url }}">{{ post.title }}</a>
                {% endif %}
              </h3>
              <p>{{ post.description }}</p>
              <p class="post-meta">
                {{ read_time }} min read &nbsp; &middot; &nbsp;
                {{ post.date | date: '%b %-d, %Y' }}
              </p>

        {% if post.thumbnail %}
            </div>
            <div class="col-sm-3">
              <img class="card-img" src="{{ post.thumbnail | relative_url }}" alt="{{ post.title }}">
            </div>
          </div>
        {% endif %}
      </li>
    {% endfor %}
  </ul>
</div>
