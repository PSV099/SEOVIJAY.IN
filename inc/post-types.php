<?php
if (!defined('ABSPATH')) {
    exit;
}

function seovijay_register_post_types(): void
{
    $types = [
        'service' => ['name' => 'Services', 'singular' => 'Service', 'menu_icon' => 'dashicons-admin-tools'],
        'industry' => ['name' => 'Industries', 'singular' => 'Industry', 'menu_icon' => 'dashicons-building'],
        'case_study' => ['name' => 'Case Studies', 'singular' => 'Case Study', 'menu_icon' => 'dashicons-chart-line'],
        'testimonial' => ['name' => 'Testimonials', 'singular' => 'Testimonial', 'menu_icon' => 'dashicons-format-quote'],
        'client' => ['name' => 'Clients', 'singular' => 'Client', 'menu_icon' => 'dashicons-businessperson'],
        'faq' => ['name' => 'FAQs', 'singular' => 'FAQ', 'menu_icon' => 'dashicons-editor-help'],
    ];

    foreach ($types as $key => $labels) {
        register_post_type($key, [
            'labels' => [
                'name' => $labels['name'],
                'singular_name' => $labels['singular'],
                'add_new_item' => 'Add New ' . $labels['singular'],
                'edit_item' => 'Edit ' . $labels['singular'],
            ],
            'public' => true,
            'show_in_rest' => true,
            'menu_icon' => $labels['menu_icon'],
            'supports' => ['title', 'editor', 'excerpt', 'thumbnail', 'revisions'],
            'has_archive' => in_array($key, ['service', 'industry', 'case_study'], true),
            'rewrite' => [
                'slug' => $key === 'case_study' ? 'case-studies' : ($key === 'industry' ? 'industries' : 'seo-services'),
            ],
        ]);
    }
}
add_action('init', 'seovijay_register_post_types');
