# 一格倒像平移的全表谱极限

**原格定理，研究推导待复核。** 用[两向试验](record.md#纪录及原格试验)的三维零场自由 XY、$D,p,I_0,\mathcal D_p$。每侧可各自独立平均一次共同内部转角，也可两侧都不平均。以下保留同一个编号下两种真实律的差。先给整表及每一双次数的迹范数收敛，再将[中性对的秩](matrix.md)用于实际四点。

## 直接用 Walsh 系数的矩阵

记 $\nu$ 为独立公平号。$0<\rho\le1$，在每个试验的末尾再独立以概率 $\rho$ 保留各号，否则换公平号。$J^\rho_{R,\sigma,h}$ 是两侧联合律对 $\nu\otimes\nu$ 的密度核，$\sigma=\pm1$，$0\le h\le h_0$。给定同一真过去 $V$ 的单侧密度记为 $F^\rho_{R,\sigma,h}$。由整层 Markov 性，作为 $L^2(\nu)$ 上的算子，
$$
    J^\rho_{R,\sigma,h}=(F^\rho_{R,\sigma,h})^* F^\rho_{R,\sigma,h},
       \qquad
    B_R^\rho=\frac R2(J^\rho_{R,+,1/R}-J^\rho_{R,-,1/R}).
$$
以 $P_k$ 表示 $k$ 次 Walsh 投影，$s_i$ 表示奇异值，降序排列，末尾补零。特别
$$
  (P_k B_R^1 P_l)_{A,C}
    =\frac R2\Big(E_+[Y_A Y'_C]-E_-[Y_A Y'_C]\Big),
        \qquad Y_A=\prod_{i\in A} Y_i,\qquad |A|=k,\quad |C|=l .    \tag{1}
$$
这是**未另行稀释**的原格试验，$A,C$ 可相交。每个索引对应一个格点的一根轴。第二坐标反射诱导的置换 $U$ 是对称对合，有 $U B_R^\rho U=-B_R^\rho$，$U$ 与各 $P_k$ 对易。

以下用固定空间
$$
  \mathcal H=\bigoplus_{k\ge0} L^2_{\rm sym}(D_*^k),
       \qquad D_*=D\times\{1,2\}
$$
比较不同半径，颜色用计数测度。每个小立方体的体积为 $v=M^{-3}$，令 $C_i$ 是该小立方体及指定颜色。把 $Y_A$ 送到
$$
       (k!v^k)^{-1/2}
       \sum_{\pi\in\mathfrak S_k}\prod_{j=1}^k
                       \mathbf1_{C_{i_{\pi(j)}}}(u_j),\qquad
                                      A=\{i_1,\ldots,i_k\}.
$$
这是等距映射，空表即一。算子在正交补上补零。$P_k$ 相应读成第 $k$ 直和项投影。

## 结论

取 $R\in\mathcal D_p$。存在固定 $\rho_0>0$，对 $0<\rho\le\rho_0$，整表导数有
$$
 \boxed{\quad
       \|B_R^\rho\|_1\le C,\qquad
       \sum_{i>\exp(C L^3\log(2L))}s_i(B_R^\rho)\le C e^{-cL}
                                       \quad(L=1,2,\ldots).
       \quad}                                                       \tag{2}
$$
$\|\cdot\|_1$ 为迹范数。若取[严格增压的半径](tape.md)，即正下密度的二荷纪录或有非零全格距极限时取全部半径，允许 $\rho=1$，此时不另要求 $R\in\mathcal D_p$。

沿任一盒单位磁场收敛子列，设极限为 $\Phi$，候选维数 $\delta_R\to\delta\in I_0$。同一范围内的 $B_R^\rho$ 在 $\mathcal H$ 上按迹范数收敛。对每个固定 $k,l$，即使只取普通纪录，$P_k B_R^1 P_l$ 也按迹范数收敛。说明极限核如下。$n=k+l$，取 $k$ 个位置 $x_i\in D$ 和 $l$ 个位置 $x_i\in\vartheta D$，后者用第一坐标反射 $\vartheta$ 将第二张表的变量送来。令 $S_n$ 为 $\Phi$ 的分离点磁矩，颜色标签随变量。$\mathcal R$ 表示按原试验在两组分别平均内部转角，未平均时为恒等。则极限算子的 $(k,l)$ 块在互异位置有核
$$
  \boxed{\quad
        -\frac{\rho^n}{\sqrt{k!l!}}\,\mathcal R\,D_{e_2,\delta} S_n,
        \qquad
        D_{e,\delta}=
          \sum_i\big((2(e\cdot x_i)x_i-|x_i|^2 e)\cdot\nabla_i
                                      +2\delta(e\cdot x_i)\big).
        \quad}                                                      \tag{3}
$$
包括 $k=0$ 或 $l=0$ 的块，$n=0$ 时为零。每个自伴对角块和整表的正负谱完全配对，所有固定序号的正特征值及负特征值分别收敛，补零计数。

## 每张条件表的有限维逼近

省略 $R,\sigma,h,\rho$，将 $F$ 看成 $\mathcal H\to L^2(V)$ 的积分算子。由[普通纪录的弱化试验](record.md#只用普通二点的弱化试验)和[一格联合律 (10)](motion.md#镜像与实际有界试验)，有
$$
 \begin{aligned}
       \|F P_n\|_{\rm HS}&\le C e^{-c n},\\
       \|B_R^\rho\|_1&\le C,\qquad
       \left\| B_R^\rho-
            \frac{J^\rho_{R,+,h}-J^\rho_{R,-,h}}{2h}\right\|_1
                              \le C(h+R^{-\xi})\quad(1/R\le h\le h_0).
 \end{aligned}                                                       \tag{4}
$$
确实对两向的 $F$ 各作一次一格比较，再用乘积的迹范数界。$\rho=1$ 的版本改用[整表阶乘尾](tape.md#结论)。

对每个 $n$ 取各槽均投影到 $D$ 内边长 $2^{-j}$ 的二进大块常值，颜色不改，记投影为 $Q_{n,j}$。当 $2^j\le M$ 时
$$
        \|F(P_n-Q_{n,j})\|_{\rm HS}^2
                              \le(C n)^{C n}2^{-c j/n}\quad(n\ge1). \tag{5}
$$
这是[条件张量的移动](shuffle.md#把条件磁张量移到真号点上)在任意大块上的版本。为说明小立方体无需细分大块，给每一连续点另在同一大块均匀抽一枚连续点。两份连续点各自取所在小立方体对应的真号，若一份中重复了相同颜色的同一格号，该份的 $n$ 次核取零。两份对应点的真位置归一后相距 $O(2^{-j})$，因为 $M^{-1}\le2^{-j}$ 且 $g_{\sigma h}$ 一致双 Lipschitz。

每份核的条件向量平方范数在连续变量中有 $1+\epsilon$ 阶积分至多 $(Cn)^{Cn}$，由[按最近距离分组](motion.md#按最近距离分组)的平方行和证明，取 $2(1+\epsilon)p<3$。若有额外取整，先固定再用 Jensen。对两份核的平方差，将第一份的连续位置经 $g_{\sigma h}$ 及其镜像在 $e_1,e_1+e_2,e_1+e_3$ 上的坏投影带取宽 $\lambda=2^{-c_1j/n}$。坏集费用至多 $(Cn)^{Cn}\lambda^{c_2}$，因为变形后的连续测度有有界密度。在好集上两份核及其配对均互离。由[先抽三条同号腿](grid.md#逐个去掉三个以上同号腿)换成主磁分量，再按各个空缝移后缀，费用至多
$$
                  (Cn/\lambda)^{Cn}(a^2+2^{-j}).
$$
位置权的变化只另付 $Cn2^{-j}$ 乘同一粗上界。取 $c_1$ 充分小，$a^2\le C/R$，得到 (5)。当 $\lambda$ 不够小时直接放大常数。

取 $j=\lceil C_1 L^2\log(2L)\rceil$，$C_1$ 足够大。若 $2^j\le M$，保留 $n\le L$ 和上述大块投影，投影和记为 $Q$。否则保留至 $L$ 次的全部真号坐标。两种选择均有
$$
       \operatorname{rank}Q\le\exp(C L^3\log(2L)),\qquad
       \|F(1-Q)\|_{\rm HS}\le C e^{-c_3 L} .
$$
后者在第二种选择下直接用 (4) 首行。故每向 $J$ 换成 $QJQ$ 的迹范数误差至多 $C e^{-c_3L}$。在 (4) 的差商中取 $h=\max(1/R,e^{-c_3L/2})$，小 $L$ 改用总范数界。若取的恰是 $1/R$，差商无误差，否则 $R^{-\xi}\le h^\xi$。因此得到 (2)。

## 固定步长再减小

固定 $h>0$，每个双次数的 $J^\rho_{R,\sigma,h}$ 在分离构形上逐点收敛到
$$
       \frac{[\rho(1-Kh)]^{k+l}}{\sqrt{k!l!}}
          \left(\prod_i\omega_{\sigma h}(x_i)^\delta\right)
                \mathcal R\,S_n\big((g_{\sigma h}(x_i))_i\big).       \tag{6}
$$
确实真号换成 $4/\pi$ 倍磁分量后，归一误差在分离紧集为 $O_{n,h}(a^2)$，且 $(4/\pi)a M^{3/2}\to1$，格点取整由[分离点收敛](../../ward/flux/chart.md#结论)处理。镜侧用 $g_{\sigma h}$ 与 $\vartheta$ 对易。上述高于二阶的积分上界及两侧条件向量 Cauchy 保证固定次数核二阶收敛。每个固定 $L$ 下，所有充分大的 $R$ 使用同一大块投影 $Q$。故压到 $Q$ 上有迹范数收敛，再用一致迹尾的逼近得未压缩核也按迹范数收敛，记为 $J_{\sigma,h}$。

由 (4)，$(J_{+,h}-J_{-,h})/(2h)$ 在 $h\downarrow0$ 时按迹范数为 Cauchy，且 $B_R^\rho$ 按同一范数收敛到它的极限。在分离开片上直接对 (6) 求导。$1-Kh$ 的导数相消，$I(Ix+h e_2)$ 的速度为所列向量场的负数，得到 (3)。二阶核没有对角质量，无需识别其它分布分量。令 $N_\rho$ 为逐号以概率 $\rho$ 保留、否则重抽公平号的核。$N_\rho$ 在 Walsh 第 $k$ 次上为 $\rho^k$，故有恒等式
$$
                P_k B_R^\rho P_l=\rho^{k+l} P_k B_R^1 P_l .
$$
这证明任意固定双次数可去掉额外稀释。最后由第二坐标反射的反对易和迹范数收敛即得谱结论。
