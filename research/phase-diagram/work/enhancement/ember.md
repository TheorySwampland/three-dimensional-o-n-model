# 纯热臂上移动标记的方程

研究推导，待复核。取[接触标记的纯热边](rind.md)的极小图和比值 $r<1$。令 $e$ 是从 $a$ 出发的一条热边，时间 $t_0>0$。暂把它换成时间 $t>0$，其它边不动。在 $0\le x\le t$ 的边内点取新标记 $a_x$，与 $a$ 的弧长为 $x$。记
$$
 \begin{aligned}
       A_x&=s_{a_x}\cdot s_b,\qquad B=s_c\cdot s_d,\\
       g(t)&=\langle B\rangle_t,\qquad
       \widehat g(x,t)=\langle A_x B\rangle_t/\langle A_x\rangle_t,\qquad
       R(x,t)=\widehat g(x,t)/g(t).
 \end{aligned}
$$
有
$$
       \boxed{\quad
           \partial_x R(0,t_0)=0,\qquad
           \partial_x^2 R(0,t_0)=-4r(\log g)'(t_0) .
              \quad}                                                 \tag{1}
$$
因而在每条接触第一对标记的边上，增大热时间对另一对的二点作用非正。若为零，$g$ 必在 $t_0$ 取得**严格局部极大**，且 $\widehat g(0,t)$ 在该点相应阶数的变化系数非负。特别不允许 $g$ 在附近恒定。这里未排除严格负导数，也未排除上述局部极大。

## 公用的向后热方程

令 $F(x,t),F_B(x,t)$ 是插入 $A_x,\ A_x B$ 的未归一配分，$d=N-1$。在 $x=0,t=t_0$ 附近，两者都实解析且满足
$$
              (\partial_x^2+2\partial_x+4\partial_t-d(d-2))F=0.       \tag{2}
$$
设 $L$ 为单位球面 Laplace，$M$ 是任一一次坐标乘法。核中的这一段写成 $e^{xL} M e^{(t-x)L}$。在球谐分解中，$M$ 只连接次数相差一的两项，因一次坐标乘齐次调和多项式可拆成高一次的调和项与平方模乘低一次的调和项。令 $\lambda_j=j(j+d-1)$，当 $l=j\pm1$ 时直接有
$$
       (\lambda_j-\lambda_l)^2+2(\lambda_j-\lambda_l)
                                      -4\lambda_j-d(d-2)=0.
$$
每项含指数 $\exp[-t\lambda_j+x(\lambda_j-\lambda_l)]$，故满足 (2)。即使 $x$ 的实部稍微为负，一阶增长的差也被二次衰减控制，故级数局部正规，包括端点处所需的微分。其余有限图及 $s_b$ 的坐标可最后积分进来。

在 (2) 中写 $F_B=F\widehat g$，得
$$
      \widehat g_{xx}+(2+2F_x/F)\widehat g_x+4\widehat g_t=0.
                                                                    \tag{3}
$$
在 $(0,t_0)$，$R_x=0$ 来自[标记端分部](rind.md#标记端)，$R_t=0$ 是热时间的内点极小条件。代入 (3) 即得 (1)。

## 导数为零的情形

记 $y=t-t_0$，在 $(x,y)=(0,0)$ 考察 Taylor 展开，$x$ 权一，$y$ 权二。恒有
$$
               \widehat g(x,t)-rg(t)\ge0
                        \qquad(0\le x\le t,\ t>0).                   \tag{4}
$$
若 $\widehat g-rg(t_0)$ 不恒零，则其加权首项为
$$
                a P_j(x,y),\qquad
             P_j(x,y)=\exp[-(y/4)\partial_x^2]x^j ,
                          \qquad a\ne0 .
$$
事实上在 (3) 中，最低次数只由 $\partial_x^2+4\partial_y$ 负责，逐项递推即可。这份多项式对 $x\ge0$ 在固定 $y=1$ 时不可能保持单一符号，除非 $j=1$。对偶 $j\ge2$，它关于方差 $1/2$ 的中心高斯有零均值且为偶函数。对奇 $j\ge3$，它与 $x$ 关于同一高斯正交，乘 $x$ 之后为偶函数。两种正交都可用生成式 $e^{x z-yz^2/4}$ 核对。$j=1$ 已由 $\widehat g_x=0$ 排除。

若 $g$ 在 $t_0$ 附近常值，按 (4) 令 $(x,y)=(\epsilon X,\epsilon^2 Y)$，送 $\epsilon\downarrow0$ 排除上述所有首项。于是 $\widehat g(0,t)=r g(t)$ 对所有 $t>0$ 成立。送 $t\to\infty$ 即是删此边，矛盾于[最少回路数](twig.md#结论)。因此 $g$ 非常值，设
$$
                   g(t)=g(t_0)+c\,y^k+O(y^{k+1}),\qquad c\ne0 .
$$
上述论证还排除了 $j<2k$。按约定，若 $\widehat g-rg(t_0)$ 恒零或 $j>2k$，在下一式取 $a=0$。用 (4) 得
$$
                  a P_{2k}(X,Y)-rc\,Y^k\ge0
                                    \qquad(X\ge0,\ Y\in\mathbb R).
$$
代入 $Y=1$，在 $X$ 上作高斯平均，得 $c<0$。再令 $Y$ 分别取 $\pm1$ 而 $X=0$，若 $k$ 为奇则两端相消，只能均为零。此时 $aP_{2k}(0,1)=rc$。另一方面 $a\ge0$，由固定 $Y$ 送 $X\to\infty$ 可知。

假设现在 $g'(t_0)=0$，则 $k\ge2$。若 $k$ 为奇，必有 $k\ge3,\ a>0$，并且 $P_{2k}(0,1)$ 是该多项式在正半轴的全局最小值。这不可能。令 $n=2k$，$p(X)=P_n(X,1)$。它与所有低于 $n$ 次的多项式正交，故有 $n$ 个简单实根（若变号点不足，乘上这些点的一次因子之积即矛盾）。又
$$
         p''-2Xp'+2n p=0,\qquad
    \frac{d}{dX}\left(p^2+\frac{(p')^2}{2n}\right)
                                =\frac{2X}n(p')^2 .
$$
因此相邻极值从零向右模长严格增加，右侧第二个极值仍为负且比零处更小。故只能 $k$ 为偶数，$g$ 有严格局部极大。并且 $\widehat g(0,t)-rg(t_0)$ 的 $y^k$ 系数为 $aP_{2k}(0,1)\ge0$，低次项全部为零。
