# 任意固定轻荷与两枚高荷的点态下界

**条件定理，研究推导待复核。** 用[固定条数的同号球面腿](ladder.md)的全部假设及单位。令 $q_1,\ldots,q_m$ 为固定正整数，$q=\sum_i q_i$，$\sigma=\sum_i L_{q_i}$，$R_j=1+L_j$。取 $u_i\in S^2$，两两欧氏距离至少为 $\delta>0$。对每个 $\eta>0$，有
$$
 \boxed{\quad c R_j^{-q^2-\sigma-\eta}\le
      \left\langle O_{j-q}(0)\bar O_j(\infty)
                           \prod_i O_{q_i}(u_i)\right\rangle
                      \le C R_j^\sigma,\qquad j\ge q. \quad}        \tag{1}
$$
常数可依赖 $\delta,\eta$ 和固定的荷表。特别地，任意固定正整数 $q$ 的三点系数
$$
            f_{j,q}=\langle O_{j-q}(0)O_q(e)\bar O_j(\infty)\rangle
$$
满足 $|\log f_{j,q}|\le C_q\log(2+j)$。对 $q=1$ 用[球面磁矩](surface.md)及[相邻荷递推](ladder.md)的上下界更好。这里不要求有一列统一的高荷谱隙，亦未交换 $j$ 和格距的极限。证明在一张中介表上实施定向数 Cauchy，随后只抽实际差向开迹，不以未知的高荷强收敛速率将中介点合成。

## 中介表

用下列记号，
$$
   P=(j-q)a-jb,\qquad Q=-\sum_i q_i u_i,\qquad
             U=(j-q)(a-b),\qquad a=0,\quad b=\infty.
$$
$T,S$ 各为 $q$ 枚正普通腿，按球面概率面积独立取样。$H(T)=\mathcal C(P+T)$，$G(T)=\mathcal C(Q+T)$，$B=B_{j,q}$。$\mathcal C$ 表按各点真实净荷逐点重标的核，内端零荷时略去。对有界非负权 $\chi(T)\le1$，支在 $T$ 内点互离且离开各 $u_i$ 的闭区域，有
$$
 \begin{aligned}
       \left(\int\chi(T) H(T)G(T)\,dT\right)^2
         &\le \mathcal C(P-Q)\,D,\\
       D&=\iint\chi(T)\chi(S)\,
             \mathcal C(T-S)\mathcal C(P+Q+T+S)\,dT\,dS .
 \end{aligned}                                                      \tag{2}
