# 一端只留一枚横色奇偶位的真实平方判据

**条件等价，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)及标准柱曲率一致有界。使用[参考立方体](../entropy/grid.md)
$$
             D=(-3,-1)\times(-1,1)^2
$$
及其关于 $x_1=0$ 的镜像 $D'$。原格按格距 $a$ 在 $D$ 读全部真角 $X$，在 $D'$ 只读[一色真表及随机奇偶位](paritybit.md) $W$。生成 $W$ 的本端取中心 $(2,0,0)$、半径 $5/4$ 的立方体，实际要求恢复的内层为 $D'$。可取固定 $\varepsilon=1/2$。两侧均用**真实边缘** $\mu,\omega$。以下判据仍须从原格证明。

## 平方量

令 $U_j=U_{a,j}(X)$ 为 $D$ 内固定有限磁窗的递增分箱，依照[真盒检验 (P)](../entropy/grid.md#同一立方体的镜像二次式)选取。设
$$
 \begin{aligned}
     k_a&=\frac{dP_{X,W}}{d\mu\otimes d\omega},
           & k_{a,j}&=E_{\mu\otimes\omega}[k_a\mid U_j,W],\\
     A_a&=\int k_a^2\,d\mu\,d\omega,
           & A_{a,j}&=\int k_{a,j}^2\,d\mu\,d\omega.
 \end{aligned}
$$
那么
$$
 \boxed{\qquad
     \sup_a\int k_a^3\,d\mu\,d\omega<\infty,\qquad
    {\rm (P)}\ \Longleftrightarrow\
             \lim_{j\to\infty}\limsup_{a\downarrow0}
                                  (A_a-A_{a,j})=0 .
       \qquad}                                                      \tag{1}
$$
依[半空间到完整屏蔽](../screen/inside.md#一个镜像盒足以判定闭合壳屏蔽)，这也判定原始磁场白噪声的[有号屏蔽 (S)](../pressure/kernel.md#唯一的屏蔽前提)。这里只需同一对盒、一套固定本地方案及一次方差差的上极限。具体地
$$
   A_{a,j}
       =\sum_{u:P(U_j=u)>0}
                     \frac{E[P(U_j=u\mid W)^2]}{P(U_j=u)} .
$$
$A_a$ 也可由 $D$ 内真角的递增有限表按同一公式取上确界得到。二者的差非负且等于 $\|k_a-k_{a,j}\|_{L^2(\mu\otimes\omega)}^2$。

## 为何有三阶矩

这一项不需要磁场极限。将 $X$ 扩至左真半空间 $H=\{x_1\le0\}$，设 $L$ 是 $W$ 中只保留第一色实际值和横色内边开闭的部分。取一个同心半径 $3/2$ 盒的穿壁键，记归一删边因子为 $b$，置 $v=E[b\mid H]$。依[半空间的反射平方](../entropy/rank.md#真实半空间上的有限维近似)，
$$
                       E v^2=E[b\,\vartheta b]\le C .
$$
两个切口的支撑相距固定正比例。删切口时 $L,H$ 的联合测度被删后的乘积边缘乘 $C$ 支配，$H$ 的新边缘是 $v$ 倍旧边缘。按[横色开边图的双向比较](../risk/uncolored.md)，$L$ 的新边缘又被常数乘它自身的真实边缘支配。对 $L$ 再给出均匀随机子集，最后给奇偶位，两步分别不增加密度上盖与最多乘 $(1+\varepsilon)/(1-\varepsilon)$。因此
$$
                  k_a(x,w)\le C E[v\mid X=x].
$$
对 $w$ 先用一份密度积分为一，再把另两份用上盖，(1) 的三阶矩即得。同一证明适用于真半空间 $H$ 本身。对 $k_{a,j}$ 用条件 Jensen 保持上界。

## 两个方向

若有 (P)，令 $H$ 为 $D$ 对侧真半空间，这次包含 $W$ 的支撑。对任意 $|F(X)|\le1$ 有
$$
     \|E[F-E(F\mid U_j)\mid H]\|_2\longrightarrow0
$$
在 (1) 的两重极限中一致成立。因而 $k_a-k_{a,j}$ 对两个模一测试的乘积积分一致趋零。要得到任意联合测试，固定 $\eta>0$，按[正距记录的有限划分](../../ising-ii/compact.md#两端有限划分)在 $W$ 一侧取格距可变但字母数一致有界的划分，条件平均后 $k_a$ 的一阶变化至多 $\eta$。对 $k_{a,j}$ 的误差亦至多 $\eta$，因两侧投影交换。逐箱用乘积测试估计，最后 $\eta\downarrow0$，得到 $\|k_a-k_{a,j}\|_1\to0$。由三阶矩插值，二阶也趋零。

反向只须对有界 $F(X)$ 与任意有界 $G(D')$ 比较
$$
    E[(F-E(F\mid U_j))\,G].
$$
据[有号逆核 (3)](paritybit.md#有号核)，$G$ 可精确换成 $\widehat G(W)=\int G(y)\mathcal D(W,dy)$。右盒的重抽只须保持与左侧的配对，$U_j$ 也在左侧。由活跃簇数尾，$\|\widehat G\|_{L^2(\omega)}\le C\|G\|_\infty$。所以
$$
   \left|E[(F-E(F\mid U_j))\,G]\right|
     \le C\|F\|_{L^2(\mu)}\|G\|_\infty\, (A_a-A_{a,j})^{1/2}.
$$
取 $G$ 为 $F-E(F\mid U_j)$ 的镜像即给 (P)。这一步不把光滑磁窗分箱看作 $W$ 的可测函数，也不需对两端所有真角的联合密度预设二阶矩。
