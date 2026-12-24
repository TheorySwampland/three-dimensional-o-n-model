# 在整个温区控制正场和零场的二次矩

研究推导，待复核。取三维最近邻单位球面铁磁 $N\ge3$，逆温度在任意正紧区间。用 $T_h(x)$ 记沿 $X$ 的齐次场 $h$ 下横向单轴二点，$h=0$ 时取零场偶周期极限的点积除以 $N$。记
$$
 S_h=\sum_x T_h(x),\qquad \ell(s)=\log(2+s),\qquad
           D(s)=s/\ell(s)^{1/3}.
$$
所有下列常数只依赖温区和 $N$。当 $0\le h\le1$、$s=S_h<\infty$ 时，
$$
        \boxed{\quad
          \sum_x |x|_\infty^2 T_h(x)\le C s^3/\ell(s),\qquad
             \sum_x e^{c |x|_\infty/D(s)} T_h(x)\le C s .
          \quad}                                                    \tag{1}
$$
与[不可和温度上的正场估计](overlap.md)相比，这次允许 $h=0$ 且两点可和，不需要 $M(h)\gtrsim h^{5/11}$。还给出
$$
        \boxed{\qquad
             \sum_x\sqrt{T_h(x)}\le C s^2/\ell(s)^{2/3}.
             \qquad}                                                \tag{2}
$$

## 在另一个齐次场上估计

