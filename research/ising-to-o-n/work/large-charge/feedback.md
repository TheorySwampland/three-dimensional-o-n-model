# 任意秩割的两次配对与正源删点

**研究稿，待复核。** 在任意有限铁磁 XY 图上，第一次配对估计留下一个系数逐项非负的差。在差上从割的另一侧再配一次，得到两个二点矩阵差的无条件夹逼。它给出带误差的正源删点界和一个无误差的充分条件。条件允许割的秩任意大，和[秩一割结论](obstacleloss.md)的适用范围不同。尚未消去一般割的误差。

## 矩阵夹逼

各点 $z_i=e^{\mathrm i\theta_i}$，先验为独立 Haar 概率，零场，自由边界，每条边的权为 $\exp(J_{ij}\cos(\theta_i-\theta_j))$，$0\le J_{ij}<\infty$。把顶点分成保留集 $D$ 和删除集 $S$，记 $T_{ia}=J_{ia}/2$，$i\in D, a\in S$，非边取零。记全图点积二点矩阵及两侧独立自由子图的二点矩阵为
$$
 G_{ij}=\mathbb E z_i\bar z_j,\qquad
 G=\begin{pmatrix} F&C\\ C^{\mathsf T}&H\end{pmatrix},\qquad
 B=G^D,\qquad A=G^S .
$$
它们都是实矩阵。令
$$
 R_D=B+BT C^{\mathsf T}-F,\qquad R_S=BT H-C.
$$
下文所有矩阵、向量不等式均逐项解释。则
$$
 \boxed{\qquad 0\le R_D\le BT C^{\mathsf T},\qquad
         0\le R_S\le R_D T A .\qquad}                              \tag{1}
$$
也可交换两侧。关键是最后一项以 $R_D$ 为系数，在第一次配对给出的上界取等时它也为零。$R_D$ 一般无须对称。

## 一个指定端头的配对

写 $M(L)$ 为自由图上一个有限字的期望。字中每个标签取 $z_x$ 或 $\bar z_x$，标为正、负，两端标签允许同址。总荷非零时期望为零。平衡字的期望非负且随各耦合不减。前者由有向箭头展开得到，后者用 Ginibre 余弦比较。具体地，共轭对称使字期望等于其相位余弦的期望。对两个整系数相位的余弦求协方差，取两份独立自旋的角为 $\alpha+\gamma,\alpha-\gamma$，这里先验仍是独立 Haar 的推前。协方差写成两余弦差之积的期望除以二。各差为两个正弦之积乘 $-2$，双份权是各边 $\exp(2J_e\cos\alpha_e\cos\gamma_e)$ 的乘积，角下标 $e$ 表示取沿边差。展开后各项均为实积分的平方乘非负系数。第二个相位取沿边差即得单调性。

固定字 $L$ 中的一个标签 $i$，则
$$
 M(L)\le \sum_{j:\,\sigma_j=-\sigma_i}
   G_{x_i x_j} M(L\setminus\{i,j\}).                               \tag{2}
$$
这里 $G$ 指同一张自由图的二点。为说明常数和重合点，复述[首次跨层路径的递推式 (5)](../ising-iii/tilt.md)。在未归一化期望中展开两向箭头，各箭头系数 $J_e/2$，重数带阶乘分母。若当前标签在 $x$，外部标签共 $l_x$ 个在这里，平衡项在 $x$ 的正负端头各有 $d$ 个，含箭头端。当前标签等概率配给相反端头之一。用 $1/d=\int_0^1s^{d-1}\,ds$，将所有保留的入射边耦合乘 $\sqrt s$。

* 配到另一外部标签时，去掉两标签，余下乘 $s^{(l_x-2)/2}$。
* 配到一条箭头时，去掉箭头，当前标签沿箭头所在线移至邻点 $y$，余下乘 $(J_{xy}/2)s^{(l_x-1)/2}$。这里用当步的耦合，箭头的选择重数消去阶乘中的相应因子。

沿当前标签走到配给某一外部标签 $j$ 为止。每个原始箭头项都有限终止，故可由非负性求和。固定终点标签 $j$ 后，与只保留 $i,j$ 的二点作同样展开相比，路径上额外标签各次只多付 $\sqrt s\le1$，余字在削弱图上的归一化期望至多为原图的 $M(L\setminus\{i,j\})$。削弱图与原图的配分函数比在两展开中相同，求和即得 (2)。

## 在第一次配对的差上再配对

引入两组独立复变量 $a,b\in\mathbb C^D$，置
$$
 P(a,b)=\mathbb E_D e^{a^{\mathsf T}z_D+b^{\mathsf T}\bar z_D},\qquad
 U_w(a,b)=(w^{\mathsf T}B b)P(a,b)-\partial_{a,w}P(a,b),
 \qquad w\ge0,
$$
其中 $\partial_{a,w}=\sum_i w_i\partial_{a_i}$，$b$ 的方向导数同理。$U_w$ 在原点的 Taylor 系数全非负。确实，$\partial_{a,w}P$ 的每个系数是多出一个指定正标签的字期望，带原来多重指标的阶乘分母。将 (2) 用于这一标签，选择相反标签的重数恰将该阶乘降一，求和即为 $(w^{\mathsf T}B b)P$ 的对应系数。

