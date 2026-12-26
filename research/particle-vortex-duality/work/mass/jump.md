# 把整层逆核移到磁质量处

**研究推导，待复核。** 用[频率判据](response.md)的全格自由 XY 记号。$F_\beta(k)=\sum_n e^{\mathrm i kn}H_n$ 为整层点积核的乘子，$\chi=F_\beta(0)$，$m=m(\beta)>0$，$\xi=1/m$，$a=\lim e^{mn}H_n$。前两节不需热场或临界指数。最后给出一条同时保证临界单位非退化及准确谱底的低频半正定条件。

## 正系数与两条求和式

有非负数 $j_n$，$n\ge1$，使
$$
 \boxed{\begin{aligned}
  F_\beta(k)^{-1}&=\chi^{-1}+\sum_{n\ge1} j_n(1-\cos nk),\\
       \chi^{-1}&=\sum_{n\ge1}j_n(\cosh mn-1),\\
            a^{-1}&=\sum_{n\ge1} n j_n\sinh(mn).
 \end{aligned}}                                                     \tag{1}
$$
这里 $j_n$ 是逆相关矩阵的系数，与自旋角流无关。$j_n e^{mn}$ 不增。定义
$$
        B_\beta(k)=\operatorname{Re}\!\left(F_\beta(k+\mathrm i m)^{-1}\right)
                  =\sum_{n\ge1}j_n\cosh(mn)(1-\cos nk).               \tag{2}
$$
边界处先对倒数作连续延拓，在 $k=0$ 取零。这个乘子是沿时间方向的非负二次型。等价地，把整层协方差的逆矩阵以 $e^{mn}$ 共轭，再取对称部分。无界权只在有限支撑测试上作逐项共轭，(1) 保证新卷积核可和。空间上这是一个对称跳跃核的 Dirichlet 型。

