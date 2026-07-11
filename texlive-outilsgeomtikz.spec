%global tl_name outilsgeomtikz
%global tl_revision 78362

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1.8
Release:	%{tl_revision}.1
Summary:	Some geometric tools, with TikZ
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/outilsgeomtikz
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/outilsgeomtikz.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/outilsgeomtikz.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides some commands, with French keys, to display
geometric tools using TikZ, for example a pen, a compass, a rule, a
square, a protractor, ...

