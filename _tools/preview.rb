# Local preview using the GitHub Pages version installed on this machine.
ENV['JEKYLL_NO_BUNDLER_REQUIRE'] = 'true'
gem 'jekyll', '3.9.2'
require 'jekyll'
require 'sass'

Dir.chdir(File.expand_path('..', __dir__))

# Ruby/Sass on Windows can fail to glob absolute paths. Resolve imports
# relative to the project without changing the site's production styles.
module LocalSassPaths
  def find_real_file(dir, name, options)
    if Gem.win_platform? && Pathname.new(dir).absolute?
      dir = Pathname.new(dir).relative_path_from(Pathname.new(Dir.pwd)).to_s
    end
    super(dir, name, options)
  end
end
Sass::Importers::Filesystem.prepend(LocalSassPaths)

ARGV.replace(['serve', '--config', '_config.yml,_tools/preview.yml',
              '--host', '127.0.0.1', '--port', '4000', '--force_polling'])
load Gem.bin_path('jekyll', 'jekyll', '3.9.2')
