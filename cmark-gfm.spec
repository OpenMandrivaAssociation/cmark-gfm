%define libname %mklibname %{name} %{version}
%define devname	%mklibname %{name} -d
%define staticdevname	%mklibname %{name} -s -d

Name:		cmark-gfm
Version:	0.29.0.gfm.13
Release:	1
Source0:	https://github.com/github/cmark-gfm/archive/%{version}/%{version}.tar.gz
Summary:	Github's version of the C reference implementation of CommonMark
URL:		https://github.com/cmark-gfm/cmark-gfm
License:	MIT
Group:		Development/Tools
BuildRequires:	cmake
BuildSystem:	cmake

%description
cmark-gfm is Github's extended version of the C reference implementation of 
CommonMark, a rationalized version of Markdown systax with a spec.

%prep
%autosetup -p1

%files
%doc COPYING README.md
%{_bindir}/cmark-gfm
%doc %{_mandir}/man1/%{name}.1*

#------------------------------------------------------------------------------
%package -n  %{libname}
Summary:	Gihub's version of the CommonMark parsing and rendering library
Group:		System/Libraries

%description	-n %{libname}
This package provides the cmark-grm shared library.

%files	-n %{libname}
%{_libdir}/libcmark-gfm.so.%{version}
%{_libdir}/libcmark-gfm-extensions.so.%{version}

#------------------------------------------------------------------------------
%package -n  %{devname}
Summary:	Development files for cmark-gfm 
Group:		Development/Other
Requires:	%{libname} = %{EVRD}
Provides:	%{name}-devel = %{EVRD}

%description -n %{devname}
This package provides the development files for cmark-gfm.

%files -n %{devname}
%{_includedir}/*.h
%{_libdir}/libcmark-gfm.so
%{_libdir}/libcmark-gfm-extensions.so
%{_libdir}/cmake/cmark-gfm*.cmake
%{_libdir}/cmake-gfm-extensions/cmark-gfm-extensions*.cmake
%{_libdir}/pkgconfig/libcmark-gfm.pc
%doc %{_mandir}/man3/cmark-gfm.3*

#------------------------------------------------------------------------------
%package -n  %{staticdevname}
Summary:	Static development library files for cmark-gfm
Group:		Development/Other
Requires:	%{devname} = %{EVRD}
Provides:	%{name}-static-devel = %{EVRD}

%description -n %{staticdevname}
Static development library files for cmark-gfm

%files -n %{staticdevname}
%{_libdir}/libcmark-gfm-extensions.a
%{_libdir}/libcmark-gfm.a

