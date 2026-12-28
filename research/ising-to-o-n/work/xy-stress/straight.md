# 直周期中指定两份绕数

**研究推导，待复核。** 三维临界自由 XY，取 W。在[平均错缝](holonomy.md)中，原来放开的横向净位移也可固定。一个后果是可只用**没有错缝的一张周期图**，同时指定时间和一份横向净绕数为一，第三轴绕数不管。这里只读一次边数差或转弯差的条件均值。

## 两张图

取 $R$ 沿二幂，$K$ 固定充分大的正整数。各图第三周期为 $R e_3$。用[有向边表](turn.md)的 $m$，各点出入平衡，权为 $\prod_{x,u}t^{m_x(u)}/m_x(u)!$，$t=\beta_\chi/2$。以 $\Omega=\sum_{x,u}m_x(u)u$ 表总位移。按下表限制前两坐标，在各行分别归一化，以 $E^\circ$ 表期望。

| 型 | 第一周期 | 第二周期 | $(\Omega_1,\Omega_2)$ |
| --- | --- | --- | --- |
| $D$ | $KR(e_1+e_2)$ | $R(e_1-e_2)$ | $((K+1)R,(K-1)R)$ |
| $F$ | $KR e_1$ | $R e_2$ | $(KR,R)$ |

以 $Y_D$ 数第一轴总边数减第二轴总边数，$Y_F$ 数先第一轴后第二轴的有向转弯，方向号相同取正、相异取负，精确约定见[两种读数 (1)](turn.md#两个读数)。则有可由同一族绕数配分给出的 $b_{\tau,R,K}$，使
$$
 \boxed{\quad
         c_K\le b_{\tau,R,K}\le C_K,\qquad
         E^\circ Y_\tau=b_{\tau,R,K}L_X+o_K(1).
       \quad}                                                       \tag{1}
$$
$c_K>0$，$o_K(1)$ 表 $K$ 固定、$R\to\infty$。若 $L_X=0$，则 $E^\circ Y_\tau=O_K(R^{-\eta})$。因此每一型可只检查
$$
                            \limsup_R E^\circ Y_\tau>0              \tag{2}
$$
在任一充分大的固定 $K$ 上。若不指定多大才够用，可要求在一列无界整数 $K$ 上满足 (2)。$D$ 型还有逐表式
$$
                 Y_D=2R+2\sum_x(m_x(-e_1)-m_x(-e_2)).
$$
所以 (2) 也就是第二轴反向步数减第一轴反向步数的均值，在一列宽度上至多 $R-c$，其中 $c>0$。

## 全部横向净位移的格点密度

取 $n=KR$，先用[平均错缝测度](holonomy.md#结论)，$B=w\cdot\Omega/(dR)$ 取值在 $R^{-1}\mathbb Z$。保留 $B=b$ 自动选定唯一的 $k$ 和横向整数绕数 $l$，因为 $b=l+k/R$ 且 $0\le k<R$。记
$$
      H_{R,K}(\alpha)=E e^{i\alpha B}
            =T_{R,K}(\alpha)/T_{R,K}(0),\quad
      J_{R,K}(\alpha)=\frac{E[Y_\tau e^{i\alpha B}]}
                                 {2t^{l_\tau} d K} .
$$
$T_{R,K}$ 用[单位荷的热迹](dispersion.md#零横向动量的热迹)。定义实变量上的插值
$$
   \begin{aligned}
      f(b)&=\frac1{2\pi}\int_{-\pi R}^{\pi R}e^{-i\alpha b} H_{R,K}(\alpha)\,d\alpha,\\
      g(b)&=\frac1{2\pi}\int_{-\pi R}^{\pi R}e^{-i\alpha b} J_{R,K}(\alpha)\,d\alpha .
   \end{aligned}                                                     \tag{3}
$$
两者实，$f$ 偶，$g$ 奇。在格点上恰为
$$
         f(b)=R\,\Pr(B=b),\qquad
        2t^{l_\tau}dK\,g(b)=R\,E[Y_\tau\mathbf1_{\{B=b\}}] .
$$
对每个固定 $K$、固定整数 $j\ge0$，有
$$
 \boxed{\quad
   \sup_b|\partial^j f(b)|\le C_{j,K},\qquad
   \sup_b\left|\partial^j\big(g(b)+L_X f'(b)\big)\right|
                          \le C_{j,K} e^{-c_{j,K}(\log R)^\delta}.
        \quad}                                                       \tag{4}
$$
第二项在 $L_X=0$ 时可换成 $C_{j,K}R^{-\eta}$。确实按[偏移后的板 (2)](dispersion.md#两侧估计)，$w$ 动量零的态有 $\xi=-\alpha$ 于 $|\alpha|<\pi R$。用[标记边的迹式](holonomy.md#平均错缝)，将
$J_{R,K}-i\alpha L_X H_{R,K}$ 乘 $(1+|\alpha|)^{j+2}$ 后仍有 (4) 的误差。因为多项式权按[频率上盖 (1)](dispersion.md#两侧估计)可由 $C e^{R E_a/4}$ 支付，插入本身的误差再用 $e^{R E_a/4}$，剩下至少半份固定比例的热迹。积分即得 (4)，而 $f$ 的界直接由[带权热迹 (4)](dispersion.md#零横向动量的热迹)给出。

于是每个固定 $K$ 都有 $b_0,c_0>0$，使充分大 $R$ 上
$$
               f(b)\ge c_0,\qquad -f'(b)\ge c_0 b
                                     \quad(0\le b\le b_0).          \tag{5}
$$
事实上 $H$ 处处非负且在零点附近有共同正下界，所以 $f(0),-f''(0)$ 有共同正下界，再用 (4)。因 $g+L_X f'$ 为奇函数，在这段上误差还能多乘 $b$。故在 $0<b\le b_0$ 的任何格点上，给定 $B=b$ 后的均值除以 $b$ 都能读到有号系数乘双边有界的正因子。

## 直接取一个完整的横向绕数

给定任意固定 $b_1>0$，则所有充分大 $K$ 上都有
$$
        f(b)\ge c_K>0,\qquad -f'(b)\ge c_K b
                                    \quad (0\le b\le b_1).          \tag{6}
$$
取 $0<a<1$ 且 $a b_1<\pi/3$。对 $|\alpha|\le a$，
$\cos(\alpha b)\ge1/2$ 且 $\alpha\sin(\alpha b)\ge\alpha^2 b/2$。对 $|\alpha|>a$，由带权热迹界，两个积分的绝对值分别至多
$$
                  C_a e^{-c(K-1)a^2},\qquad
                 b C_a e^{-c(K-1)a^2}.
$$
用[零附近下界 (5)](dispersion.md#零横向动量的热迹)，取 $0<\varepsilon<c a^2/2$，在某个与 $K$ 无关的 $[\rho/2,\rho]\subset(0,a)$，$H\ge C^{-1}e^{-K\varepsilon}$。于是内段的正贡献在充分大 $K$ 后严格压住外段。上界由 (4) 和偶性给出。

取 $b_1=1$。$B=1$ 当且仅当 $k=0,l=1$，余下限制恰为本页开头的表。由 (3)–(6)，取
$$
          b_{\tau,R,K}=2t^{l_\tau}d K\,(-f'(1))/f(1)
$$
即得 (1)。这里没有要求两张图的绕数分布有全列极限。筛出两份正绕数时条件均值的符号仍须单独判断。
