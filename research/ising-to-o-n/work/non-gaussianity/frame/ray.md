# 一对插入的权趋零时逐格响应同向

**研究推导，待复核。** 有限零场铁磁球面图列，固定有限 $N\ge3$，不要求各点相同半径。本页把[有向反平均值](../schur/report.md)的报告轴取为一条任意类空方向。两个格点响应在这条方向异号时，报告要消耗二者之间的关联。这里保留未归一的量，以免对背景的大小另加假设。

## 定向的颜色

取实色 $\mathbf X=\sqrt2 s$。在前三色用
$$
       U_d=\mathrm i d_0 X^1-d_1 X^2-d_2 X^3,\quad
       [d,e]=d_0e_0-d_1e_1-d_2e_2 .
$$
$d$ 为实三列，$d_0\ge|(d_1,d_2)|$ 称为未来方向。每个 $U_d$ 可取自己的非负位置窗。给定偶数 $2m$ 个未来方向的插入，置
$$
        \nu(F)=c(-1)^m
              \left\langle F\prod_{a=1}^{2m}U_{d_a}(f_a)\right\rangle ,
              \qquad c>0,\qquad P=\nu(1)>0 .
$$
$P$ 可趋零。取两枚额外未来插入 $A,B$ 和一组位置 $k$ 及正权 $\ell_k$，$\sum\ell_k$ 一致有界。对 $T_k(d)=s_k U_d(k)$，$s_k>0$，定义实线性泛函
$$
       L_k(d)=-\nu(A T_k(d)),\qquad M_k(d)=-\nu(B T_k(d)).
$$
实配对或实锥符号给出它们在未来方向非负。记 $e=(1,0,0)$。假设
$$
 \begin{aligned}
       &-\nu(A B)\longrightarrow0,\qquad
                \sup_k(L_k(e)+M_k(e))\le C,\\
       &-\sum_{k,l}\ell_k\ell_l\,\nu(T_k(e)T_l(e))\le C .
 \end{aligned}                                                      \tag{1}
$$
则
$$
          \boxed{\quad
             \sum_k\ell_k\,\|L_k\wedge M_k\|\longrightarrow0 .
                  \quad}                                           \tag{2}
$$
这里范数可取任意固定坐标基下全部二阶子式的绝对值之和。没有假定任一行逐点离零。

## 报告一条类空方向

若 (2) 不成立，由 (1) 这些泛函的取值对集中在固定紧集，因 $e$ 为未来锥的内点。两个不成比例的非零泛函必有某个方向 $d$ 使取值严格异号，$d$ 必为类空，即 $[d,d]<0$。由紧性可沿子列固定 $d$、$\epsilon>0$，使一批总权至少 $\epsilon$ 的位置满足
$$
                  L_k(d)>\epsilon,\qquad M_k(d)<-\epsilon .
$$
用保持未来锥的共同 Lorentz 变换把 $d$ 变为纯空间方向。变换前后的矩相同，因为每份配对只读 $[\, ,\,]$；在以下具有整函数展开的报告中也可先按固定参数逐阶变换。于是报告 $S_k=T_k(d)$ 是实变量。取两个固定未来方向的差表示 $d$，写其相应插入为 $T_k^+,T_k^-$。这两方向之和可以取为某个内点。所有初始双线性负协方差在这两个方向上的和受 (1) 中用 $e$ 读的上界控制，常数只依赖所选方向。

以 $\nu/P$ 开始，按[有号配分上的报告](../schur/report.md#有号配分上的报告)给未停位置的 $S_k$ 独立布朗报告，速率 $q_k=P\ell_k$。归一配分比触及 $1/16$ 就全部停止。以末配分比重权后，这种停止的概率至多 $1/16$。以 $\operatorname{Cov}_t$ 表当时归一泛函的协方差，给未来方向的插入定义
$$
           D_t(U,V)=-P\operatorname{Cov}_t(U,V)\ge0 .
$$
$P$ 是初始常数。加入负平方及空间实场后，所有旧腿仍是[实锥方向微分](../../continuity/cone-source.md#实铁磁图)。实轴特化在归一配分非零时给出符号和[三阶判别式](../slow/array.md#实稳定多项式的一项微分界)
$$
          P^2|\kappa_t(U,V,W)|^2
                  \le \frac4P D_t(U,V)D_t(U,W)D_t(V,W) .
$$
按所引报告 (4)，$D_t(U,V)$ 的漂移率为
$$
           \sum_{l\ {\rm 未停}}\ell_l D_t(U,S_l)D_t(V,S_l),
$$
鞅系数为 $-P\sqrt{P\ell_l}\,\kappa_t(U,V,S_l)$。故两份估计中 $P$ 的尺度都已抵消。有限图上可直接在配分比下界内用停时期望，理由与该报告相同。

令
$$
  C_{kl}=\sum_{\sigma,\tau=\pm}D_t(T_k^\sigma,T_l^\tau),\quad
  R_k^U=\sum_{\sigma=\pm}D_t(U,T_k^\sigma),\quad
  H_k^U=D_t(U,S_k)\qquad (U=A,B).
$$
在上述异号位置中，由 (1) 可先舍去初始 $\sum_l C_{kl}\ell_l$ 大于固定常数的位置，仍留总权至少 $\epsilon/2$ 的集合 $E$。只在 $E$ 报告，以后行和也只对 $E$ 计算，包含已停位置。全部行和及 $R_k^U$ 在初时至多某个 $C_0$。任一行和或 $R_k^A,R_k^B$ 到达 $M$ 时停下该位置，或在 $H_k^A$ 降到 $\epsilon/2$、$H_k^B$ 升到 $-\epsilon/2$ 时停。取固定 $M>32(C_0+1)$。

在该位置停止以前，行和的绝对漂移率至多
$\sum_{l\ {\rm 未停}} C_{kl}\ell_l\sum_p C_{lp}\ell_p\le M^2$。
$R_k^U,H_k^U$ 的对应界用 $\sum_{l\ {\rm 未停}}C_{kl}\ell_l R_l^U$。$H_k^U$ 的二次变差率由三阶界和两项差的 Cauchy 至多为 $8 M^3$。故在固定充分短的时段 $[0,T]$ 内，任一位置早停的概率至多
$$
             1/16+3(C_0+M^2 T)/M
                            +2\cdot128 M^3 T/\epsilon^2 <1/2 .
$$
这里取 $M^2 T\le\epsilon/4$；前三个上穿用非负性和期望，两个变号门槛用停下的鞅二阶矩。

最后 $D_T(A,B)\ge0$。在每一个未停位置两根响应的积至多 $-\epsilon^2/4$，由漂移式
$$
             -\nu(A B)=D_0(A,B)
                   \ge (T\epsilon^2/8)\sum_{k\in E}\ell_k .
$$
初始均值由奇偶性为零。上式与 (1) 矛盾，证得 (2)。
