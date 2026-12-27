# 给定向态补回相位的有限点阵估计

研究推导，待复核。三维，[两块作用](cut.md)，任意固定 $3\le N<\infty$，允许 $\kappa=0$、真实被动场及单点势。取紧参数段，$\gamma$ 有正底。设 $\delta=\gamma-\kappa+u>0$，$q_0=\min(1,\delta)$，$L=\log(q_0^3/t)$ 充分大。记 $\nu_t$ 为活动正场 $tX$ 的周期体极限，$\nu_0^+$ 为沿 $+X$ 选向的纯态，$m=0$ 时读唯一平移不变态。任意非空点集 $D$，记 $n=|D|$。则
$$
    \boxed{\qquad
     \|\nu_t^D-(\nu_0^+)^D\|_{\rm TV}
               \le C n^2(\log L)^5 L^{-1/2}
       \qquad \big(\operatorname{diam} D\le c L/\log L\big).
               \qquad}                                              \tag{1}
$$
在 $\delta,\kappa$ 都有正底时，两个真实参数 $\xi,\xi'$ 的定向态也满足上式，把 $L$ 换成 $\log(1/|\xi-\xi'|_1)$ 即可。全程不需要被动分量数至多二。[三、四分量的幂模量](array.md)允许任意直径。

## 对单个态选择方向

取整数 $R$ 大，$\ell=\log(2R)$，暂设 $\operatorname{diam}D\le R$。取[稀疏远窗](ray.md)中的规则等权表 $a$，放在 $D$ 外且离开 $D$ 的所有近邻，使用 $O(R)$ 个点，联合直径 $O(R)$。记 $\phi=\arg(X_a+\mathrm iY_a)$，$U_\alpha$ 为整张表上活动转角 $\alpha$，$P_a=0$ 是零测事件。对 $\nu=\nu_t$ 或 $\nu_0^+$，$M=\nu X_0$，下证凡
$$
                   M\sqrt R\ge C_1 n\ell^4
$$
都有
$$
       |\nu[f(U_{-\phi}s)]-\nu f|\le C n/\sqrt R
                  \qquad (|f|\le1,\ f\text{ 仅读 }D).              \tag{2}
$$
后者在 $M=m$ 下可用[严格易面分类](phase.md)从撤场识别。事实上 $t\downarrow0$ 的聚点平移不变，磁化向量为 $m e_X$，由分类即唯一。

先按 $D$ 的 Gibbs 核把 $f(U_{-\alpha}s)$ 积分，记得 $F_\alpha$，仅读 $D$ 的外邻，$|F_\alpha|\le1$ 于实角，可取 $\alpha=\phi$。将角旋入密度，有限实角附近 $|\operatorname{Im}\alpha|\le c/n$ 有 $|F_\alpha|\le C$，因为变动的场和外键项数为 $O(n)$，归一分母仍是原条件配分。写 $W=\sqrt R(P_a-M e_X)$，$z=W/(M\sqrt R)$。把 $F_\alpha$ 中的 $\alpha$ 换成
$$
       \frac{\log(1+z_X+\mathrm i z_Y)-
                    \log(1+z_X-\mathrm i z_Y)}{2\mathrm i}.
$$
在 $|z|\le c'/n$ 内解析有界，实输入即为所需转角。在零展开的每个 $b$ 次项系数 $F_b$ 是外邻读数，$\|F_b\|_\infty\le C(Cn)^{|b|}$。

在真实联合律和把 $W$ 换成独立同律副本的乘积律中均可截到次数 $j=\lfloor\ell\rfloor$，平均误差至多 $C/R$。具体地，在 $|z|\le c'/(2n)$ 内按几何余项及 $\|W\|_{j+1}\le C\sqrt{j+1}$ 积分，误差至多 $C(C n\sqrt j/(M\sqrt R))^{j+1}$。补集的概率至多 $C\exp[-c RM^2/n^2]$，截断和的二阶范数也由同一矩界一致有界。故两次平均的差由[远窗混合矩 (1)](ray.md)至多为
$$
           C/R+\frac{C n}{\sqrt R}
                  \sum_{r=1}^j(r+1)
                     \left(\frac{C n\ell^3}{M\sqrt R}\right)^r
                     \le C n/\sqrt R .
$$

对独立的角，还需估计实际定向态转过一个确定角的费用。对 $D$ 上的测试有
$$
            |\nu[f(U_{-\alpha}s)]-\nu f|
                              \le C n M |e^{\mathrm i\alpha}-1|.    \tag{3}
$$
用活动平面内的反射耦合，见[单次翻转](../../../ising-to-o-n/work/continuity/mirror.md#单次翻转)。给定该反射轴正交的其余坐标，符号为同向场铁磁 Ising，单点易面和被动场不读它。每处平均弦距为 $M|e^{\mathrm i\alpha}-1|$。在 $D$ 上比较两核，实际条件密度对每个外邻的 Lipschitz 常数在一次积分范数下至多 $C$，直接对归一化指数求导。内部场的转动另付 $C n t |e^{\mathrm i\alpha}-1|$，$t\le C M$ 由横向行和及单点对角正底得到。送周期及撤场均保留。因此 (3) 对任意可测测试成立。用 $|e^{\mathrm i\phi}-1|\le2|W|/(M\sqrt R)$ 对独立角积分，即证 (2)。

## 回到两个态

在 $R=\lfloor c_2 L/\log L\rfloor$ 上应用[中性密度 (1)](neutral.md)，$c_2$ 足够小。可假设 $n\le R$，否则 (1) 平凡。$\nu_0^+$ 的转角平均就是零场周期体极限。若 $m\sqrt R\ge C_1 n\ell^4$，两态都可用 (2)，而 $f(U_{-\phi}s)$ 正好是 $D$ 联合稀疏远窗上的中性读数，两次对齐后只付 $C e^{-cL/\log L}$。若 $m\sqrt R<C_1 n\ell^4$，由[平方差 (1)](step.md)有 $M(t)\sqrt R\le C n\ell^4$，两边各用 (3) 对均匀角平均，花费 $C n^2\ell^4/\sqrt R$。中性密度只在 $D$ 使用即可。两种情形均得 (1)。

最后取两组参数的距离为 $\eta$，同时加 $t=\sqrt\eta$。两正场中间的差用[平移测试 (3)](array.md#证明)及[两种方向](slant.md)，至多为 $C n\eta/t$。那里的 (3) 只需[任意两窗](first.md)，不需要低维的撤场幂。两端再用 (1) 即得变参结论。
