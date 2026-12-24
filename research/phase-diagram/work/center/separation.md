# 测试点相隔任意远时的撤场

**研究推导，待复核。** 在三维最近邻单位球面铁磁中固定 $d\ge1$、$N\ge d+5$，以 $X$ 表示场轴，$Y$ 为其正交补中固定的 $d$ 维投影。另留与两者都垂直的两根轴 $Z,W$。取任意 $k$ 个格点组成的集合 $D$，令 $F$ 为各点 $Y$ 坐标的光滑函数，全部二阶偏导绝对值至多一。逆温度在正紧区间，$\nu_{\beta,0}$ 表示沿 $X$ 方向撤场的平移不变态。则有
$$
 \boxed{\begin{aligned}
 |\nu_{\beta,h}F-\nu_{\beta,0}F| &\le C^k h^{1/47},\qquad 0<h\le1,\\
 |\nu_{\beta',0}F-\nu_{\beta,0}F| &\le C^k|\beta'-\beta|^{3/119}.
 \end{aligned}}                                                     \tag{1}
$$
常数不读点间距离。无需 $m_*=0$。特别地，对 $N\ge6$，$F=Y_0Y_x$ 可取全部位移，且 $C$ 固定。相比[原任意间距估计 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/power.md#一可见投影的定量比较)，这里处理较少的可见坐标和光滑测试，给出较大的指数。与[固定直径估计 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md)相比，不以直径计费。

## 记录与转动

先按每根 $Y$ 坐标分别共同变号，对 $F$ 平均，不改所求期望。以下 $F$ 均已作此平均。在偶周期图上以 $\mu$ 为真实场 $h X$ 的 Gibbs 律，$M=\mu X_i$，$c=h\sum_j\mu(W_i W_j)^2$。沿用[部分记录](sparse.md)中的记号，给定 $Y_S$ 表示给定各点的 $d$ 个坐标。其平方估计 (6) 改为
$$
 \|\mathcal L\psi\|_2^2\ \ge\
    \mathbb E\sum_{i,j\in S} M_{ij}^{S}(a)
                           \|\partial_j\partial_i\psi\|_{\rm HS}^2 .  \tag{2}
$$
说明多坐标时的证明。先将该文全记录的 $q,g$ 改用 $Y_i,w_i$ 的内积和 $\operatorname{div}_i w_i$。每个记录点的正交变换取由
$\dot Y_i=w_i W_i,\ \dot W_i=-w_i\cdot Y_i$
生成的单参数群。真实试验仍只加 $\delta(\operatorname{div}_i w_i) W_i$ 的场并随转动给定全部 $d$ 个可见坐标。二阶项 $F''_0$ 中的 $w_i^2$ 改为 $|w_i|^2$。边权的二阶导数中含 $W$ 的部分恰为 $-J_{ij}|w_i-w_j|^2 W_iW_j$，其它部分只读 $Y$。因此同一条件证明可用，全记录等式用[向量高度的分部](../../../ising-to-o-n/work/longitudinal-zero/vector-height.md#两个一阶公式)。像稠密性按该文的[像稠密性](../../../ising-to-o-n/work/longitudinal-zero/vector-height.md#像的稠密性)，系数 $m_i^a/(1-|Y_i|^2)$ 对记录点仍光滑严格正，只需在 $S$ 的乘积球面上提升。

取一族不交点组 $B$，每组大小至多 $k$，并取 $F_B$ 为支在该组的上述测试。设 $S$ 是其中若干组的并。对 $i,l\in S$ 属于同一组、$j\in S$，定义
$$
       H_{il;j}^{S}(a)=\mathbb E[Z_i W_l W_j(a\cdot Z)\mid Y_S],
              \qquad R_{il;j}^{S}(a)=\frac{H_{il;j}^{S}(a)^2}{M_{ij}^{S}(a)}.
$$
给定除 $Z,W$ 符号以外的一切，符号均值给出 $H\ge0$。将证
$$
  \operatorname{Var}_\mu\sum_{B\subseteq S} F_B
       \le C k\sum_{B\subseteq S}\sum_{i,l\in B}\sum_{j\in S}
                                    \mathbb E R_{il;j}^{S}(a).        \tag{3}
$$
条件平均在 $\mu$ 下取。固定一根可见轴 $\alpha$，令 $D_\alpha$ 为该轴与 $W$ 的全图转动，$D_\alpha Y^\alpha=W$。对每个 $i\in B$，取 $P_{i\alpha}$ 满足 $D_\alpha P_{i\alpha}=-\partial_{i\alpha}F_B$。确实，绕圈的被积函数在相差 $\pi$ 处反号，可以取其零均值原函数。具体可取
$$
         P_{i\alpha}(s)=\frac1{2\pi}\int_0^{2\pi}
                              (\pi-u)\partial_{i\alpha}F_B(s(u))\,du .
$$
这里 $s(u)$ 是共同转过 $u$ 后的自旋。故只读 $Y_B,W_B$，每个 $W_l$ 的偏导模至多常数。

由 (2) 的分部公式及共同转动，每个分量的配对为
$$
   \mathbb E[(a\cdot Z)Z_i(\partial_{i\alpha}F_B)w_{i\alpha}]
     =\sum_{j\in S}\mathbb E[(a\cdot Z)Z_i W_j P_{i\alpha}
                                      \partial_{j\alpha}w_{i\alpha}] .
$$
固定除两组符号以外的资料。$W$ 的零场符号图按开簇独立给公平号。只翻转含 $j$ 的簇，$P_{i\alpha}$ 的变化至多 $C\sum_{l\in B,\ l\leftrightarrow j}|W_l|$。故条件于 $Y_S$，$(a\cdot Z)Z_iW_jP_{i\alpha}$ 的均值模至多 $C\sum_{l\in B}H_{il;j}^{S}(a)$。对 $i,j,\alpha$ 合用 Cauchy，组内对 $l$ 至多损失 $k$。再用 (2) 及像稠密性得 (3)。

## 以整组为单位揭示

各组以概率 $p=h/t\le1/2$ 独立取入 $S$，其中 $t\le M,\ t\log(2/h)\le M$。令 $a_S=h\mathbf1+t\mathbf1_S$。记 $a_{S,B,C}$ 为把组 $B,C$ 强制加入后所得的辅助源。若有点未在这些组中，补成单点组并令其测试恒为零。

使用[补充记录](reveal.md#两点以内的补充记录)的同一证明。一次多给出 $x$ 的 $d$ 坐标，条件 $W$ 二点至多放大常数倍，$X$ 条件均值变化仍至多 $C K_{ix}^S$。后者在[导数证明](reveal.md#新读数引起的条件均值改变量)中选一根与 $X$、全部可见轴、所钉整根自旋垂直的轴即可。整组逐点揭示，$m_i^S=h\sum_j K_{ij}^S$ 的改变量至多 $C^k\sum_{x\in B}K_{ix}^{S}$，右边用揭示前的记录。按[下尾估计 (3)](reveal.md#下尾)对每个组运行一个时钟，每次跳跃的平方及六次方用该组各点相应幂次之和乘 $C^k$ 即可。因此
$$
      \max_i\Pr(m_i^S<M/2)\le P:=C^k c/(t^3 M^4).
$$
二点四次矩和行和仍给 $h\sum_j\mathbb E(K_{ij}^S)^2\le M^{2/3}c^{1/3}$。

把 $B,C$ 两组强制加入，给定新增记录后 $M_{ij}(a)$ 至少保留 $C^{-k}\prod_x (1-|Y_x|^2)^2$，$H_{il;j}(a)$ 至多放大 $C^k$，各结论逐点使用[两根轴的开边比较](reveal.md#两点以内的补充记录)，这里两边使用同一 $a$。新增点的 $Y$ 投影在给定旧记录下的联合密度相对乘积先验至多 $C^k$。因 $N-d>4$，先验下 $(1-|Y_x|^2)^{-2}$ 可积。因此对新增记录平均后，$R_{il;j}(a)$ 至多放大 $C^k$。由此对全部组的测试和应用与[抽样式 (3)](thinning.md#辅助源与抽样)相同的方差凸性，得
$$
 \frac hV\operatorname{Var}_\mu\sum_B F_B
  \le \frac{C^k}V
        \sum_B\sum_{i,l\in B}\sum_{C}\sum_{j\in C}
       \big(h+t\mathbf1_{\{B=C\}}\big)
                \mathbb E R_{il;j}^{S}(a_{S,B,C}).                  \tag{4}
$$

## 两个测试点可任意分开

以下写 $K=K^S,m_i=m_i^S,a=a_{S,B,C},H=H_{il;j}^S(a)$。有
$$
       M_{ij}^S(a)\ge t H,\qquad
       H\le 2\big[(K a)_i K_{lj}+(K a)_l K_{ij}\big].                           \tag{5}
$$
首式保留 $a\cdot W$ 在 $l$ 处的一项。第二式先在给定 $Y_S$ 后取任意 $b\ge0$。按[实场二次项](../../../ising-to-o-n/work/ising-ii/prism/flow.md#二阶支配)，
$\langle Z_i W_l(b\cdot Z)(b\cdot W)\rangle\le (K b)_i(K b)_l$，给定的坐标仍用二次惩罚逼近。取 $b=a+s\mathbf1_j$，左端保留 $s H$，右端除以 $s$ 后优化即得 (5)。

用[抽样尾 (5)](thinning.md#两项抽样尾)时，一组的和至多为 $k$，强制加入也只多两组。故有与 $C$ 无关的非负 $D_i$，满足
$$
        (K a)_i\le C^k(m_i+M)+D_i,\qquad
                            \mathbb E D_i^2\le C^k h^{10}.
$$
在 $m_i,m_j\ge M/2$ 时，$M_{ij}^S(a)\ge c_1 M^4$ 由[同点谐波比较 (7)](thinning.md#好点项与对角项)。于是 (4) 的这部分至多 $C^k M^{-4}(t+M^{2/3}c^{1/3}+h^{10})$。确实对 $j$ 求和只需 $h\sum_j K_{lj}^2\le1$、其平均的泡图改进及同组至多 $k$ 项。

若 $i$ 或 $j$ 坏，使用 $R\le H/t$。$D_i,D_l$ 乘二点的项用 $h\sum_j K_{ij}=m_i\le1$ 处理。对其它项，若 $i$ 坏，固定 $i,l$ 对 $j$ 求和，第一项中 $m_i+M\le 2M$ 且 $h\sum_j K_{lj}\le1$，第二项中 $m_l+M\le2$ 且 $h\sum_j K_{ij}\le M/2$。若 $j$ 坏，固定 $j$ 对 $i,l$ 求和，两项都用 $h\sum_i K_{ij}\le M/2$，重数至多 $k$。同组内的 $t$ 项用 $K\le1,\ t\le M$。所以坏点总费用至多 $C^k(MP+h^5)/t$。由此得到
$$
 \frac hV\operatorname{Var}_\mu\sum_B F_B
 \le C^k\left[
      \frac{t+M^{2/3}c^{1/3}}{M^4}
        +\frac{c}{t^4 M^3}+h^2\right].                               \tag{6}
$$

## 求和与积分

将 $D$ 的全部平移按是否相交作图，最大度至多 $k^2$，故可分为 $k^2+1$ 批组内不交的平移。对 $F_\Sigma=\sum_x F_x$ 用方差平方根的三角不等式，(6) 仍成立，只需改变 $C$。另有
$$
           \frac hV \operatorname{Var} F_\Sigma\le C^k M ,
$$
这是[正场投影方差](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)保留条件磁化的结果。因为已在各坐标作反号平均，$\max_i|\partial_iF_\Sigma|\le C^k$。

在 $M\ge h^{1/47}$ 时，取 $t=h^{1/10}M^{3/10}$。对充分小的 $h$ 有 $2h\le t,\ t\log(2/h)\le M$，且 $M^{2/3}c^{1/3}\le Ct+o_V(1)$，用[周期泡图](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#一正场周期图上的横向平方和)。故
$$
 \frac hV\operatorname{Var}F_\Sigma
       \le C^k h^{1/10} M^{-37/10}+o_V(1)\qquad (M\ge h^{1/47}).
$$
对其余 $M$ 用上面的直接界，得到
$$
 \frac hV \operatorname{Var}F_\Sigma\le C^k h^{1/47}+o_V(1),
 \qquad
 M\frac hV \operatorname{Var}F_\Sigma\le C^k h^{2/47}+o_V(1).
$$
误差只须在固定的正场紧区间上随体积增加一致消失。

由平移不变、纵横比较和[键能方差](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)，
$$
      h|\partial_h\mu F|\le C^k h^{1/47}+o_V(1),
      \qquad
      |\partial_\beta\mu F|\le C^k h^{-5/6+1/94}+o_V(1).
$$
先在两个正场之间或固定正场下两个温度之间积分，再取体极限。下端向零时使用撤场局部极限，得 (1) 第一式。选 $h=|\beta'-\beta|^{141/119}$ 比较两次撤场和中间的温度积分，得 (1) 第二式。场强或温差离零时也可直接将反号平均后的函数减去常数再用二阶导数上界。