以下代入 $a=T\bar z_S, b=T z_S$，记 $Z=\mathbb E_S P$，为全图配分函数除以两个自由子图配分函数的乘积。对任意实向量 $g\in\mathbb R^D,h\in\mathbb R^S$，微分后再代入，直接得到
$$
 \frac{\mathbb E_S\partial_{b,g}U_w}{Z}
      =w^{\mathsf T}R_D g,\qquad
 \frac{\mathbb E_S[(h^{\mathsf T}\bar z_S)U_w]}{Z}
      =w^{\mathsf T}R_S h .                                          \tag{3}
$$
第一式三项分别来自对显式因子 $b$ 求导、对 $P$ 求导和二阶导数。有限图的整函数级数及导数在上述代入范围绝对一致收敛，故可逐项积分。取 $g,h\ge0$，非负系数和 $S$ 侧字期望非负立即给出 (1) 的两个下界。$F\ge B$ 给出 $R_D$ 上界。

再对 (3) 第二式中的每个单项式使用 (2)，这次指定 $h^{\mathsf T}\bar z_S$ 的负标签。它只能配给某个 $b_i=\sum_{a\in S}T_{ia} z_a$ 中的正标签，代价正是 $(T A h)_i$。选择该因子的所有方式之和就是微分，因而
$$
 \mathbb E_S[(h^{\mathsf T}\bar z_S)U_w]
 \le \mathbb E_S\partial_{b,TAh}U_w .
$$
用 (3) 得到 $R_S\le R_D T A$，证毕。

## 正源预测与超额项

对 $w\ge0$ 置 $v=T^{\mathsf T}B w$。定义
$$
 V_G(w)=\min_{h\in\mathbb R^S}\mathbb E|w^{\mathsf T}z_D-h^{\mathsf T}z_S|^2
       =w^{\mathsf T}(F-CH^{-1}C^{\mathsf T})w.
$$
$G$ 正定由严格正密度得到。配方给出
$V_G(w)=\max_{u|_S=0}(2w^{\mathsf T}u_D-u^{\mathsf T}G^{-1}u)$，故下面的上界也适用于任意这样的势。任取 $h\ge0$，有
$$
 \begin{aligned}
 V_G(w)-w^{\mathsf T}Bw
 &\le -w^{\mathsf T}R_D w+w^{\mathsf T}R_S h
                 +(v-h)^{\mathsf T}(C^{\mathsf T}w-Hh)\\
 &\le w^{\mathsf T}R_D(TAh-w)+(v-h)^{\mathsf T}(C^{\mathsf T}w-Hh).
 \end{aligned}                                                       \tag{4}
$$
第一行由代入预测 $h$ 并展开平方得到，第二行用 (1)。

以下三种 $h$ 都使最后一个内积非正。

* 直接取 $h=v$。
* 取射线 $\{t v:t\ge0\}$ 上的最优预测，即 $h=t v$，$t=v^{\mathsf T}C^{\mathsf T}w/(v^{\mathsf T}H v)$，$v=0$ 时取 $h=0$。由 $R_S\ge0$ 有 $0\le t\le1$，内积为零。
* 在非负正交象限内取最优预测。严格凸性给唯一极小元，逐坐标最优性给 $Hh\ge C^{\mathsf T}w$ 及 $h^{\mathsf T}(Hh-C^{\mathsf T}w)=0$。此时内积为 $-v^{\mathsf T}(Hh-C^{\mathsf T}w)\le0$。不要求 $H^{-1}C^{\mathsf T}w$ 非负。

于是上述任一选择均给
$$
 \boxed{\quad V_G(w)-w^{\mathsf T}B w
    \le w^{\mathsf T} R_D(TAh-w)
    \le w^{\mathsf T}BT C^{\mathsf T}(TAh-w)_+ .\quad}               \tag{5}
$$
正部逐点取。特别地，若 $TAh\le w$，便得到常数一的整体正源删点比较。取 $h=v$ 时只需检查 $TAT^{\mathsf T}Bw\le w$，只涉及两张自由子图。所有常数与温度、图大小、割的秩无关。

## 例与限制

取两侧各 $n$ 点，跨割 $T=tI_n$，$w=\mathbf1$。先令内部边强度为零。此时 $A=B=H=I_n$，$C=m(t)I_n$，其中
$$
 m(t)=\frac{\int_0^{2\pi}\cos\theta\ e^{2t\cos\theta}\,d\theta}
              {\int_0^{2\pi}e^{2t\cos\theta}\,d\theta}.
$$
因 $m(1)<1$，可固定 $t>1$ 使 $t m(t)<1$。第一种选择给 $TAh=t^2w>w$，第二种给 $TAh=t m(t)w<w$。对每个 $n$，两侧各加足够弱的正耦合链后两严格不等式由连续性保持，割秩为 $n$，全图连通且含回路（$n\ge2$）。这也说明直接用真实跨侧二点选取预测可以扩大充分条件的适用范围。

上述推导没有用临界性。对[临界坏尺度上的删点障碍](criticalcapacity.md)仍需估计 (4) 中两项的总和。特别是正源支撑远离割时，$w$ 在割边端点上为零，而 $TAh$ 恰支撑在这些端点。此时逐点充分条件通常失效。式 (5) 保留了 $R_D$ 对源和边界两种测试的差，但未证明其正部在所需归一化下趋零，也未得到全尺度平方泡图比较。