证明写 $z=2(1-\cos k)$、$\alpha=2(\cosh m-1)$。由[整层几何混合](inversion.md#整层谱的原子)，$F_\beta(k)$ 是 $z$ 的 Stieltjes 函数，质量平方参数在 $[\alpha,\infty)$。可能有非负常数项。取倒数，按[正质量逆核 (6)](../../../ising-to-o-n/work/non-gaussianity/spectrum/rank.md#逆核的正质量)保留常数项的证明，有
$$
          F_\beta(k)^{-1}=\chi^{-1}+\gamma z+
                      \int_{[\alpha,\infty)}\frac{z}{z+\lambda}\,d\tau(\lambda),
    \quad \gamma\ge0,\quad \int(1+\lambda)^{-1}d\tau(\lambda)<\infty .
$$
具体地，先用有限正离散测度逼近，每两个相邻负极点之间有一个零点，最靠近原点的极点以右没有零点。倒数的极点留数为负，余项至多一次，斜率非负。以 $z=1$ 控制加权总质量并取弱极限即可。令 $\lambda=2(\cosh\omega-1)$。$(\lambda+z)^{-1}$ 的第 $n$ 个 Fourier 系数为 $e^{-\omega|n|}/(2\sinh\omega)$，故
$$
        j_n=2\gamma\mathbf1_{n=1}
                +\int\frac{\lambda e^{-\omega n}}{\sinh\omega}\,d\tau(\lambda).
$$
这给第一式和单调性，且 $j_n$ 可和。代入 $k=\mathrm i s$，$0<s<m$，用[上端原子给出的一阶展开](pole.md#无条件的边界公式)，
$$
  F_\beta(\mathrm i s)^{-1}\longrightarrow0,\qquad
  -\frac{d}{ds}F_\beta(\mathrm i s)^{-1}\longrightarrow 1/a .
$$
两个级数均可用单调收敛取到边界，得 (1) 余式及 (2)。

固定 $0<k\le1$，因 $j_n\cosh(mn)$ 不增，
$$
  B_\beta(k)\asymp
       \sum_{n\ge1} j_n\cosh(mn)\min\{1,(kn)^2\}.                         \tag{3}
$$
上界直接。下界把非负递减序列写成各前缀指示的正和。$N\le1/k$ 时对 $n\le N$ 逐项比较，$1/k<N\le 8/k$ 只取前 $\lfloor1/k\rfloor$ 项即可。$N>8/k$ 用 $\left|\sum_{n\le N}\cos(kn)\right|\le\pi/k$。特别地，取 $k=m$ 时 $B_\beta(m)\asymp1/\chi$。因此只在这一枚频率给 (2) 的目标上界与给出热磁化率下界同样困难。下文使用更低频，专门读出逆核的长距部分。

## 哪些质量能传到极限

按 (1)，下式是 $[0,\infty]$ 上的概率测度，原格参数标为 $\beta$，
$$
         \zeta_\beta=\chi\sum_{n\ge1}j_n(\cosh(mn)-1)\delta_{mn}.
$$
两项有明确的期望式，
$$
        \frac{m\chi}{a}=\int x\coth(x/2)\,d\zeta_\beta(x),\qquad
        m^2\xi_2^2=\int\frac{x^2}{2(\cosh x-1)}\,d\zeta_\beta(x).        \tag{4}
$$
第一项用 (1)，第二项将第一行在实频零处展开，$\xi_2^2=\sum_n n^2 H_n/(2\chi)$。

假定 $Rm(\beta_R)\to\mu>0$，沿[磁极限列](limit.md)有 $0<\lim\chi/X_R<\infty$。这里 $X_R$ 是临界盒和。取概率谱 $\pi$ 为该页 $\sigma$ 除以总质量再将 $E$ 换成 $E/\mu$，允许 $\infty$ 原子。沿**同一列**有 $\zeta_{\beta_R}\Rightarrow\zeta$，对实数 $k$，
$$
 \left(\int_{[1,\infty]}\frac{E^2}{E^2+k^2}\,d\pi(E)\right)^{-1}
       =1+\int_{[0,\infty]}\frac{1-\cos(kx)}{\cosh x-1}\,d\zeta(x).
                                                                         \tag{5}
$$
在 $x=0,\infty$ 的被积函数分别取 $k^2,0$。事实上在 (1) 代入 $mk$ 乘 $\chi$ 即得，(5) 右边的二阶导数给 $x^2/(\cosh x-1)$ 乘 $\zeta$ 的余弦变换。权在有限 $x$ 处严格正，在无穷为零，由 Fourier 唯一性及总质量即知 $\zeta$ 唯一。

令 $M$ 为可见磁质量，纯接触时约定 $M=\infty$。对 $t\ge0$ 写
$$
       A(t)=\int_{[0,\infty)}\frac{\cosh(tx)-1}{\cosh x-1}\,d\zeta(x),
       \qquad\text{在 } x=0\text{ 取 }t^2 .
$$
本式**排除**无穷点。则
$$
 \boxed{\qquad
      \frac{M}{\mu}=\sup\{t\ge0:A(t)<1\},\qquad
      \pi(\{1\})=
       \begin{cases}
         2\big/\displaystyle\int x\coth(x/2)\,d\zeta(x),
                                 &\zeta(\{\infty\})=0,\\
         0,                       &\zeta(\{\infty\})>0 .
       \end{cases}
 \qquad}                                                              \tag{6}
$$
第一行分母无穷时比值取零，$x\coth(x/2)$ 在零处取二。

确实 (5) 在 $k=\mathrm i t$、$0\le t<1$ 时，左边取倒数后给
$$
     \sum_{l\ge0}t^{2l}\int E^{-2l}\,d\pi(E)
                         =\sum_{j\ge0}A(t)^j .
$$
两边均为非负系数的幂级数，在原点附近的相等来自 (5) 的解析延拓。故作为级数收敛半径检验可使用任意 $t\ge0$，包括发散值。左边临界半径为 $M/\mu$，右边有限当且仅当 $A(t)<1$。对第二式，令 $t\uparrow1$，左边乘 $(1-t^2)$ 后趋于 $\pi(\{1\})$，因为支撑在 $[1,\infty]$。右边用 $A(1)=1-\zeta(\{\infty\})$。若 $A(1)=1$，则 $(1-A(t))/(1-t)$ 由凸性单调趋于 $A'(1-)=\int x\coth(x/2)\,d\zeta(x)$，证毕。

因此 $M>\mu$ 当且仅当 $\zeta$ 在无穷点有正原子且有限部分有某个正指数矩。必要性由 $A(t)<1$ 对某个 $t>1$，充分性由 $A$ 在一的右连续性。特别地，$\zeta_{\beta_R}$ 在有限半轴上紧已足够给 $M=\mu$，不要求一阶矩一致有界。即使原格第一式 (4) 的分母原子相对消失，极限仍可能保留原子，因为 (6) 只读弱极限的一阶矩。

## 一项低频半正定比较

以下用临界[轴谱代表](response.md) $F_c$，$F_c(k)\asymp X_{1/k}$。一个待证条件是对所选列
$$
     \boxed{\quad
         \sup_{l\ge0}\ \limsup_R
            F_c(2^{-l}m)\,B_{\beta_R}(2^{-l}m)<\infty .
     \quad}                                                         \tag{7}
$$
只检查逐一固定的二进偏移倍率，无须对单一格距先逼近零频。更强的条件是对靠近原点的实频带 $0<|k|\le m$ 有
$$
              \operatorname{Re}F_{\beta_R}(k+\mathrm i m)^{-1}
                         \le C F_c(k)^{-1}.
$$
这是 (2) 乘子与临界逆层算子的半正定比较。检验 $j_n(\beta_R)\cosh(mn)\le Cj_n(c)$ 逐项成立也足够，这里临界 $j_n(c)$ 是 $F_c$ 的倒数在零处无常数项时的同种系数。其存在由同一 Stieltjes 逼近和 $X_r\to\infty$ 保证。并未从 Ginibre 直接得出这些比较。

假设 $Rm\to\mu>0$，临界格距列有[双向复返](../../../ising-to-o-n/work/non-gaussianity/selection/return.md)，临界位移盒和记 $M_c(t)$，$M_c(t)=t^{\lambda+o(1)}$ 于无穷，$\lambda>0$。则 (7) 同时给出
$$
             \chi\asymp_\mu X_R,\qquad M=\mu .
$$
若 $\lambda>1$，还得到 $\pi(\{1\})>0$。由 (3) 的 $k=m$ 立即得第一项。对每个固定 $l\ge0$，用 (3) 对 $x\ge2^l$ 的项保留 $\min$ 因子一，得
$$
   \limsup_R\zeta_{\beta_R}([2^l,\infty])
       \lesssim_\mu \limsup_R\frac{X_R}{X_{2^l/m}}
       \lesssim_\mu \frac1{M_c(2^l/\mu)} .
$$
这里允许取整，因 $M_c$ 连续且临界原格有固定倍率比较。用开集界得到 $\zeta((2^l,\infty])$ 有相同上盖。于是无逃逸，$\lambda>1$ 时 $\sum_l2^l/M_c(2^l/\mu)<\infty$，$x\coth(x/2)$ 也可积。代入 (6) 即得声明。若热磁化率比较已由其它途径取得，实际上只需 $l\to\infty$ 时 $\limsup_R\chi B_{\beta_R}(2^{-l}m)\to0$ 即可得 $M=\mu$。
