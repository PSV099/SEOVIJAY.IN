# SEOVijay Website

The repository contains a lightweight WordPress block theme and a static multi-page preview.

## Static website

The static site is generated in `site/`. The preview does not accept or store enquiries.

To build and view it locally:

```sh
python3 scripts/build_site.py
python3 -m http.server 8000 --directory site
```

For project hosting under a repository path:

```sh
python3 scripts/build_site.py --base-path /SEOVIJAY.IN
```

## WordPress theme

## Installation

1. Install WordPress 6.5 or later.
2. Upload this directory as `wp-content/themes/seovijay`.
3. Activate the **SEOVijay** theme.
4. Set the homepage to a static page and select **Front Page** as the template.

## Structure

- `theme.json` - brand tokens and block styles
- `style.css` - complete presentation styles
- `templates/` - page templates
- `parts/` - shared header and footer
- `inc/post-types.php` - service, industry, case study, testimonial, client and FAQ content types
- `inc/schema.php` - visible page identity markup

## Launch requirements

Sample client, case-study and testimonial content must remain unpublished until replaced by verified, permission-approved information. Add final logo files, domain settings, analytics IDs, consent configuration, SMTP credentials and form-plugin setup before launch.

## Development

Validate PHP with `php -l`, validate `theme.json` with `python3 -m json.tool theme.json`, and test in WordPress at desktop and mobile widths.