# 可见坐标上的旋转流与三荷

**研究推导，待复核。** 在[割内振幅](../onset/radius.md)的同一零场模型中，改用一张光滑截断函数。先对**全格**可见坐标取条件均值，再把条件旋转流平方。由两次局部分部积分，除最近邻项外，所得恰为一张给定振幅的圆周图上两个径向响应之差。最近邻项仍由 $R^3g_R b_R$ 控制。其余各项能以真实三荷控制，另有可保留的负项。

## 有限图恒等式

取任意零场铁磁单位球面图，固定有限 $N\ge3$，$J_{ij}\ge0$ 对称，$J_{ii}=0$。写 $s_i=(V_i,\operatorname{Re}z_i,\operatorname{Im}z_i)$，$X_i=V_i^1$，$Z_i=\operatorname{Re}z_i$，$q_i=1-|V_i|^2$。给出全格 $V$ 后，余角为边强 $J_{ij}\sqrt{q_i q_j}$ 的圆周图。记此图以均匀角为底的配分为 $\mathcal Z(q)$，$\partial_i$ 表 $q_i$ 偏导。对非负表 $w$ 和实表 $\psi$ 置
$$
  \begin{aligned}
      U&=Z_w,\qquad
      L_i=\mathbb E[Z_iU\mid V]=\tfrac12\widehat{z_i\bar z_w},
         \qquad K^X_{ij}=\mathbb E[X_iX_j\mid q],\\
      F_i&=\sum_j J_{ij}(X_i L_j-X_j L_i),\qquad
      F_\psi=\sum_i\psi_i F_i,\\
      A_{ij}&=\mathbb E K^X_{ij}\big[
          L_i L_j\,\partial_i\partial_j\log\mathcal Z
                              -\partial_i L_j\,\partial_j L_i\big]
                                 \qquad(i\ne j).
  \end{aligned}
$$
帽号表示圆周图平均，仍含端点半径。$K^X_{ij}\ge0$ 由可见方向图的实配对展开。$L_i\ge0$、$\partial_j L_i\ge0$、$\partial_i\partial_j\log\mathcal Z\ge0$ 对 $i\ne j$ 成立，由角图的正系数展开与 Ginibre。$F_\psi$ 也就是全图电流
$$
         \mathcal J_\psi=\sum_{\{i,j\}}
                J_{ij}(\psi_i-\psi_j)(X_iZ_j-X_jZ_i)
$$
乘上 $U$ 后向可见坐标的投影。对任意实表 $v$ 有
$$
 \boxed{\begin{aligned}
   \mathbb E[F_\psi X_v]
        &=\sum_{ij}(\psi_i-\psi_j)v_i w_j\mathbb E X_i X_j,\\
   \mathbb E F_\psi^2
        &=\tfrac12\sum_{i\ne j}(\psi_i-\psi_j)^2
         \left(J_{ij}\mathbb E L_i L_j+4 A_{ij}
                         - w_iw_j\mathbb E X_iX_j\right) .
 \end{aligned}}                                                     \tag{1}
$$
末行按有序点对求和。两份响应的次序很重要。单独丢掉第二份只给平方的上界。

令 $\mathcal D_i$ 只在 $i$ 转动 $X,Z$，$\mathcal D_i X_i=Z_i$，$\mathcal D_i Z_i=-X_i$，$D_i$ 表可见变量 $X_i$ 的普通偏导。用实际球面上的 $\mathcal D_i$ 分部积分，对任何光滑可见读数 $P$ 有
$$
             \mathbb E[(F_i+w_i X_i)P]=\mathbb E[L_i D_iP].
                                                                    \tag{2}
$$
取 $P=X_v$ 得 (1) 首行。因余下两轴，可见坐标密度在开球积上为
$$
      p(V)=\mathrm{const}\cdot
                    e^{\sum_{\{i,j\}}J_{ij} V_i\cdot V_j}\mathcal Z(q).
