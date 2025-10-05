# NOTE: not ready yet, ImageMagick expects 0.9.3+
Summary:	MagickCache: an Efficient Image Cache
Summary(pl.UTF-8):	MagickCache - wydajna pamięć podręczna obrazów
Name:		MagickCache
%define	ver	0.9.2
%define	pver	1
Version:	%{ver}.%{pver}
Release:	0.1
License:	Apache-like
Group:		Libraries
#Source0Download: https://github.com/ImageMagick/MagickCache/releases
Source0:	https://github.com/ImageMagick/MagickCache/archive/%{ver}-%{pver}/%{name}-%{ver}-%{pver}.tar.gz
# Source0-md5:	69fe8a69e209f769f29bcdfda659f93b
Patch0:		%{name}-build.patch
URL:		https://imagemagick.org/script/magick-cache.php
BuildRequires:	ImageMagick-devel >= 1:7.0.11.14
BuildRequires:	pkgconfig
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The MagickCache provides secure methods and tools to cache images,
image sequences, video, audio or metadata in a local folder. Any
content is memory-mapped for efficient retrieval. Additional
efficiencies are possible by retrieving a portion of an image. Content
can persist or you can assign a time-to-live (TTL) to automatically
expire content when the TTL is exceeded. MagickCache supports
virtually unlimited content upwards of billions of images making it
suitable as a web image service.

%description -l pl.UTF-8
MagickCache udostępnia bezpieczne metody i narzędzia do zarządzania
pamięcią podręczną obrazów, sekwencji obrazów, filmów, dźwięku lub
metadanych w katalogu lokalnym. Zawartość jest odwzorowywana w pamięci
w celu wydajnego odtwarzania. Dodatkowo można poprawić wydajność
pobierając fragment obrazu. Zawartość może być trwała lub mieć
przypisany czas życia (TTL), aby zawartość automatycznie ulegała
przedawnieniu. MagickCache obsługuje prawie nieograniczoną ilość
obrazów, dzięki czemu nadaje się na usługę WWW.

%package devel
Summary:	MagickCache library
Summary(pl.UTF-8):	Biblioteka MagickCache
Group:		Development/Libraries

%description devel
MagickCache library.

%description devel -l pl.UTF-8
Biblioteka MagickCache.

%prep
%setup -q -n %{name}-%{ver}-%{pver}
%patch -P0 -p1

%build
%configure \
	--includedir=%{_includedir}/MagickCache

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc ChangeLog.md LICENSE README.md SECURITY.md
%attr(755,root,root) %{_bindir}/magick-cache

%files devel
%defattr(644,root,root,755)
%{_libdir}/libMagickCache.a
%{_includedir}/MagickCache
