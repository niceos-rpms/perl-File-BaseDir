Name:           perl-File-BaseDir
Version:        0.09
Release:        1%{?dist}
Summary:        Freedesktop.org base directory specification
Summary(ru):    Спецификация базовых каталогов Freedesktop.org
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/File-BaseDir
Source0:        https://cpan.metacpan.org/authors/id/P/PL/PLICEASE/File-BaseDir-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Фильтруем модули, бандленные только для тестов.
# EN: Filter modules bundled only for tests.
%global         __requires_exclude %{?__requires_exclude:%__requires_exclude|}perl\\(Helper\\)

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

Requires:       perl(IPC::System::Simple)

%{?perl_default_filter}

%description
This module can be used to find directories and files as specified by the Freedesktop.org Base Directory Specification. It provides a mechanism to locate directories for configuration, application data, and cache data.

%description -l ru
Модуль позволяет находить каталоги и файлы в соответствии со спецификацией Freedesktop.org Base Directory Specification: конфигурацию, данные приложений и кэш.

%prep
%autosetup -n File-BaseDir-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.09-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
