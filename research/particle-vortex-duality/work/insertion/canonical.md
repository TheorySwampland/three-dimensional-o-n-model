# 从真空净流确定大荷扇区和单个绕数原子的主项

**条件定理，研究推导待复核。** 假设三维最近邻零场 XY 在 $\beta_c=\beta_\chi$ 的标准柱曲率一致有界。取 $b\in[\beta_c/2,\beta_c]$，格距 $1/R$，允许 $b$ 依赖 $R$。记
$$
  \mu_R=R m_{\rm ax}(b),\qquad
  \mathcal G_R(s)=R^3 g_b(s/R),\qquad
  \mathcal I_R(x)=\sup_{s\in\mathbb R}(x s-\mathcal G_R(s)).
$$
用整数格边长 $n_0,n_1,n_2$ 的长方环面，以零方向为时间，$W$ 是守恒整数流穿过任一整时间缝的净量。设
$$
       M=n_1 n_2,\qquad V=\frac{n_0 M}{R^3},\qquad
                         x=\frac{R^2 q}{M}.
$$
$V$ 是物理体积，$x$ 为单位物理横面积的整数荷密度。给横截面 $n_1\times n_2$ 取自由或周期边界，以 $E_q^{\rm fr}$、$E_q^{\rm per}$ 表示无限时间方向的相对首能量。

若
$$
         R\to\infty,\quad
         \min_i n_i/R\to\infty,\quad
         \mu_R\le M_0,\quad |x|\le D ,
$$
则对任意这样的整数荷有
$$
  \boxed{\begin{aligned}
          \frac{R^3}M E_q^{\rm fr}
               &=\mathcal I_R(x)+o(1),&
          \frac{R^3}M E_q^{\rm per}
               &=\mathcal I_R(x)+o(1),\\
          -\frac1V\log\Pr(W=q)
               &=\mathcal I_R(x)+o(1).
  \end{aligned}}                                                      \tag{1}
$$
误差对上述 $b,x$ 一致，不要求边长比有界。能量两式只要求 $\min(n_1,n_2)/R\to\infty$。概率式指**单个原子**，不需要先作密度小区间平均，也不要求极限凸函数可微。

## 有限环面的化学势

在 $\min n_i/R\to\infty$ 时，不需质量假设，有
$$
            \frac1V\log\mathbb E
                 e^{s n_0 W/R}=\mathcal G_R(s)+o(1)                  \tag{2}
