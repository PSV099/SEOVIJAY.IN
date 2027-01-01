<?php
/**
 * SEOVijay theme functions.
 *
 * @package SEOVijay
 */

if (!defined('ABSPATH')) {
    exit;
}

require_once get_theme_file_path('/inc/post-types.php');
require_once get_theme_file_path('/inc/schema.php');

function seovijay_setup(): void
{
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('responsive-embeds');
    add_theme_support('wp-block-styles');
    add_theme_support('align-wide');
    add_theme_support('html5', ['search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script']);
    register_nav_menus([
        'primary' => __('Primary navigation', 'seovijay'),
        'footer' => __('Footer navigation', 'seovijay'),
    ]);
}
add_action('after_setup_theme', 'seovijay_setup');

function seovijay_enqueue_assets(): void
{
    $theme = wp_get_theme();
    wp_enqueue_style('seovijay-theme', get_stylesheet_uri(), [], $theme->get('Version'));
}
add_action('wp_enqueue_scripts', 'seovijay_enqueue_assets');

function seovijay_preload_fonts(): void
{
    echo '<link rel="preconnect" href="https://fonts.googleapis.com">' . "\n";
    echo '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>' . "\n";
}
add_action('wp_head', 'seovijay_preload_fonts', 1);