$$
$G_i:=F_i+w_i X_i= -D_i L_i-L_iD_i\log p$ 由 (2) 得到。$L_i$ 在 $q_i=0$ 消失。用角图展开，$\mathcal Z$ 及 $L_i\mathcal Z$ 对各平方半径是整函数，实区间上 $\mathcal Z$ 有正下界，故以下微分在固定图上光滑至边界。

对 $i\ne j$，再用两次同一伴随关系，
$$
 \begin{aligned}
   \mathbb E G_iG_j
     &=\mathbb E L_i D_i G_j
       =\mathbb E[(D_jL_i)(D_iL_j)-L_iL_j D_iD_j\log p]\\
     &=-J_{ij}\mathbb E L_iL_j -4 A_{ij}.
 \end{aligned}
$$
这里 $D_iL_j=-2X_i\partial_i L_j$，分部积分的边界项由 $D_i L_j=0$ 于 $q_j=0$ 消失。且 $\mathbb E G_i X_j=0$ 对 $i\ne j$，故
$$
          \mathbb E F_iF_j=-J_{ij}\mathbb E L_iL_j-4A_{ij}
                                         +w_iw_j\mathbb E X_iX_j .
                                                                    \tag{3}
$$
由 $\sum F_i=0$ 得 (1) 末行。

## 热项的一份三荷

在最近邻偶周期图，$J=\beta_*>0$，写
$$
       C_{ij}=\partial_i\partial_j\log\mathcal Z,\qquad
       k_3(i,j)=\langle z_i^3\bar z_j^3\rangle .
$$
对 $i\ne j$ 有
$$
 \boxed{\quad 0\le K^X_{ij} C_{ij}\le C,\qquad
                 \mathbb E K^X_{ij} C_{ij}\lesssim k_3(i,j).
         \quad}                                                     \tag{4}
$$
右侧没有振幅分母。要点是保留 $X_iX_j$，它与触及两星的同号二腿正交。

