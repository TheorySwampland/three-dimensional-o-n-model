# 固定热密度下的临界磁响应

**研究定理，推导待复核。** 原 GG 固定处方与同一仿射中心。以[实际热密度约束](dualheat.md#真实热密度约束)的 $r\in\mathcal R$ 为变量，$p(s,H)=P(s)+G(s,H)$，$D=P^*$，$\tau=D'$。写
$$
 \begin{aligned}
     g(r,h)&=\mathcal G(r,hn),&
       a(r,b)&=\mathcal A(r,bn),\qquad |n|=1,\\
     m(r)&=h_*(\tau(r)),&
       \Lambda(r)&=\lambda_{\tau(r)}(r),\\
     E_x(y)&=D(y)-D(x)-\tau(x)(y-x).
 \end{aligned}
$$
$h,b$ 以下取非负值。$m$ 不增，$\Lambda$ 不减，在热折点的斜率区间内采用[两端留数与内部截面](left.md#结论)。在 $\mathcal R$ 任意紧区间中，$\tau$ 是不减的 Lipschitz 函数，记常数为 $L$，这是[热压强的强凸性](../current/strict.md#结论)的逆函数表述。特别
$$
                0\le E_x(y)\le\tfrac12 L (y-x)^2.
$$
这里没有对热压强二阶导数加上界。

## 全局约束

有
$$
  \boxed{\quad
     \Lambda(y)m(x)^2\le 2E_x(y)\le L(y-x)^2,
          \qquad
     |\sqrt{g(y,h)}-\sqrt{g(x,h)}|
                                  \le\sqrt{L/2}\,|y-x| .
        \quad}                                                     \tag{1}
$$
第二式可在任意预定紧区间上使用，$h$ 足够小时 $L$ 用稍大紧区间的常数。在任意给定有界 $h$ 区间上可再增大 $L$。第一式只取 $x,y$ 之间的常数。

事实上由[热斜率的对偶公式 (1)、(3)](dualheat.md#精确小源系数与起压区)，
$$
   \frac12 \Lambda(y)h^2\le g(y,h)
        \le E_x(y)+G(\tau(x),hn).
                                                                    \tag{2}
$$
取 $h=m(x)$ 即得第一式。另一方面 $g(r,h)-D(r)$ 为凹函数。取 $g(x,h)$ 对偶式中任一极小质量 $s$，则 $s\le\tau(x)$ 且
$$
          g(y,h)\le g(x,h)+(\tau(x)-s)(y-x)+E_x(y).
$$
置 $q=\tau(x)-s$。若 $x-q/L$ 在所取区间内，取 $y=x-q/L$，即得 $q^2\le2L g(x,h)$。对小 $h$，$q$ 在紧区间上一致趋零。确实所有极小质量落在固定紧集，因为 $P(s)-sr$ 在两端一致趋于无穷且 $G$ 有 Maxwell 上界，任意极限点只能是零源极小质量 $\tau(x)$。因此上述试值合法，若 $h$ 的给定范围有界也可增大 $L$ 使之合法。沿每段对 $\sqrt{g+\epsilon}$ 作一元积分，用几乎处处 $\partial_r g=q$，再送 $\epsilon$ 至零，得到 (1)。

还保留整数放大
$$
                     g(r,kh)\ge k^2g(r,h)\qquad(k\in\mathbb N,\ k\ge1).
                                                                    \tag{3}
$$
在[热磁联合放大 (1)](parabola.md#联合放大的不等式)取基线 $\tau(r)$，标量质量位移 $u$。从两边分别减去 $k^2ur$ 后对全部 $u$ 取下确界即得。

## 密度轴幂律

设 $r$ 在 $\mathcal R$ 内，存在 $\alpha,\beta>0$ 使对充分小的 $u>0$ 有
$$
              m(r-u)\ge c\,u^\alpha,\qquad
           \Lambda(r+u)\ge c\,u^\beta .                            \tag{4}
$$
则无须其它热正则性即有 $2\alpha+\beta\ge2$。当 $\beta<2$ 时，
$$
    \boxed{\qquad
          c' h^{4/(2-\beta)}\le g(r,h)\le C' h^{2/\alpha}
                           \qquad(0<h\ll1) .
        \qquad}                                                    \tag{5}
$$
上界只需 (4) 第一项，下界只需第二项。约束由 (1) 立即得到。取 $u=(h/c)^{1/\alpha}$，用 (2) 的 $x=r-u,\ y=r$ 得到上界。下界用 $g-D$ 的凹性，
$$
       g(r,h)\ge\frac14 h^2\Lambda(r+u)-\frac12 L u^2.
$$
取 $u=\delta h^{2/(2-\beta)}$ 且 $\delta$ 固定充分小，即得下界。

更精确地，对 $0<\alpha<1$，只用 (4) 第一项就有
$$
        g(r+u,h)\le C h^2\left(u^{2-2\alpha}
                                            +h^{2/\alpha-2}\right)
                       \quad (0\le u,h\ll1).                       \tag{6}
$$
当 $u\le h^{1/\alpha}$ 时，用同一 $x$ 和 $y=r+u$ 于 (2)。若 $u>h^{1/\alpha}$，取 $k=\lceil u^\alpha/h\rceil$，对 $kh$ 用前一情形及 (3) 即可。$h=0$ 单独成立。

## 输入匹配时

当 $2\alpha+\beta=2$，(4) 自动给
$$
       m(r-u)\asymp u^\alpha,\qquad
             \Lambda(r+u)\asymp u^\beta.
$$
反向来自 (1)。在 $r$ 处 $m(r)=\Lambda(r)=0$ 由 (5) 即得。此时令 $p=2/\alpha$，则在所有小的 $u,h,b\ge0$，
$$
 \boxed{\begin{aligned}
        g(r+u,h)&\asymp h^2 u^\beta+h^p,\\
        a(r+u,b)&\asymp\min\{b^2u^{-\beta},b^{p/(p-1)}\},\\
        a(r-u,b)&\asymp u^\alpha b+b^{p/(p-1)},\\
        g(r-u,h)&=0\quad (h\le c' u^\alpha),\\
        g(r-u,h)&\asymp h^p\quad (h\ge C' u^\alpha).
 \end{aligned}}                                                     \tag{7}
$$
零参数按连续值取。正侧第一式下界把 (5) 的单调延拓与 (2) 的下界取大者。负侧在 $h\ge C'u^\alpha$ 用 (1) 的平方根界和 (5)，其它只需单调性和平台。两处取磁共轭，正侧下界试小常数乘 $\min\{bu^{-\beta},b^{1/(p-1)}\}$，负侧下界分别试平台与小常数乘 $b^{1/(p-1)}$。上界由上述 $g$ 的下界，负侧可分 $h$ 在 $C'u^\alpha$ 左右两段。只用小 $h$ 即可，因为对某一充分小的固定 $h_0>0$ 已有共同正的 $g(r\pm u,h_0)/h_0$ 下界，磁共轭在 $b\to0$ 时可限在该段。

在较低热密度一侧还必有
$$
                 \tau(r)-\tau(r-u)\asymp u .                      \tag{8}
$$
确实取固定 $0<\epsilon<1$，由 (1)、
$$
 \begin{aligned}
        c_0\epsilon^\beta u^2
           &\le E_{r-u}(r+\epsilon u)\\
           &\le (1+\epsilon)u[\tau(r)-\tau(r-u)]
                                  +\tfrac12 L\epsilon^2 u^2 .
 \end{aligned}
$$
因 $\beta<2$，先取充分小的固定 $\epsilon$ 即得下界。上界由 Lipschitz 性给出。特别 $r=P'_-(\tau(r))$。又对 $t=\tau(r)$，
$$
          h_*(t-v)\asymp v^\alpha,\qquad
          P(t-v)-P(t)+vr\asymp v^2 .
$$
前一项用 (8) 及连续不减的 $\tau$ 逐一取到各个 $t-v$。后一项将 (8) 反解为 $r-P'_\pm(t-v)\asymp v$ 再积分。

当 $\alpha=\beta=2/3$，(5) 给固定热密度压力与 $h^3$ 同阶。普通质量下的压力是否也与 $h^3$ 同阶，还需考察热密度较高的一边，见[允许热密度响应时的换算](releaseheat.md)。
