# 两段支链的角增压斜率

**研究推导，待复核。** 在有限无自环图上取圆周角图，给任意实反对称表作虚角偏移。各无向边强为正。写 $Z_u,Z_0$ 为有、无偏移配分，$a=\log Z_u-\log Z_0$。某个点只连两条边，强度为 $k,c$，记
$$
             L_k=\partial_{\log k}a,\qquad L_c=\partial_{\log c}a .
$$
这两个量是偏移前后该边正反两种箭头**总数均值之差**，由[合并无向图](../center/exchange.md#半径平方的单纯形)非负。以下各常数均不读图的大小、其余边强或偏移表。

## 单向计数的尾

对任意一条边的一种指定箭头，令 $N$ 为它的个数。则在任一偏移下，
$$
  \operatorname{Var}N\le\mathbb E N,\qquad
          \mathbb E e^{v N}\le\exp[(e^v-1)\mathbb E N]\quad(v\ge0).    \tag{1}
$$
删去这一种箭头后，记余图使两个端点的散度为 $m,-m$ 而其它点为零的权和为 $P_m$。有 $P_m^2\ge P_{m-1}P_{m+1}$。确实把两份余图每一类箭头的个数相加并给副本编号。给定合并结果，该编号图的每一枚箭头要选归入第一或第二份，阶乘权是公共因子乘选择数。对归第一份者保留方向，其余反向。新散度就是原来两份散度之差。两端都为零差的选择数至少是两端为 $2,-2$ 差的选择数。为看这一点，对每枚编号箭头取一次 $x_i+x_j$，变量指新箭头的头。乘积在所有变量虚部严格正时无零点。固定其它点应有的头数取系数，余下的二元齐次多项式仍实稳定或恒零，由连续偏导、变量趋于零和 Hurwitz 得到。其系数列对称，因为反转全图交换两端偏离半度的量。将一个变量取一，所得一元式实根且系数非负，故中心系数最大。这证明所称比较。支撑无内部空隙也可由在正流上依次减去一条源到汇的路得到。

$N=m$ 的权因此为 $w^m P_m/m!$，其中 $w>0$。将概率乘 $N/\mathbb E N$ 后的 $N-1$ 与原变量比较，密度比不增，故均值不增，得方差界。零均值时直接成立。在指数倾斜下重复方差界，先对均值再对对数矩母函数积分即得 (1)。

写 $M_k$ 为一份箭头表在 $k$ 上的总数，$m$ 为度二点两侧共同的有符号净流。由 (1) 及 Cauchy，
$$
   \operatorname{Var}M_k,\ \operatorname{Var}m\le2\mathbb E M_k,
      \qquad \mathbb E e^{vM_k}
                  \le\exp[(e^{2v}-1)\mathbb E M_k/2].                 \tag{2}
$$
还用一条局部比较。同时把 $k,c$ 乘 $z>0$，则
$$
              |\partial_{\log z}\mathbb E M_k|\le4\mathbb E M_k .     \tag{3}
$$
导数为 $\operatorname{Var}M_k+\operatorname{Cov}(M_k,M_c)$。给定一条边的净流为 $l$ 后，总数均值为
$$
         \psi_d(l)=d I_{|l|}'(d)/I_{|l|}(d)
                 =|l|+d I_{|l|+1}(d)/I_{|l|}(d)
$$
其中 $d$ 为该边当前强度，$I_j$ 为修正 Bessel 函数。不同边所增的双向对数在给定净流后独立，所以协方差中的第二项可换成 $\psi_{zc}(m)$。该函数作为整数 $m$ 的函数是 $1$-Lipschitz。事实上 $I_{j+1}(d)/I_j(d)$ 随 $j\ge0$ 不增，由 Poisson 差的概率列对数凹即得。这里卷积保持对数凹可由两个 Toeplitz 矩阵的二阶子式公式证明，分别取 Poisson 和其反序，先截断再取极限。另一方面该比值随 $d$ 增大，因为由角积分的 Beta 形式，它是 $[-1,1]$ 上密度正比于 $e^{dx}(1-x^2)^{j-1/2}$ 时 $x$ 的均值，亦可展开指数逐项积分核对。两条单调性分别给 $\psi_d(j+1)-\psi_d(j)\le1$ 及非负。取独立副本相减可得 $\operatorname{Var}\psi_{zc}(m)\le\operatorname{Var}m$，用 (2) 得 (3)。

## 强键的斜率

有绝对常数 $b_0,C_0,\kappa>0$，使 $c\ge C_0$、$0<k\le c^{1/4}$ 时
$$
 \boxed{\quad
       L_k-L_c\ge b_0\min(L_k,c)-C_0e^{-\kappa\sqrt c}.
          \quad}                                                    \tag{4}
$$
还总有 $L_c\le L_k$ 当 $c\ge k$。

合并偏移与普通箭头表，记两段的合并总数为 $n,l$。按[双重定向](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)，给定合并图的一套定向以原偏移的一半倾斜。设这套定向在该支链上的净流期望为 $h$。同一段的各编号副本可交换，且两段的净流相同。于是
$$
                   L_k=\mathbb E(h^2/n),\qquad L_c=\mathbb E(h^2/l),
                                                                    \tag{5}
$$
零分母处取零。固定所有其余边数，把合并图概率乘 $h^2$ 后，除去 $(k/2)^n(c/2)^l/(n!l!)$，余下因子在 $n,l$ 交换下不变。确实一套定向的净流为 $m$ 时，该处选择数为
$\binom n{(n+m)/2}\binom l{(l+m)/2}$，倾斜只看净流。由 (5) 配对 $n<l$ 和 $n>l$ 即得大小比较。

先取 $L_k\le\sqrt c$。普通图在 $k$ 上的总数均值至多为 $k$，用实角积分求导即可。故 $n$ 的均值至多 $\sqrt c+2k$，由 (2) 可删去 $n>10\sqrt c$，付 $\mathbb E[n\mathbf1_{\{n>10\sqrt c\}}]\le C e^{-\kappa\sqrt c}$。又 $l$ 至少含普通图的一份次数。该份次数的负指数矩在参数 $-1$ 处至多为 $I_0(c/\mathrm e)/I_0(c)$，因为固定净流后 $I_j/I_0$ 随耦合不减，由上节各相邻比值的单调性得到。由圆周积分有 $I_0(y)\asymp e^y/\sqrt{1+y}$，故 $l<c/4$ 的概率指数小。在留下的部分 $n/l\le40/\sqrt c$，其余用 $h^2/l\le n$。这就得到 (4) 的第一种情形。

再取 $L_k>\sqrt c$。由 $\psi_c$ 的表达式及 Bessel 微分方程，
$$
    |m|\le\psi_c(m)\le \sqrt{m^2+c^2},\qquad \psi_c(0)\ge c-C .
$$
中间上界用 $c\partial_c\psi_c=m^2+c^2-\psi_c^2\ge0$，左侧正是给定净流后的方差。最后一项对 $1-\cos\theta$ 乘 $e^{c\cos\theta}$ 积分即可。于是
$$
       L_k-L_c\ge (2-\sqrt2)\mathbb E_u\min(|m|,c)-k-C ,
$$
其中 $\mathbb E_u$ 指一份偏移图。因 $\psi_k\le |m|+k$，有 $\mathbb E_u|m|\ge L_k-k$，且由 (2) 得 $\mathbb E_u m^2\le\mathbb E_u M_k^2\le C L_k^2$。由 Cauchy，$|m|\ge L_k/4$ 的概率有绝对正下界。此时 $k+C=o(\sqrt c)$，所以 (4) 成立。