若 $|i-j|_\infty\ge3$，对角图边强度求导。以 $C_q(P)$ 表不带端点半径的角荷平均。按[能量协方差 (1)](../../embedding/energy.md#精确比较)，
$$
        0\le C_{ij}\le \frac{\beta_*^2}8
            \sum_{l\sim i,\ k\sim j}
            \sqrt{\frac{q_l q_k}{q_i q_j}}\, C_q(i+l-j-k).
$$
在所列四点把 $q$ 提到一，其余不动，得 $q'$。分子的非负角展开含 $\sqrt{q_iq_j}$，分母只变固定倍。再在两条边上用[角荷局部换位](../../embedding/energy.md#有界电荷的局部换位)得单项至多 $C C_{q'}(2i-2j)$。这也说明一致有界。对其余有界距离，直接在 $i,j$ 两颗星上作[偶整函数估计](../../../../phase-diagram/work/contraction/ramp.md#改动带内一个点的代价)即可。

说明乘着 $K^X_{ij}$ 恢复振幅。给出四点以外的 $q$，四点的条件密度与先验乘积可比。把四点的 $q$ 都限制在 $[1/4,1/2]$，条件概率有正底。角荷 $C_{q'}(2i-2j)$ 在此区间降回原角图至多损失常数，由[有限点升半径](../../../../phase-diagram/work/contraction/annulus.md#一根长度很短的边如何支付远处的多次标记)得到。任意原振幅处的 $K^X_{ij}$ 同样至多为限制区间中任一值的常数倍。为证后者，在可见方向图的实坐标正展开中，先将四点可见半径都升至一，分母有界倍。固定各方向分量的绝对值和每种颜色每条边副本数的奇偶，分子中的各个计数是独立有界参数 Poisson 限到相应奇偶，因自旋符号只给顶点奇偶约束。故这些星的期望总次数有一致上界，四点可见半径降到 $1/\sqrt2$ 的分子比由 Jensen 有正底。端点自身还有两个半径因子，也有正底。这个证明包括一维可见方向。

所以 $\mathbb E K^X_{ij} C_{ij}$ 至多为固定倍的
$$
      \mathbb E[K^X_{ij} q_i q_j C_q(2i-2j)]
                  =\langle X_i X_j z_i^2\bar z_j^2\rangle
                  = k_3(i,j)/6 .
$$
末式由正配对。两处都不能自配，$X$ 只能接 $X$，另两对的收缩各给二。$z_i^3\bar z_j^3$ 的六种配对各有相同权。对有界距离，$k_3$ 有固定正底，例如使有限路径的平面半径都至少 $1/2$ 后在角图只留这条路径即可。得 (4)。

## 远磁窗给一份正底

现在先取[端点的热力学极限](../../continuity/endpoint.md)，再取[宽二荷纪录](../twoplane/regular.md) $3/2<\rho<2$。用正光滑体概率窗除以 $\sqrt{g_R}$ 作 $v,w$，分别在 $0,Re_1$ 周围半径 $c_0R$ 的盒上，$c_0$ 固定充分小。取 $0\le\psi\le1$，在 $v$ 的支撑为一，在 $Q_{R/4}$ 外为零，逐格差至多 $C/R$。$v,w$ 各自二点有界且交叉二点有正底，见[轴点邻域](../twoplane/average.md#从近端换到一座可平均的盒)。写 $k_3(r)=k_3(0,r e_1)$。则对任意固定 $1\le t\le2$，
$$
 \boxed{\begin{aligned}
      1\lesssim\ & R(g_R b_R)^{1/3}\\
       &+\sum_{r\ge1,\ {\rm 二进}}
       R^3 r^3(1\wedge r/R)^2\,
       \left(g_R^{(2-t)/(3t)} b_R^{(2t-1)/(3t)}\right)
                         k_3(r)^{1-1/t} .
 \end{aligned}}                                                     \tag{5}
$$
$t$ 可逐档另取。还可在每档把括号换成 $b_R^{1/n}$ 并取 $t=n^2/2$，整数 $n\ge2$。若无穷和发散则只作形式上界。由[分离高荷](../armmass/commonthird.md#结论)，$k_3(r)\lesssim \min\{b(r)^3,b(r)^4/g_{\lfloor r/16\rfloor}\}$，其中 $b(r)=\max_{1\le l\le r}(l/r)^\rho b_l$。当 $R^3 g_R b_R\to0$ 时，(1) 右边最近邻项趋零，任何固定有限距离的总贡献也都趋零，故正底必须由发散距离上的响应差给出。这一步不用 W。

### 体窗可碰到待估的点

各点 $i$ 一致有
$$
           \mathbb E L_i\lesssim\sqrt{g_R},\qquad
           \mathbb E L_i^{n^2}\lesssim_n b_R^{n/2}.
                                                                    \tag{6}
$$
所列界在固定 $R,i$ 先取偶周期极限上界。一次矩直接用盒和与轴值上界。其余按[另一根磁腿](annulus.md#另一根磁腿)只需证 $\langle z_i^2\bar z_w^2\rangle\lesssim b_R$。当 $i$ 距窗中心大于 $2R$ 时同该处用反射即可。

否则对两枚窗标签 $j,k$，把三点距离下截一，令 $s=|i-j|\le r=|i-k|$，$l=|j-k|$，按二进分档，距离取最大范数。若 $l\ge s$，则 $l\ge r/2$，按[分离高荷 (1)](../armmass/commonthird.md#结论)，未乘权的单项至多为
$$
               C b(s)\sqrt{g_{\lfloor s/16\rfloor}g_{\lfloor r/32\rfloor}} .
$$
有 $O(s^3r^3)$ 项。若 $l<s$，则 $r\asymp s$，每项至多 $C b(s)g_{\lfloor l/16\rfloor}$，有 $O(s^3 l^3)$ 项。重合可把全部重合腿当作附加普通腿，或直接用实配对。当 $i=j$ 时只需 $C g_{\lfloor r/32\rfloor}$，当 $j=k$ 时只需 $C b(s)$。乘窗权 $O(1/(R^6 g_R))$，用[向内增长](../twoplane/regular.md#结论)和 $b(s)\lesssim (R/s)^\rho b_R$，第一种情形的内和按 $3-3\rho/2>0$ 可和，第二种按 $3-\rho>0$ 可和。故 (6) 成立。

将 $L_i$ 的一次和四次矩插值，得
$$
        \|L_i L_j\|_t\lesssim
             g_R^{(2-t)/(3t)} b_R^{(2t-1)/(3t)}
                    \qquad(1\le t\le2).
$$
再以共轭指数用 Hölder 和 (4) 即给 $A_{ij}$ 的上界，舍去式中非负乘积前的负号项。$n^2$ 次矩给出另一种选择。固定有界距离时整个差的绝对值也受 $C(g_R b_R)^{1/3}$ 控制。为见这一点，改用 (3) 的左侧，$F_i$ 只是有界多个 $L_k$ 乘有界因子的和，故 $\|F_i\|_2^2\lesssim(g_R b_R)^{1/3}$，而 $w_i^2\lesssim R^{-6}/g_R\lesssim (g_R b_R)^{1/3}$ 由纪录下界即得。

### 只对有限距离使用热力学极限

为免直接控制大环面上的三荷远尾，取截断 $\chi_D$ 在 $Q_D$ 上为一，在 $Q_{2D}$ 外为零，$D>10R$，逐格差至多 $C/D$。在有限图用
$$
 \mathbb E F_\psi^2
      =\mathbb E F_{\psi^2}F_{\chi_D}
       -\tfrac12\sum_{i,j}
          \big(\psi_i^2\chi_D(j)+\psi_j^2\chi_D(i)-2\psi_i\psi_j\big)
                                                \mathbb E F_iF_j .
$$
和式的系数非负且对角为零。用 (3)、(4)、(6) 后只对固定有限点对取极限上界。$k_3(i,j)$ 由轴向正转移至多为同最大坐标距的 $k_3$，故每档用最短的二进距离。左边按 (1) 首行和 Cauchy 有固定正底。

还需说明第一项消失。对每个固定 $R$，
$$
           \lim_{D\to\infty}\limsup_{\rm vol}
                         |\mathbb E F_{\psi^2} F_{\chi_D}|=0.
$$
首先 $\|F_{\chi_D}\|_2^2\lesssim_R D$。确实 $|U|$ 在固定 $R$ 时有界，把投影换回实际电流，按 $\sum\chi_D(i)\mathcal D_i$ 分部积分，
$$
    \mathbb E\mathcal J_{\chi_D}^2
       = \sum_{\{i,j\}} J_{ij}(\chi_D(i)-\chi_D(j))^2
                                   \mathbb E(X_iX_j+Z_i Z_j)\lesssim D .
$$
将 $F_{\psi^2}$ 所用的 $L_i$ 全部换成只取 $Q_{\lfloor D/2\rfloor}$ 的自由角图值，记所得为 $P$。则 $\mathbb E P F_{\chi_D}=0$，因 (2) 来自真实旋转，而 $\sum\chi_D(i)\mathcal D_i$ 对 $P U$ 就是全局旋转。按[一次短桥](annulus.md#一次短桥改用二荷)的同一出盒估计，所用任一 $L_i$ 及其替代值的期望绝对差至多 $C_R g_{\lfloor D/8\rfloor}$，这里直接用[触面与普通二点](../../continuity/real-wick.md#反射图和二阶球谐)的 (6)，两端并不需要相邻。差模有 $C_R$ 上界。故 Cauchy 给首项绝对值的极限上界为 $C_R\sqrt{Dg_{\lfloor D/8\rfloor}}$，由[磁红外振幅消失](../summable/vanish.md)趋零。这样先送周期，再送 $D$，最后才让 $R$ 增大，得到 (5)。