$$
于 $s$ 的任意紧区间。上界直接在本环面上用[带侧壁的切口盒 (2)](width.md#切出带侧壁的长方盒)。说明如何避免整除条件。固定 $p>1,\epsilon>0$、充分大 $H,K$，取 $K$ 远大于 $H$。时间切成格长在 $[HR,2HR+2]$ 的段，横向两根轴各切成格长在 $[K R,2K R+2]$ 的段。对每段分别取端点为零的非负表，使段内平均一。时间表只在中间三分之一有支撑，横向表取原切口的两个单变量因子。周期拼合后将三向乘积**共同平移并均匀平均**，精确恢复每条时间键上的 $s/R$。

每一平移后钉住所有段端点平面。长方盒的内横宽 $W_1,W_2$ 可以不同，也不必是 $8r+1$。所引证明中，横向盖片数 $O(K^2)$、侧壁盖片数 $O(HK)$、长 $d$ 的固定端曲率 $O(W_1 W_2/d^2)$ 不变。主项仍是[自由侧壁的荷和 (3)](width.md#真正跨越两端的主项)，用矩形自由横截面压强替代方截面。任一有限矩形截面的压强均不超过 $\mathcal G_R$，因为可以将其并排平铺到大自由方截面。用盒体积加权求和，依次令 $\min n_i/R$、$K$、$H$ 趋于无穷，再令 $p\downarrow1,\epsilon\downarrow0$，得 (2) 的上界。实际证明只用了 $R\ge1$ 和 $0<b\le\beta_c$。

下界用[双盖给出的带偏移压强比较 (3)](../../../ising-to-o-n/work/large-charge/conjugate.md#逐荷估计)。时间也可先保留周期长度 $n_0$，每个荷块的幂迹至少为首值的 $n_0$ 次幂，所以
$$
        \frac1V\log\mathbb E e^{s n_0 W/R}
             \ge \mathcal G_R(s)- R^3 (p_{n_0,n_1,n_2}-p_\infty).
$$
其中 $p$ 均为零偏移压强。正转移给其按每方向长度不增，按[临界标准柱与立方压强](../../../ising-to-o-n/work/embedding/cover.md)的比较，
$$
                    0\le p_{n_0,n_1,n_2}-p_\infty
                                  \le C(\min_i n_i)^{-3}.
$$
常数可统一于升温列。具体可在双盖各步用[零偏移代价 (4)](../../../ising-to-o-n/work/embedding/cover.md#横向加倍下的概率比较)及[锁一层的绕数方差界](../../../ising-to-o-n/work/continuity/winding.md#全部指数矩与固定端曲率)，固定比例周期的方差由升温后不增的标准柱曲率一致控制。先从不超过最短边的最大二幂立方体算起，按立方体积倒数作几何求和。由此得 (2)。

## 取凸共轭和单个原子

将 (2) 的时间长度单独送到无穷，得到无限时间、周期横向柱的增压
$$
           \mathcal G_R^{\rm per}(s)=
                 \frac{R^2}M\sup_q(sq-R E_q^{\rm per})
                          =\mathcal G_R(s)+o(1).
$$
自由矩形柱的相同公式也有此结论。上界用平铺至大自由方柱，下界将宽 $8\lceil K R\rceil+1$ 的自由小方柱并排铺满该矩形，先令 $\min(n_1,n_2)/R\to\infty$，再由[有限横宽一致逼近 (1)](width.md)令 $K\to\infty$。

为使上确界留在紧区间，在 $\mu_R\le M_0$ 下用[非零区下界 (1)](../thermal/chemical.md#零区外的统一下界)。固定充分大的 $S=S(D,M_0)$，对所有充分大 $R$ 均有 $\mathcal G_R(S)>(D+1)S$。故上面两种有限横截面的增压在 $S$ 也都超过 $D S$。三者都是凸偶函数且在零为零，所以当 $|x|\le D$，求其共轭只需 $|s|\le S$。由[整数荷能量凸性](../../../ising-to-o-n/work/lee/spectrum.md#傅里叶系数与凸性)，在格点密度 $x=R^2q/M$ 处有限横截面的共轭精确等于 $R^3 E_q/M$。这就证明两条能量公式。

在 (2) 以 $|s|\le S$ 作指数上界得
$$
             -V^{-1}\log\Pr(W=q)\ge\mathcal I_R(x)-o(1).
$$
另一方面保留相应荷块的一枚首态，并用[横向凸共轭给出的逐原子下界 (2)](../../../ising-to-o-n/work/large-charge/conjugate.md#逐荷估计)，得到
$$
             -V^{-1}\log\Pr(W=q)
                    \le\mathcal I_R(x)+R^3(p_{n_0,n_1,n_2}-p_\infty).
$$
这完成 (1)，也说明为何不需要排除可能的压强折点。

## 大荷在本身的长度单位上读数

令 $n_0=n_1=n_2=m$，$q\to+\infty$，$m/\sqrt q\to\infty$，且 $(m/\sqrt q)m_{\rm ax}(b)$ 有界。在 (1) 选取 $R=m/\sqrt q$，就有
$$
 \boxed{\quad
    \frac{m E_q^{\rm fr}}{q^{3/2}},\quad
    \frac{m E_q^{\rm per}}{q^{3/2}},\quad
    \frac{-\log\Pr(W_m=q)}{q^{3/2}}
                     \quad\text{各自等于}\quad
             \mathcal I_{m/\sqrt q}(1)+o(1).
          \quad}                                                      \tag{3}
$$
因此大荷系数可以在另一格距列 $1/R=\sqrt q/m$ 上通过[全格紧支真空流](recover.md#连续极限唯一决定热力学曲线)读出。若那一列有真空净流极限 $Y$，其压强为 $\mathcal G_Y$，则 (3) 的共同极限是 $\mathcal G_Y^*(1)$。这里与 $m$ 同时变动的荷所用物理标尺已经改变。

另一用法是先固定荷再取连续极限。令格距为 $1/m$，$m\,m_{\rm ax}(b)\le M_0$，假设同一列的全格真空流有极限 $X$。若立方环面绕数在该列或再取列有分布极限 $W_*$，则
$$
             \boxed{\quad
                  -\log\Pr(W_*=q)=\mathcal G_X^*(q)+o(q^{3/2})
                              \qquad(q\to+\infty).
                     \quad}                                          \tag{4}
$$
先在同列对于每个固定 $q$ 取 $m E_q^{\rm fr}$ 或 $m E_q^{\rm per}$ 的极限，也有相同的大荷主项。确实有精确的单位换算
$$
      \mathcal G_{m/\sqrt q}(s)=q^{-3/2}\mathcal G_m(\sqrt q\,s),
           \qquad
       \mathcal I_{m/\sqrt q}(1)=q^{-3/2}\mathcal I_m(q).
$$
对于固定 $q$，$\mathcal I_m(q)\to\mathcal G_X^*(q)$，由[紧区间收敛 (3)](recover.md#连续极限唯一决定热力学曲线)和上面的紧区间取共轭即可。若 (4) 或任一能量结论失败，取失败的 $q_j\to\infty$，逐个选原列中足够大的 $m_j$，使 $m_j/\sqrt{q_j}\to\infty$ 且固定荷近似误差可忽略，再用 (3) 即矛盾。每个固定荷的极限概率为正，因逐原子下界和压强余项一致有界。绕数本身的紧性由锁一层的方差界给出。固定荷能量的有界性可由同一周期共轭上界及[小截面横向拼合](pipe.md#对荷的估计)得到。

特别在临界温度，若全格真空连续流尺度不变，则 $\mathcal G_X(s)=c_*|s|^3$，(4) 及上述能量公式右侧均为
$$
                    \frac{2}{3\sqrt{3 c_*}}q^{3/2}+o(q^{3/2}).
$$
这里只处理自由或周期的平面方截面和单方向绕数，未识别球面径向态的标度维数。
