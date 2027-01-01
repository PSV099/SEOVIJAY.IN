<?php
if (!defined('ABSPATH')) {
    exit;
}

function seovijay_person_schema(): void
{
    if (!is_singular() && !is_front_page()) {
        return;
    }

    $schema = [
        '@context' => 'https://schema.org',
        '@graph' => [
            [
                '@type' => 'Person',
                '@id' => home_url('/#person'),
                'name' => 'Vijayarangan',
                'jobTitle' => 'Independent SEO Consultant',
                'worksFor' => [
                    '@type' => 'Organization',
                    '@id' => home_url('/#organization'),
                    'name' => 'SEOVijay',
                    'url' => home_url('/'),
                ],
                'address' => [
                    '@type' => 'PostalAddress',
                    'addressLocality' => 'Bangalore',
                    'addressRegion' => 'Karnataka',
                    'addressCountry' => 'IN',
                ],
            ],
        ],
    ];

    echo '<script type="application/ld+json">' . wp_json_encode($schema, JSON_UNESCAPED_SLASHES) . '</script>' . "\n";
}
add_action('wp_head', 'seovijay_person_schema', 5);
