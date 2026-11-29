#include "core.h"
#include <sys/stat.h>
#include <dirent.h>
#include <unistd.h>
#include <fstream>
#include <sstream>
#include <codecvt>
#include <locale>
#include <cstdarg>
#include <ctime>
#include <iostream>
using namespace yomi;
static std::string U(const std::wstring& w){ std::wstring_convert<std::codecvt_utf8<wchar_t>> c; std::string s=c.to_bytes(w); for(auto& ch:s) if(ch=='\\') ch='/'; return s; }
namespace yomi {
std::wstring Utf8ToW(const std::string& s){ std::wstring_convert<std::codecvt_utf8<wchar_t>> c; return c.from_bytes(s); }
std::string WToUtf8(const std::wstring& s){ std::wstring_convert<std::codecvt_utf8<wchar_t>> c; return c.to_bytes(s); }
bool ReadFileBytes(const std::wstring& p, std::string& out){ std::ifstream f(U(p),std::ios::binary); if(!f) return false; std::stringstream ss; ss<<f.rdbuf(); out=ss.str(); return true; }
bool WriteFileBytes(const std::wstring& p, const std::string& d){ std::ofstream f(U(p),std::ios::binary); if(!f) return false; f<<d; return true; }
bool ReadTextFile(const std::wstring& p, std::wstring& out){ std::string s; if(!ReadFileBytes(p,s)) return false; out=Utf8ToW(s); return true; }
bool PathExists(const std::wstring& p){ struct stat st; return stat(U(p).c_str(),&st)==0; }
bool IsDir(const std::wstring& p){ struct stat st; return stat(U(p).c_str(),&st)==0 && S_ISDIR(st.st_mode); }
bool EnsureDir(const std::wstring& p){ std::string s=U(p); std::string cur; for(size_t i=0;i<s.size();++i){ cur+=s[i]; if(s[i]=='/'&&i) mkdir(cur.c_str(),0755);} mkdir(s.c_str(),0755); return IsDir(p); }
std::wstring JoinPath(const std::wstring& a, const std::wstring& b){ if(a.empty()) return b; if(a.back()==L'\\'||a.back()==L'/') return a+b; return a+L"\\"+b; }
std::wstring FileNameOf(const std::wstring& p){ size_t i=p.find_last_of(L"\\/"); return i==std::wstring::npos?p:p.substr(i+1); }
std::wstring ParentOf(const std::wstring& p){ size_t i=p.find_last_of(L"\\/"); return i==std::wstring::npos?p:p.substr(0,i); }
static std::wstring L_(std::wstring s){ for(auto& c:s) c=towlower(c); return s; }
bool IEquals(const std::wstring& a, const std::wstring& b){ return L_(a)==L_(b); }
bool IStartsWith(const std::wstring& s, const std::wstring& p){ return L_(s).rfind(L_(p),0)==0; }
bool CopyFileReplace(const std::wstring& a, const std::wstring& b){ std::string d; return ReadFileBytes(a,d)&&WriteFileBytes(b,d); }
bool DeleteDirRecursive(const std::wstring& d){ std::string c="rm -rf '"+U(d)+"'"; return system(c.c_str())==0; }
std::wstring ExeDir(){ return L"/tmp/gbharness"; }
AppConfig& Cfg(){ static AppConfig c; return c; }
std::wstring StorageDir(){ return Cfg().storageDir.empty() ? L"/tmp/gbharness/storage" : Cfg().storageDir; }
std::wstring ImporterDir(const GameDef& g){ return JoinPath(JoinPath(StorageDir(), L"Importers"), g.importer); }
std::wstring ModsDir(const GameDef& g){ return JoinPath(ImporterDir(g), L"Mods"); }
const wchar_t* TT(const char*, const wchar_t* vi, const wchar_t*){ return vi; }
void Log(LogLevel, const wchar_t* fmt, ...){ va_list a; va_start(a,fmt); wchar_t b[2048]; vswprintf(b,2048,fmt,a); va_end(a); std::wcerr<<L"LOG "<<b<<L"\n"; }
}
struct FH { DIR* d; std::string dir; };
HANDLE FindFirstFileW(const wchar_t* pat, WIN32_FIND_DATAW* fd){ std::string p=U(pat); std::string dir=p.substr(0,p.rfind('/')); DIR* d=opendir(dir.c_str()); if(!d) return INVALID_HANDLE_VALUE; auto* h=new FH{d,dir}; if(!FindNextFileW(h,fd)){ closedir(d); delete h; return INVALID_HANDLE_VALUE;} return h; }
BOOL FindNextFileW(HANDLE hh, WIN32_FIND_DATAW* fd){ auto* h=(FH*)hh; dirent* e=readdir(h->d); if(!e) return 0; std::wstring n=Utf8ToW(e->d_name); wcsncpy(fd->cFileName,n.c_str(),MAX_PATH); struct stat st; stat((h->dir+"/"+e->d_name).c_str(),&st); fd->dwFileAttributes=S_ISDIR(st.st_mode)?FILE_ATTRIBUTE_DIRECTORY:0; return 1; }
BOOL FindClose(HANDLE hh){ auto* h=(FH*)hh; closedir(h->d); delete h; return 1; }
BOOL GetFileAttributesExW(const wchar_t* p, int, void* out){ struct stat st; if(stat(U(p).c_str(),&st)) return 0; auto* a=(WIN32_FILE_ATTRIBUTE_DATA*)out; a->dwFileAttributes=S_ISDIR(st.st_mode)?FILE_ATTRIBUTE_DIRECTORY:0; a->nFileSizeLow=(DWORD)st.st_size; a->nFileSizeHigh=0; return 1; }
static int g_sec=0; static bool g_frozen=true;
void GetLocalTime(SYSTEMTIME* s){ time_t t=time(nullptr)+(g_frozen?0:g_sec++); tm* m=localtime(&t); s->wYear=m->tm_year+1900; s->wMonth=m->tm_mon+1; s->wDay=m->tm_mday; s->wHour=m->tm_hour; s->wMinute=m->tm_min; s->wSecond=m->tm_sec; s->wMilliseconds=0; }
BOOL MoveFileW(const wchar_t* a, const wchar_t* b){ return rename(U(a).c_str(),U(b).c_str())==0; }
BOOL MoveFileExW(const wchar_t* a, const wchar_t* b, DWORD){ return MoveFileW(a,b); }
BOOL DeleteFileW(const wchar_t* p){ return remove(U(p).c_str())==0; }
DWORD GetTempPathW(DWORD n, wchar_t* b){ wcsncpy(b,L"/tmp/",n); return 5; }
DWORD GetCurrentProcessId(){ return (DWORD)getpid(); }
int main(){ std::vector<std::wstring> lines; int f=SelftestGbTools(lines); for(auto& l:lines) std::wcout<<l<<L"\n"; std::wcout<<L"failures="<<f<<L"\n"; return f; }
