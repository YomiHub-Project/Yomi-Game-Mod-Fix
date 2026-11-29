#pragma once
#include <cwchar>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
typedef unsigned long DWORD; typedef int BOOL; typedef unsigned short WORD; typedef unsigned long long ULONGLONG; typedef long long LONGLONG;
typedef void* HANDLE; typedef struct HWND__* HWND; typedef struct HINSTANCE__* HINSTANCE; typedef struct HICON__* HICON; typedef struct HBITMAP__* HBITMAP; typedef struct HFONT__* HFONT; typedef struct HBRUSH__* HBRUSH; typedef struct HMENU__* HMENU; typedef struct HDC__* HDC;
typedef unsigned int UINT; typedef intptr_t LPARAM; typedef uintptr_t WPARAM; typedef intptr_t LRESULT; typedef wchar_t WCHAR; typedef unsigned char BYTE; typedef long LONG; typedef void* LPVOID; typedef const wchar_t* LPCWSTR; typedef unsigned long long UINT64; typedef int INT;
typedef LRESULT (*WNDPROC)(HWND, UINT, WPARAM, LPARAM);
typedef struct { LONG left, top, right, bottom; } RECT; typedef struct { LONG x, y; } POINT; typedef DWORD COLORREF;
#define MAX_PATH 260
#define WM_APP 0x8000
#define INVALID_HANDLE_VALUE ((HANDLE)(intptr_t)-1)
#define FILE_ATTRIBUTE_DIRECTORY 0x10
#define FILE_ATTRIBUTE_REPARSE_POINT 0x400
#define MOVEFILE_REPLACE_EXISTING 1
#define WINAPI
#define CALLBACK
typedef struct { DWORD dwLowDateTime, dwHighDateTime; } FILETIME;
typedef struct { DWORD dwFileAttributes; FILETIME a,b,c; DWORD nFileSizeHigh, nFileSizeLow, r0, r1; wchar_t cFileName[MAX_PATH]; wchar_t cAlternateFileName[14]; } WIN32_FIND_DATAW;
typedef struct { DWORD dwFileAttributes; FILETIME a,b,c; DWORD nFileSizeHigh, nFileSizeLow; } WIN32_FILE_ATTRIBUTE_DATA;
typedef struct { WORD wYear,wMonth,wDayOfWeek,wDay,wHour,wMinute,wSecond,wMilliseconds; } SYSTEMTIME;
enum { GetFileExInfoStandard };
HANDLE FindFirstFileW(const wchar_t*, WIN32_FIND_DATAW*); BOOL FindNextFileW(HANDLE, WIN32_FIND_DATAW*); BOOL FindClose(HANDLE);
BOOL GetFileAttributesExW(const wchar_t*, int, void*); void GetLocalTime(SYSTEMTIME*); BOOL MoveFileW(const wchar_t*, const wchar_t*);
BOOL DeleteFileW(const wchar_t*); BOOL MoveFileExW(const wchar_t*, const wchar_t*, DWORD); DWORD GetTempPathW(DWORD, wchar_t*); DWORD GetCurrentProcessId();
template<size_t N, class... A> int swprintf_s(wchar_t (&b)[N], const wchar_t* f, A... a){ return swprintf(b, N, f, a...); }
inline long InterlockedIncrement(volatile long* p){ return ++*p; }