$$
这是[定向数 Gram 矩阵](../../../ising-to-o-n/work/xy-cft/pole/gram.md#有限图内积)。取 $N_{P-Q}$ 与 $N_{P+Q+2T}$，用各向量的共同正倍数恢复单位。第一个向量乘 $P,Q$ 全部单位乘积的平方根，第二个再乘 $T$ 中各腿单位之积的平方。$P$ 中有两种符号也不影响内积恒等式。

说明连续极限。可把全部位置和积分先换到一张有限的共形图，极点离这些集合有正距。在格上先积分第二个向量，再用 Cauchy。在实际坐标互异处有[真荷分离极限](../current/harmonic.md)。$\mathcal C(T-S)$ 的格点项由复 Wick 及磁单位正规变化，至多为
$$
               C_q\sum_\pi\prod_i |t_i-s_{\pi(i)}|^{-2h'},
                         \qquad h<h'<1 .
$$
每条边在球面积分下可积，取格胞代表造成重合时仍成立，因为真正的格点距离在使用上界时截在一步。含 $P,Q$ 的另一项只会出现同号的普通腿靠近。在每个固定 $j$，对 $P,Q$ 各点留固定半径小盒，普通腿的邻域合并后整组条件化。按[同号全正乘积上界](ladder.md#整张内球面的流与可任意提高的误差阶)和[固定真荷全正界](../../../ising-to-o-n/work/xy-cft/winding/crown.md#任意固定真荷的全正边界与分离磁腿等价)，即有固定 $j$ 下的一致上界。所需正场检验已由[同一假设下的真谐波](../../../ising-to-o-n/work/xy-cft/harmonic.md)所用的正场结论给出。因而可用支配收敛。左边同理，换回原图仅有各标号的正权。

## 左端有固定比例的质量

有 $\tau=\tau(q_1,\ldots,q_m,\delta)>0$，使在 $T$ 的点两两相距至少 $\tau$、距每个 $u_i$ 也至少 $\tau$ 且 $G(T)\ge\tau$ 的集合上，
$$
                              \int H(T)\,dT\ge B/2 .               \tag{3}
$$
事实上 $H(T)\le(q^q/q!) B$，见[两张同号表](ladder.md#两张同号表)。因此只需对 $G$ 说明它在几乎每张表上严格正，并且坏集面积可在这些 $u_i$ 上一致取小。

固定 $u_i$，$G$ 是互离构形上的非负实解析函数。它在球面上也不恒零。取 $q_i$ 枚磁腿在 $u_i$ 旁沿不同切方向靠近，适当缩放后该组与 $\bar O_{q_i}(u_i)$ 的真空项非零。确实切平面上固定互异的非零点与一枚反号 $q_i$ 荷的核经反演即为[同号正性 (1)](../../../ising-to-o-n/work/xy-cft/surface/positive.md)的正数乘正权。按[多槽缩小](../../../ising-to-o-n/work/xy-cft/stress/multiple.md)或先在各自小球按径向谱去掉非真空，其联合真空主项是这些正数之积。这里碰撞前所有点均在球面上，切平面的固定表是放大后的分离极限。互离构形连通，故 $G=0$ 的集面积为零。若一致取小失败，取一列 $\tau\downarrow0$ 及 $u_i$ 收敛的反例表，极限各点仍相距至少 $\delta$。在几乎每张 $T$ 上 $G$ 收敛到严格正的值，矛盾。取 (3) 对应集合的指示函数作 $\chi$，(2) 左端至少 $\tau^2 B^2/4$。

## 抽走固定轻荷的全部差向伙伴

将 $\mathcal C(P+Q+T+S)$ 与单位二点 $\mathcal C(U)=1$ 配对。差向恰是
$$
                            T+S+Q-qb .
$$
在所有差向开迹中，$Q$ 的 $q$ 条负腿必到 $T\sqcup S$ 内某个大小为 $q$ 的子表 $W$。将这些迹全翻向，去掉指定伙伴限制，得
$$
   \mathcal C(P+Q+T+S)
       \le\sum_{V\sqcup W=T\sqcup S,\ |W|=q}
                             H(V)\mathcal C(U+Q+W).                 \tag{4}
$$
这是[双副本定向](../../../ising-to-o-n/work/switch/identity.md#定向数)在固定分组上的用法。高荷位置的两份次数作为无序对保持，特别在每个 $u_i$ 要移走整组 $q_i$，故可以原样传给真荷极限。

在 $\chi(T)\chi(S)>0$ 处，
$$
             \mathcal C(U+Q+W)\le C R_j^{\sigma+qh},
             \qquad \mathcal C(P-Q)\le C R_j^\sigma.               \tag{5}
$$
将两重端变换到 $-e_1,e_1$，单位球面变到中间整面，极点避开全部标记且留固定距离。照[流模板前的整面投影 (6)](ladder.md#整张内球面的流与可任意提高的误差阶)，取宽度 $r=c/R_j$ 的中间板。每个 $u_i$ 用自身的小盒，按固定真荷全正界付 $C r^{-L_{q_i}}$，若有 $W$，同号普通腿的合并邻域另付 $C r^{-qh}$。再对两重端在两张整面上投影，计回共形乘子后费用至多 $C e^{C r L_j}$。这里无流，省去小球钉扎即可。为保持 (5) 常数对位置一致，所取极点与标号间距和 $c$ 均只依赖 $\tau$、$\delta$ 及固定标号数。

由 $H(V)\le(q^q/q!)B$，将 (4) 和 (5) 乘可积核 $\mathcal C(T-S)$ 并积分，得 $D\le C B R_j^{\sigma+qh}$。联立 (2) 和 (3)，即得
$$
                \mathcal C(P-Q)\ge c B R_j^{-\sigma-qh}.
$$
代入[平均的递推下界](ladder.md)即为 (1)。这里直接对真荷 $Q$ 用中介表，不需要逐个排除荷 $q_i$ 低带内的其它标量。
