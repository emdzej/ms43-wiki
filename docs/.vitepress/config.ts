import { defineConfig } from 'vitepress'
import mapsSidebar from './maps-sidebar.json'

export default defineConfig({
  title: 'MS43 Wiki',
  description: 'Siemens MS43 DME (BMW M54): memory map, checksums, maps, XDF coverage, DS2, flashing',
  lang: 'en-US',
  cleanUrls: true,
  lastUpdated: true,
  // downloadable files in docs/public aren't pages; everything else must resolve
  ignoreDeadLinks: [/\.(xdf|py|json)$/],
  head: [['meta', { name: 'theme-color', content: '#1c6ef2' }]],
  themeConfig: {
    nav: [
      { text: 'Layout', link: '/layout/memory-map' },
      { text: 'Maps', link: '/maps/' },
      { text: 'XDF', link: '/tuning/xdf' },
      { text: 'Coverage', link: '/research/coverage' },
      { text: 'nfsx', link: '/tools/nfsx' },
      { text: 'nfsx app ↗', link: 'https://nfsx.bimmerz.app' },
      { text: 'Emulator ↗', link: 'https://ms43-emu.bimmerz.app' },
    ],
    sidebar: [
      { text: 'ECU', items: [
        { text: 'Hardware', link: '/hardware' },
        { text: 'Pinout', link: '/pinout' },
      ] },
      { text: 'Binary layout', items: [
        { text: 'Memory map', link: '/layout/memory-map' },
        { text: 'Checksums', link: '/layout/checksums' },
        { text: 'Variants', link: '/layout/variants' },
        { text: 'Code structure', link: '/layout/code' },
      ] },
      { text: 'Maps', collapsed: true, items: [{ text: 'Catalogue', link: '/maps/' }, ...mapsSidebar] },
      { text: 'Communication', items: [
        { text: 'DS2 protocol', link: '/communication/ds2' },
        { text: 'Fault codes', link: '/communication/fault-codes' },
        { text: 'Flashing', link: '/communication/flashing' },
      ] },
      { text: 'Tools & tuning', items: [
        { text: 'Reading / writing with nfsx', link: '/tools/nfsx' },
        { text: 'TunerPro XDF', link: '/tuning/xdf' },
        { text: '430066 XDF (rebased)', link: '/tuning/xdf-430066' },
        { text: 'Community Patchlist', link: '/tuning/patchlist' },
      ] },
      { text: 'Research', items: [
        { text: 'XDF coverage', link: '/research/coverage' },
        { text: 'Research notes', link: '/research/notes' },
        { text: 'Credits', link: '/credits' },
      ] },
    ],
    socialLinks: [{ icon: 'github', link: 'https://github.com/emdzej/ms43-wiki' }],
    search: { provider: 'local' },
    editLink: { pattern: 'https://github.com/emdzej/ms43-wiki/edit/main/docs/:path' },
    footer: {
      message: 'XDFs and patchlist by the <a href="https://www.ms4x.net">MS4x community</a>. Not affiliated with BMW or Siemens.',
      copyright: '© Michał Jaskólski · <a href="https://emdzej.pl">emdzej.pl</a>',
    },
  },
})