先设 $s$ 足够大。若 $M(h)\ge s^{-9/10}$ 且 $h>0$，直接用[逐路时间窗 (6)](slice.md#每条路单独扣去常量)。所有分量均可用，由[三个零向量](../anisotropy/null.md)。对 $s^{19/20}\le n\le s^{49/50}$ 的二进数求和时，末项总量至多
$$
                   C s^{2+9/5-57/20}=C s^{19/20}.
$$
其余两项合计至多 $Cs$，故得 (1) 的二次矩界。

现在 $h<s^{-19/10}$，令 $b=s^{-19/10}$。由[场强微分 (2)](average.md#有限图的微分式)及同号矩的幂上界，在有限周期图上对 $S_t=M(t)/t$ 有
$$
             0\le \partial_t(S_t^{-11/5})\le C t^{1/5}.
$$
确实 $-t^2 S_t'= M(t)-tM'(t)\le C M(t)^{16/5}/t$。单调性由同号二阶比较。积分并送体积极限得到
$$
          0\le S_b^{-11/5}-s^{-11/5}\le C s^{-57/25},\qquad
          S_b\asymp s,\qquad s-S_b\le C s^{1-2/25}.                 \tag{3}
$$
固定零场有限行和时的周期收敛见[周期端点与切面](../../../ising-to-o-n/work/periodic-threshold/inverse.md#证明)，正场则由同文 (4)。因此 $M(b)=b S_b\ge c S_b^{-9/10}$，前一段中允许这一固定常数，从而
$\sum |x|_\infty^2 T_b(x)\le C s^3/\ell(s)$。

还要知道换回 $h$ 时两行的平方根之差。按[两背景比较 (4)](../../../ising-to-o-n/work/ising-ii/semicircle.md#两个不同背景的点态比较)，
$$
 \begin{aligned}
    \sum_x\sqrt{T_h(x)T_b(x)}
         &\ge \frac{bS_b-hs}{b-h},\\
    \sum_x\left(\sqrt{T_h(x)}-\sqrt{T_b(x)}\right)^2
         &\le (s-S_b)\frac{b+h}{b-h}.
 \end{aligned}
$$
若 $h\ge b/2$，其实 $M(h)\ge s^{-9/10}/2$，早已能直接估计。其余情形右边至多 $C s^{1-2/25}$。在 $|x|_\infty\le C_1s\ell(s)$ 内用平方差估计，二次矩额外至多
$C s^{3-2/25}\ell(s)^2$。外面用[磁化率尺度的指数尾 (4)](../../../ising-to-o-n/work/periodic-threshold/interior.md#横向核在磁化率尺度的指数尾)，取 $C_1$ 充分大即可。该尾界在有限零场行和时由有限周期过极限也成立。这样得到 (1) 的第一项。$s$ 在有界区间时只用原指数尾，因 $s$ 有统一正下界。

## 更新尾尺度和平方根和

取整数 $d=\lceil A D(s)\rceil$，$A$ 充分大。按[正场切面 (3) 及迭代 (5)](overlap.md#正场尺度)，在 $d/2$ 至 $d-1$ 的某个半径有行和系数不超过 $1/2$，且
$$
       \sum_{|x|_\infty>kd}T_h(x)
                     \le C\, 2^{-k} s^3/(d^2\ell(s))\qquad(k\ge1).
$$
因而
$$
       \sum_x (1+|x|_\infty^2)\,e^{c |x|_\infty/d} T_h(x)
                              \le C s^3/\ell(s).
$$
去掉二次项时，$Q_d$ 内直接用总和，外用同一尾界，给 (1) 的第二项。由加权 Cauchy 及
$$
       \sum_x(1+|x|_\infty^2)^{-1} e^{-c |x|_\infty/d}\le C d ,
$$
得 (2)。

## 任意铁磁外图

设 $\mathcal G$ 为任意有限零场球面铁磁图，在 $Q_R$ 内与原模型一致，仅边界顶点可接到外面。若 $\beta\in\mathcal D_N$，则
$$
       \boxed{\quad
          \sum_{x\in Q_R}\langle s_o\cdot s_x\rangle_{\mathcal G}
                         \ge c R/(\log R)^{2/3}\qquad(R\ge2).
          \quad}                                                    \tag{4}
$$
取正场使 $s=S_h=\epsilon R/(\log R)^{2/3}$，$\epsilon$ 是充分小的固定常数。充分大的 $R$ 上可以取到，且 $h\ge c s^{-11/6}$ 由[弱场下界](average.md)。按[只给内区加场](../../../ising-to-o-n/work/periodic-threshold/interior.md#只给内区加场)比较根均值，原式 (5) 的推导中把体极限上的指数尾换成这里的 (1)，得
$$
  \frac{|m_R(h)-M(h)|}{\sqrt{m_R(h)M(h)}}
         \le \frac C{h R}e^{-cR/D(s)}=o(1).
$$
于是该文 (6) 给出 (4)。所有有界半径可减小常数。特别在周期盒 $\chi_L\ge c L/(\log L)^{2/3}$，这是原来[任意外图估计](../../../ising-to-o-n/work/periodic-threshold/interior.md#结论)的改进。

## 温度方向

令 $F(s)=\ell(s)^{2/3}/s^2$，约定 $F(\infty)=0$。对任意 $0\le h\le1$，有
$$
       \boxed{\qquad
         |F(S_h(\beta))-F(S_h(\beta'))|
                        \le C|\beta-\beta'| .
                  \qquad}                                         \tag{5}
$$
事实上由[平方倒数的证明](../../../ising-to-o-n/work/periodic-threshold/inverse.md#证明)中逐键估计，在正场周期盒上
$$
          |\partial_\beta S_h|
                 \le C S_h\sum_x \sqrt{T_h(x)} .
$$
沿逆温积分后先送体积。固定正场的原指数尾关于温度和大体积一致，故右边直接传到体极限，左边读成端点之差的绝对值。因而体极限 $S_h$ 对固定正场局部绝对连续，代入 (2) 得几乎处处的导数上界 $C s^3/\ell(s)^{2/3}$。再用 $|F'(s)|\le C\ell(s)^{2/3}/s^3$ 得 (5)。$h\downarrow0$ 时 $S_h\to S_0$，可和侧由 (3) 所用微分积分式，不可和侧由弱场下界。因此 (5) 传给 $h=0$，无需把发散集看成区间。

特别 $\beta_0\in\mathcal D_N$，$\beta$ 充分靠近 $\beta_0$ 时，
$$
          S_0(\beta)\ge
          c\,|\beta-\beta_0|^{-1/2}
                      \big(\log(1/|\beta-\beta_0|)\big)^{1/3} .
$$
确实先用 (5) 得到不带对数的幂下界，再代回对数项。$N=3,4$ 的原有[一次倒数](../../../ising-to-o-n/work/phase-diagram/reciprocal.md)更强。
