# 单点高次球谐的首项与两种重入障碍

取三维最近邻单位球面铁磁，$2\le N<\infty$ 为整数，$\beta>0$，仍用 $z=X+\mathrm iY$，$\nu_\beta$ 为正场选择的零场平移遍历态，$\pi_\beta$ 为零场周期极限。以 $\tau_\beta$ 表示[三向体通量代价](cell.md)，$g_\beta,e_\beta$ 表示[单轴增压与电荷能量](../../continuity/density-energy.md)。定义
$$
    C_\beta=\inf_{\operatorname{div}J=\delta_0}
                      \int_{\mathbb R^3}\tau_\beta(J)\,dx,\qquad
    P_\beta(d)=\inf_{\operatorname{div}J=\delta_0-\delta_{d e_1}}
                      \int_{\mathbb R^3}\tau_\beta(J)\,dx
                    \quad(d>0).
$$
允许 $C_\beta=+\infty$，$P_\beta(d)$ 总是有限。这些量都不需要先知道所在温度有没有磁化。以下为研究推导，待复核。

## 由一条格轴作有限性检验

有
$$
 \boxed{\quad
       I_\beta\le C_\beta\le16 I_\beta,\qquad
       I_\beta=\frac{1}{2\sqrt{24}}
              \int_0^\infty \frac{e_\beta(t)}{t^{5/2}}\,dt .
         \quad}                                                     \tag{1}
