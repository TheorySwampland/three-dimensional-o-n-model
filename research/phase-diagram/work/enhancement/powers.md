# 三、四分量整星允许任意纵坐标多项式

研究推导，待复核。直接使用[四分量剥腿与整星](peel.md)、[双副本](../anisotropy/replica.md)。本页纵坐标指含有非负场的那一根实轴 $X$。

设 $N=3,4$，有限各向同性球面铁磁图，实际自旋长度为 $\sqrt{q_j}\in(0,1]$，场 $h_j X_j$。$F$ 是全部 $X_j$ 的任意非负系数多项式。只在受测试的点 $i$ 要求 $F$ 关于 $X_i$ 的次数至多 $m$、正强度邻点数至多 $\Delta$ 以及 $h_i+\sum_j J_{ij}\le B$。取任意单位横轴 $Y$，定义
$$
     d_i=\operatorname{Cov}\big(F,(X_i^2+Y_i^2)/q_i\big)
           =\frac{N-2}{N q_i}\operatorname{Cov}(F,X_i^2-Y_i^2) .
$$
则
$$
 \boxed{\quad
      E[X_i\partial_{X_i}F]+h_i\operatorname{Cov}(F,X_i)
        +\sum_j J_{ij}\operatorname{Cov}(F,X_iX_j-(N-1)Y_iY_j)
                   \le C_{B,\Delta,m}\,d_i .
          \quad}                                                    \tag{1}
$$
左边每个带号项都非负。因此 $2q_i|\partial_{q_i} E F|$ 也受同一右端控制。常数不读 $F$ 的总次数及系数大小。$d_i$ 也可换成 $\operatorname{Cov}(F,X_i^2/q_i)$，两者相差常数 $(N-1)/(N-2)$ 的倍数，由横向等价。

## 坐标为多项式时

沿用[剥腿证明](peel.md#任意实坐标字的条件协方差与剥腿)。本点的两种平方比例为 $u,v$，自旋为 $(\sigma\sqrt{q_i u},0,\sqrt{q_i v},0)$，三分量略去最后的零，$\sigma$ 公平。记 $G(u,v)$ 为此图的 $F$ 均值。所有非负系数纵坐标多项式在第一圆周都是非负类，故 $Z^2\partial_u G$、$-Z^2\partial_vG$ 的非负系数证明不变。关于外腿的直接项只须把原来的本点一次项换成 $X_i\partial_{X_i}F$，它仍为非负类。

写 $F=\sum_{r=0}^m X_i^r F_r$，各 $F_r$ 为其余坐标的非负系数多项式。在删去 $i$ 的原图上读 $L=\sqrt{q_i}(h_i+\sum_j J_{ij} X_j)$。用 $\sigma$ 求和，在 $v=0$ 时有
$$
 \begin{aligned}
  \frac{Z(u,0)}{Z(0,0)}(G(u,0)-G(0,0))
      &=\sum_{l\ge1}u^l\frac{\operatorname{Cov}(F_0,L^{2l})}{(2l)!}\\
      &\quad+\sum_{r=1}^m q_i^{r/2}
            \sum_{\substack{k\ge0\\ k+r\ {\rm 偶}}}
                    u^{(k+r)/2}\frac{E[F_r L^k]}{k!}.              \tag{2}
 \end{aligned}
$$
上行沿用[剥腿 (3)](peel.md)中的协方差估计。下行的 $T_k$ 改为 $E[F_r L^k]$。其估计也不变，因为 $E[F_r X_j^2 M]\le E[F_r M]$ 在 $M$ 为实坐标乘积时只需把 $F_r$ 逐项放入该乘积。按 (3) 的求和方法，(2) 的右端在 $u=1$ 的导数至多是自身在一处的值乘 $C_{B,\Delta,m}$，求和多出的 $r/2$ 由 $m$ 支付。

由此[两个端点的短段估计 (4)–(5)](peel.md#先到含场轴再只补很短的横向长度)和[阈值积分 (6)](peel.md#收取端点费用)全部适用。将本点 $X$ 坐标乘 $e^\tau$ 后，直接读数的一阶导数为 $E[X_i\partial_{X_i} F]$。其余项照旧。第一圆周键及 $X_i X_j$ 的响应非负，第二块的响应非正，所以每根横轴都满足 $0\le-\operatorname{Cov}(F,Y_iY_j)\le\operatorname{Cov}(F,X_iX_j)$，即得 (1)。

## 三分量的条件序

此时第一块仍是 $(X,Y)$，第二块只有一根实轴 $Z$。在固定一个绝对坐标的证明中，绕 $X$ 转动仍可使该点位于 $X,Z$ 平面，第一圆周钉在两号，第二块的符号可取公平，因只需作整图共同反号。其余位置的两块平方比例先验为 $\operatorname{Beta}(1,1/2)$。双副本的第二块也可直接用一根实轴的两份公平号得到。具体地，写两份符号为 $\eta,\eta'$，令 $\eta^+=(\eta+\eta')/2$，$\eta^-=(\eta'-\eta)/2$。这对量在四个带号坐标轴点上等概率，任何单项式积分非负。第二块的半和、反序半差与[角版本](../anisotropy/replica.md#逐点展开)一样只产生非负系数，因为绝对值对活动长度递减，符号乘积的半和、反序半差分别取 $\eta^-$ 偶次及奇次部分。固定一处绝对坐标后的格序、协方差以及导数的逐项符号由此成立。不固定时 $a=X_i^2/q_i$ 的边缘与 $\operatorname{Beta}(1/2,1)$ 一致可比，在上半区密度有界，下半区的阈值核仍是 $\sqrt a$ 阶。因而 (1) 对三分量同样成立。
