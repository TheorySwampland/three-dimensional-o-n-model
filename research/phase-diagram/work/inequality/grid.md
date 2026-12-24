# 二行插值多项式在有限格点上的乘法

研究推导，待复核。下文给出[双副本串联](jack.md)所需的有限代数。形式与 [Koornwinder 的 BC 型插值多项式](https://www.mat.univie.ac.at/~slc/wpapers/s72koorn.pdf)及 [Chen 与 Sahi 讨论的乘法系数](https://arxiv.org/abs/2403.02490)有关。为避免把其它参数区域的正性移到本题，以下直接给出所用二行公式的推导。

## 格点与递推

固定非负整数 $m$ 和实数 $\gamma>0$。记
$$
       z_s=s(m+2\gamma-s),\qquad M=\lfloor m/2\rfloor,\qquad
       B_s=(X-z_s)(Y-z_s),\qquad
       b_n=\frac{n(n+2\gamma-1)}{(n+\gamma)(n+\gamma-1)}
       \quad(n\ge1).
$$
在每个非负整数起点 $s$ 定义行多项式 $P_n^{(s)}$，
$$
\begin{aligned}
 P_0^{(s)}&=1,\qquad P_1^{(s)}=X+Y-z_s-z_{\gamma+s},\\
 P_{n+1}^{(s)}&=(X+Y-z_s-z_{\gamma+s+n})P_n^{(s)}
                    -b_n B_s P_{n-1}^{(s+1)}\quad(n\ge1).            \tag{1}
\end{aligned}
$$
对 $r\ge d\ge0$ 定义
$$
             P_{r,d}^{(s)}=\left(\prod_{i=s}^{s+d-1}B_i\right)
                                                    P_{r-d}^{(s+d)}.
$$
省略起点时默认 $s=0$。于是 $P_{r,0}=P_r$。格点集为
$$
         G_s=\{(z_{\gamma+u},z_v):s\le v\le u\le M,\ u,v\in\mathbb Z\}.
$$
在 $G_s$ 上令 $\mathcal C_s$ 为 $0\le d\le r\le M-s$ 的 $P_{r,d}^{(s)}$ 的非负线性组合。下文将证
$$
                    \boxed{\mathcal C_s\mathcal C_s
                                        \subseteq\mathcal C_s.}      \tag{2}
$$

## 格点平移

定义 $\delta_s=z_{s+1}-z_s$，$\tau_n^{(s)}=b_n(z_{\gamma+s+n}-z_s)$。恒有
$$
                     P_n^{(s)}=P_n^{(s+1)}
                                  +\tau_n^{(s)}P_{n-1}^{(s+1)}
                              \qquad(n\ge1).                         \tag{3}
$$
首先 $n=1$ 由 $b_1(z_{\gamma+s+1}-z_s)=\delta_s+\delta_{\gamma+s}$。再将 (1) 在 $s,s+1$ 的两式相减，对 $n,n-1$ 次项用归纳假设。利用
$$
              B_s-B_{s+1}=\delta_s(X+Y-z_s-z_{s+1}),
$$
将 $X+Y$ 乘 $P_{n-1}^{(s+1)}$ 的项用 (1) 展开。$P_{n-1}^{(s+1)}$ 的系数为 $\delta_s(\tau_n^{(s)}-b_n(z_{\gamma+s+n}-z_s))=0$。$B_{s+1}P_{n-2}^{(s+2)}$ 的系数为
$$
             (\tau_n^{(s)}-b_n\delta_s)b_{n-1}
                        -b_n\tau_{n-1}^{(s+1)}=0
$$
（$n=1$ 没有这一项）。余下 $P_n^{(s+1)}$ 的系数为
$$
              \delta_s+\delta_{\gamma+s+n}+\tau_n^{(s)}-b_n\delta_s
                         =\tau_{n+1}^{(s)},
$$
最后一步代入二次式 $z_s$ 即得。

在格点 $(z_{\gamma+u},z_v)\in G_s$ 上，若 $n>u-s$，则 $P_n^{(s)}=0$。确实在 $s=v$ 时 $B_s=0$，由 (1) 得 $P_n^{(s)}=\prod_{j=0}^{n-1}(X-z_{\gamma+s+j})$。再由 (3) 逐步向前推到所需 $s$。因此若 $r>u-s$ 或 $d>v-s$，则 $P_{r,d}^{(s)}=0$。后一个条件直接由 $B_v$ 给出。此外 $n\le M-s$ 时 $\tau_n^{(s)}\ge0$，因为 $z_t$ 在 $[0,M+\gamma]$ 不减。

## 两行分别相乘的显式公式

先只取两条单行。以下恒等式是多项式恒等式。在 $r\ge d\ge0$ 时，
$$
       \boxed{\qquad P_r P_d=
             \sum_{\substack{u\ge r,\ 0\le v\le d\\u+v\le r+d}}
                   C_{r,d}^{u,v}(m) P_{u,v} .\qquad}                \tag{4}
$$
写 $h=r+d-u-v$，$(a)_k$ 为升阶乘。系数为
$$
 C_{r,d}^{u,v}(m)=
    \frac{r!\,d!\,(m-r-d+1)_h}{(u-r)!(u-d)!\,h!}
    \frac{(\gamma)_v(2\gamma+u-v)_v}
         {v!(\gamma+r-v)_v(\gamma+d-v)_v(\gamma+u-v+1)_v}.           \tag{5}
$$
下标在范围外取零。一般起点 $s$ 时，将所有上标同时移至 $s$ 且把 (5) 的 $m$ 换成 $m-2s$ 即可，因为 $z_{s+t}-z_s=t(m-2s+2\gamma-t)$。特别地，$r,d\le M-s$ 时各系数非负。

证明按较短行 $d$ 的长度归纳。$d=0$ 直接成立，$d=1$ 是 (1) 的移项。设 $r\ge d+1$，$d\ge1$。由定义有
$$
 (X+Y)P_{u,v}=(z_{\gamma+u}+z_v)P_{u,v}
                     +P_{u+1,v}+b_{u-v}P_{u,v+1},
$$
$u=v$ 时略最后一项。对 $P_r P_{d+1}$ 的第二因子用 (1)。第一项用上式及 $P_rP_d$ 的归纳公式。第二项含 $B_0P_r P_{d-1}^{(1)}$，先对 $P_r$ 用 (3)，再用起点一的归纳公式。因 $B_0P_{u-1,v-1}^{(1)}=P_{u,v}$，所需等式为
$$
\begin{aligned}
 C_{r,d+1}^{u,v}(m)
   ={}& C_{r,d}^{u-1,v}(m)+b_{u-v+1} C_{r,d}^{u,v-1}(m)\\
      &+(z_{\gamma+u}+z_v-z_{\gamma+d}) C_{r,d}^{u,v}(m)\\
      &-b_d\left[C_{r,d-1}^{u-1,v-1}(m-2)
            +\tau_r^{(0)} C_{r-1,d-1}^{u-1,v-1}(m-2)\right].
\end{aligned}                                                         \tag{6}
$$
各项都落在 (4) 对 $r,d+1$ 规定的范围内。

为给出代数细节，以下将 $h$ 改记为 $r+d+1-u-v$。在一般参数处将 (6) 右侧的五个 $C$ 依次除以左侧，用 (5) 得
$$
\begin{aligned}
 B&=\frac{(u-r)(2\gamma+u-v-1)(\gamma+d)(\gamma+u)(m-u-v+1)}
 {(d+1)(2\gamma+u-1)(\gamma+d-v)(\gamma+u-v)(m-r-d)},\\
 C&=\frac{v(\gamma+d)(\gamma+r-v)(\gamma+u-v+1)(m-u-v+1)}
 {(d+1)(u-d)(\gamma+v-1)(2\gamma+u-v)(m-r-d)},\\
 D&=\frac{h(\gamma+d)}{(d+1)(u-d)(\gamma+d-v)(m-r-d)},\\
 E&=\frac{(u-r)v(\gamma+d-1)(\gamma+d)(\gamma+r-v)(\gamma+u)}
 {d(d+1)(u-d)(\gamma+v-1)(2\gamma+u-1)(\gamma+d-v)},\\
 F&=\frac{hv(\gamma+d-1)(\gamma+d)(\gamma+r-1)(\gamma+u)}
 {rd(d+1)(u-d)(\gamma+v-1)(2\gamma+u-1)(\gamma+d-v)(m-r-d)} .
\end{aligned}
$$
越界项由分子中的 $u-r,v,h$ 给零。特别是 $v=d+1$ 时有 $u=r,h=0$。通分得到
$$
          B+b_{u-v+1}C+(z_{\gamma+u}+z_v-z_{\gamma+d})D
                              -b_d(E+b_r z_{\gamma+r} F)=1 .
$$
[整系数展开](grid.py)仅用形式变量通分检查这一恒等式。先在一般参数处计算，再用原式 (6) 的连续性涵盖中途分母退化的取值。这就证明 (4)。

## 任意两项相乘

自 $s=M$ 向下归纳 (2)。在末端只有常数。若两项都是单行，用 (4) 并去掉首行过长而在格点上为零的项即可。

若第一项有第二行，则它等于 $B_s$ 乘起点 $s+1$ 的对应项。因此只需将另一个因子在 $G_{s+1}$ 上写入 $\mathcal C_{s+1}$。若它是单行，直接用 (3)。若有第二行，则只须说明 $B_s\in\mathcal C_{s+1}$，再用归纳假设。事实上
$$
     B_s=B_{s+1}+\delta_s(X+Y-2z_{s+1})+\delta_s^2,\qquad
     X+Y-2z_{s+1}=P_1^{(s+1)}+z_{\gamma+s+1}-z_{s+1},
$$
各项均满足要求，包括过长而取零的情形。最后把 $B_s$ 乘回。$G_s\setminus G_{s+1}$ 上 $Y=z_s$，两边自动为零。由此得到 (2)。