$$
对 $D_r=(-r,r)^3$，任意可行流在几乎每个 $\partial D_r$ 上的总外流为一。可先对最大范数距离的截断函数作光滑逼近，再按半径求导。故由[轴向下界 (3)](cell.md#结论)及凸性，面上代价积分至少为 $24r^2 e_\beta(1/(24r^2))$。对半径积分并换元即得下界。用 $R_0(x)=x/(24\|x\|_\infty^3)$，其最大范数在该面上恰为 $1/(24r^2)$，同一式的上界给出 (1) 另一侧。

以下三个条件等价，含 $g_\beta$ 为零时被积量取正无穷的约定。
$$
 \boxed{\quad C_\beta<\infty
     \quad\Longleftrightarrow\quad
         \sum_{j\ge0} 2^{3j}e_\beta(2^{-2j})<\infty
     \quad\Longleftrightarrow\quad
         \int_0^1\sqrt{\frac{\mu^3}{g_\beta(\mu)}}\,
                           \frac{d\mu}{\mu}<\infty .\quad}           \tag{2}
$$
第一步由单调、倍增和无穷远处 $t\log(2+t)$ 的量级。对第二步，按非负积分的次序交换及凸对偶，有
$$
    \int_0^\infty e_\beta(t)t^{-5/2}\,dt
       =\frac23\int_0^\infty e'_{\beta,+}(s)s^{-3/2}\,ds
       =\frac43\int_0^\infty (g'_{\beta,+}(\mu))^{-1/2}\,d\mu .
$$
最后一步对 $e'_{\beta,+}$ 用水平层分解，$\{s:e'_{\beta,+}(s)>\mu\}$ 的左端是 $g'_{\beta,+}(\mu)$，开闭端点不影响。再用
$g_\beta(\mu)/\mu\le g'_{\beta,+}(\mu)\le g_\beta(2\mu)/\mu$。若正半轴有零区间则两个积分都发散。否则无穷远端的导数积分有限，由前式中 $s\ge g'_{\beta,+}(1)>0$ 的部分或单轴能量增长即知。

若有序，由[有序相二次系数](../../continuity/pressure-stiffness.md#结论)知 (2) 成立。若点积二点可和，则有[正长度的零增压区间](../../continuity/charge-mass.md#定理)，故 $C_\beta=\infty$。即使二点不可和，若有 $\mu_j\downarrow0$ 使 $g_\beta(\mu_j)\le C\mu_j^3$，取不交区间 $[\mu_j/2,\mu_j]$ 也使 (2) 末项发散。反之，仅有 $g_\beta(\mu)/\mu^3\to\infty$ 尚不足以由积分检验判为有限。

## 有序点的首项

记 $a_q=\nu_\beta(z_0^q)$，$F(t)=\nu_\beta(\exp(tz_0))$。固定有序点，在 $q\to\infty$ 及 $R\to\infty$ 时分别有
$$
\boxed{\begin{aligned}
             -\log a_q&\sim C_\beta q^{3/2},&
         \log(a_q/a_{q+1})&\sim \tfrac32 C_\beta \sqrt q,\\
         \log F(e^R)&\sim\frac{4 R^3}{27 C_\beta^2},&
     \frac{d}{dR}\log F(e^R)&\sim\frac{4 R^2}{9 C_\beta^2}.
\end{aligned}}                                                       \tag{3}
$$
而且 $F$ 的第 $j$ 个负实零点 $-r_j$ 按模递增计重数，有
$$
                         \log r_j\sim\tfrac32 C_\beta\sqrt j .
$$

第一式由[点荷变分 (1)](action.md#模型与结论)取单点、$n=\sqrt q$，把 $n$ 取整也不影响。按 $q$ 的对数凹性见[单点矩](point.md#合并及反向复移)，用 $q$ 与 $(1\pm\epsilon)q$ 的割线得第二式。展开 $F$，$q/R^2\to u$ 时对数项除以 $R^3$ 趋于 $u-C_\beta u^{3/2}$，阶乘只损失 $O(R^2\log R)$，远尾由 $a_q\le e^{-c q^{3/2}}$ 可截。最大值给出第三式，关于 $R$ 的凸性给最后一式。由[负实根乘积](point.md#单点全纯源)，导数是各 $e^R/(r_j+e^R)$ 的和。$r_j\le e^R$ 的根数至多为 $1+e^{-\epsilon R}$ 乘 $(1+\epsilon)R$ 处的导数，至少为 $(1-\epsilon)R$ 处导数减 $2e^{-\epsilon R}$ 乘 $R$ 处导数。送 $\epsilon\downarrow0$ 即得根的式子。

## 两个极限的次序

取
$$
    H_\beta(q,L)=\pi_\beta(P_q(s_0\cdot s_{L e_1})),\qquad
    B_\beta(q,L)=-q^{-3/2}\log H_\beta(q,L),
$$
$P_q$ 为满足 $P_q(1)=1$ 的带状球谐多项式，与带下标温度的 $P_\beta(d)$ 区分。所有正整数 $q,L$ 都有 $H_\beta(q,L)>0$。例如只取两点间一条指定路，固定 $q$ 股定向流，在相接边其余地方取零，代价只依赖路、$q$ 和模型参数，由[切割界](cell.md#图权与切割)及真实有界边权即得。则
$$
 \boxed{\begin{aligned}
       \lim_{q\to\infty}B_\beta(q,\lfloor d\sqrt q\rfloor)
                      &=P_\beta(d),\qquad
               P_\beta(d)\ \uparrow\ 2 C_\beta\quad(d\to\infty),\\
       \lim_{q\to\infty}\lim_{L\to\infty} B_\beta(q,L)
             &=\begin{cases}
                  2 C_\beta,&m_*(\beta)>0,\\
                  +\infty,&m_*(\beta)=0.
                \end{cases}
 \end{aligned}}                                                     \tag{4}
$$
特别地，在 $C_\beta<\infty$ 时，无序要求这两种次序给出严格不同的答案。这里只在第一行使用了宏观电荷变分。不能在无序点把 $C_\beta$ 直接当成单点球谐系数。

确实
$$
       \pi_\beta(z_0^q\bar z_{L e_1}^q)
                       =b_q H_\beta(q,L),\qquad
          b_q=\int |z|^{2q}\,d\sigma\in[(2/N)^q,1]
$$
由共同旋转平均。该插入在被平均前关于内部旋转不一定不变，但它在周期极限中的值就是齐次正场选态再作方向平均的值。应用[中性点荷式 (1)](action.md#模型与结论)时要注意这一选择。中性只保证共同平面转角不变，未保证在整个 $O(N)$ 下不变。这里可以在点荷证明中直接取**零场周期逼近**，所有局部上界不动，远面下界用零外流表，故适用于周期极限本身。$b_q$ 的对数为 $O(q)$，得到 (4) 首个等式。

对 $L$ 的单调性由坐标整面和半整面反射正性给出的对数凸性、正性与有界性得到。对固定 $q$ 令 $L\to\infty$，由[齐次相分类](../../continuity/sphere.md)、各遍历分量混合及带状球谐投影，有 $H_\beta(q,L)\to a_q^2$，其中无序时 $a_q=0$。结合 (3) 得 (4) 第二行。

为证 $P_\beta(d)$ 的极限，先取两个互不交的半径 $d/3$ 立方体，分别在各自盒内只要求单点散度，不限制外流。每一个盒的代价下确界都趋于 $C_\beta$，由[局部紧性](action.md#局部条件与配分上界)即知。因此下极限至少为 $2 C_\beta$。若 $C_\beta<\infty$，取单点有限代价流 $J$，用 $J(x)-J(x-d e_1)$ 作试验。其在各自盒外的尾代价趋零。用[凸性和倍增](action.md#调整远面并接回)给出的
$\tau(v+w)\le(1+2\epsilon)\tau(v)+C\epsilon^{-1}\tau(w)$，先送 $d\to\infty$ 再送 $\epsilon\downarrow0$，对 $J$ 优化得到反向上界。

## 在同一温度区别两种障碍

固定有序 $\alpha$ 和更冷的 $\theta>\alpha$。对每个有限 $q,L$，在两端荷为 $q,-q$ 的图中记全图格边副本数期望为 $K(q,L)$。用有限偶环面积分、再取周期极限，定义
$$
     T(q;L_1,L_2)=q^{-3/2}\lim_{n\to\infty}
       \int_\alpha^\theta
         (K(q,L_1)-K(q,L_2))\,\frac{d\beta}{\beta}.
$$
由[两端计数](point.md#一对远端的变温)，这恰好是
$$
    B_\theta(q,L_2)-B_\theta(q,L_1)
                       -B_\alpha(q,L_2)+B_\alpha(q,L_1).
$$
取 $s>0$，$L_1=\lfloor d\sqrt q\rfloor$，$L_2=\lceil\exp(s\sqrt q)\rceil$。

* 若 $\theta$ 仍有序，则 $\lim_{d\to\infty}\lim_{q\to\infty} T(q;L_1,L_2)=0$。事实上在每个有序温度，任意 $L/\sqrt q\to\infty$ 都有 $B_\beta(q,L)\to 2 C_\beta$，由 (4) 两头夹住。
* 若 $m_*(\theta)=0$ 而 (2) 成立，则每个 $s>2 C_\theta$ 都要求
$$
              \liminf_{d\to\infty}\liminf_{q\to\infty}
                        T(q;L_1,L_2)\ge s-2 C_\theta>0 .               \tag{5}
$$
    确实 $H_\theta(q,L)\le H_\theta(1,L)^q\le(C/L)^q$，见[球谐次序](../../longitudinal-zero/terminal.md)及[临界局部界](../../continuity/maximal.md)。故 $L_2$ 的读数下极限至少为 $s$。
* 若 (2) 发散，则 $P_\theta(d)$ 无界。只看同一 $L=\lfloor d\sqrt q\rfloor$ 的图相对于无荷图的温度积分即可，先送 $q\to\infty$ 再送 $d\to\infty$，按 $q^{3/2}$ 归一后趋于正无穷，因为两个温度下的 $P_\beta(d)$ 之差趋于正无穷。

因而只需控制两种不同的亏损。第一种由单轴化学势的一个可积性问题给出，第二种只在该检验通过时出现，要求已在远距离的点荷继续分开时仍产生额外热亏损。[外区的计算](exterior.md)将第一种和第二种在不同的温度改动中分开。这里尚未排除任何一种在实际相界上发生。
