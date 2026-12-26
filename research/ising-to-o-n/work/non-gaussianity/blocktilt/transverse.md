# 极点尺度的实场横向张量在二荷与磁核可比时没有余项

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge4$。取[偶周期磁化率端点](../../continuity/endpoint.md)和该温度的周期热力学极限，假设 W 和可积二荷纪录。用正主磁窗 $M$，方差一，$\eta^4=1-\mathbb E_0 M^4/3$。在纵轴 $e$ 上加辅助实场 $tM$，$t\eta$ 落在任意固定的正紧区间。再假设
$$
                        \liminf_R b_R/g_R>0 .
$$

## 结论

沿任一共同子列，在主窗立方体 $D$ 内，[带场横向分解 (1)](../harmonic/transverse.md#结论)的独立余张量消失。即对任意内支横向无迹实对称矩阵窗 $T$，
$$
              \boxed{\qquad D(T)=\frac{\alpha}{2}
                       \int {:Y^{\mathsf T}T Y:},\qquad
                                 \alpha=1/\sqrt2.\qquad}             \tag{1}
$$
$Y$ 为原磁核 $G$ 的横向高斯场。特别有[横向二荷的二次均值近似 (2)](medium.md#结论)。三、四分量已有无需二荷比值条件的全区间结果，本页新增的是至少五个分量的情形。未涵盖 $b_R/g_R\to0$ 或任意缓慢的 $t\eta\to0$。

与[零场的分层小盒](screen.md)相比，用[极点实场软命中](incline.md)和[带场圈表](table.md)替换两端输入。用[随机移动的小盒](jitter.md)使磁平方投影能在普通方差中进行，因而不需要带场空间的反射正性。

## 一枚圈上的选择

取子列令 $b_R/g_R\to c>0$。按[圈表及其着色](table.md#圈表及其着色)取 $D$ 内的无色圈占用 $L_\gamma$，令 $\theta=N/2$。对紧盒 $K\Subset D$ 用有限测度
$$
     \int H\,d\lambda_K=
       \mathbb E\sum_\gamma L_\gamma(K)
                              \int_K H(L_\gamma,x)L_\gamma(dx).
$$
用[移动小盒 (1)](jitter.md#移动小盒)的概率密度 $v_m$，$v_{m,z}(x)=v_m(x-z)$，确定能量常数 $A_m$。置
$$
 \begin{gathered}
       t_z(L)=L(v_{m,z})/(\alpha A_m),\qquad
       T_{m,P}(L,x)=\mathbb E_{\rm box}\int v_{m,z}(x)P(t_z(L))\,dz,\\
       P_j(t)=(1-e^{-jc\alpha t})/t,\qquad
                   P_j(0)=jc\alpha,\quad j=1,2,\ldots .
 \end{gathered}
$$
在 $K$ 上计算时，足够大的 $m$ 只用到略大内盒中的 $L$。沿共同子列使 $T_{m,P_j}$ 在各 $L^2(\lambda_K)$ 弱收敛到 $q_j$，用递增穷竭盒，可取相容代表。$0\le q_j\le jc\alpha$，且 $q_j\uparrow q_\infty$。

以下矩估计对每个固定 $K$ 成立，
$$
                  \int T_{m,t^p}\,d\lambda_K
                         \le C_K^{p+1}p!\qquad (p\ge0).             \tag{2}
$$
用[单圈树和 (4)](table.md#两种求和)取 $w=\mathbf1_K,\ f=v_{m,z}$，用 $A_f\lesssim A_m$，再对固定紧集内的 $z$ 和盒平均即可。因此 $\int T_{m,P_1}^{-1}d\lambda_K$ 一致有界，因 $P_1(t)^{-1}\le C(1+t)$ 及 Jensen。按弱下半连续性，
$$
                            q_1>0\quad \lambda_K\text{ 几乎处处}.
$$

## 软命中上界

给单圈权 $d$ 写 $L_d(u)=\int u(x)d(L,x)L(dx)$。对任意非负光滑内支窗 $u$，有
$$
    \boxed{\qquad
      \mathbb E\sum_\gamma (L_\gamma)_{q_\infty}(u)L_\gamma(u)
          \le C(u),\qquad
      C(u)=\theta\alpha^2\iint u(y)G(y-z)^2u(z)\,dy\,dz .
           \qquad}                                                  \tag{3}
$$

确实，用 $u_m^+(z)$ 表 $u$ 在 $z$ 周围半径 $C r_0$ 内的上确界，覆盖所有移动小盒的支撑。先固定 $j$，则
$$
 \begin{aligned}
     &\mathbb E\sum_\gamma (L_\gamma)_{T_{m,P_j}}(u)L_\gamma(u)\\
     &\quad\le\alpha A_m\int u_m^+(z)\mathbb E_{\rm box}
        \mathbb E\sum_\gamma
             \big(1-e^{-jc L_\gamma(v_{m,z})/A_m}\big)L_\gamma(u)\,dz.
 \end{aligned}
$$
设 $\nu=v_{m,z}dx$，$H_\nu$ 为 $L^2(\nu)$ 上核 $G$ 的算子，$g_y(x)=G(y-x)$。用[连续圈表下的软命中](table.md#两种求和)，上式最后一行至多为
$$
     \theta\alpha^2\int u_m^+(z)\mathbb E_{\rm box}
          \int u(y)\,j\big(g_y,(I+jH_\nu/A_m)^{-1}g_y\big)_\nu\,dy\,dz .
$$
由[小盒的近等势估计 (1)](jitter.md#移动小盒)，$H_\nu/A_m$ 作用常数一后与一的差在二阶范数趋零，故预解式作用常数一后趋于 $1/(1+j)$。又
$$
    \int u(y)\|g_y-G(y-z)\mathbf1\|_\nu^2dy=o(1)
$$
对所用 $z$ 和盒移动一致，因为 $G$ 在有界区二次可积且平移连续。预解式算子范数至多一，故上界趋于 $j C(u)/(1+j)$。这里没有隔开 $y,z$。左边按 $\lambda_K$ 弱收敛，因单圈上的另一份 $L_\gamma(u)/L_\gamma(K)$ 在覆盖支撑的盒内有界。最后令 $j\to\infty$ 得 (3)。

## 保持普通二阶范数的比较

给 $N-1$ 根横轴编号为 $\mathbb Z/(N-1)$。对非零荷 $p$ 取该群的字符 $\chi_p$，在纵轴上补零。写
$$
 \begin{aligned}
      D_p[d](u)&=\sum_\gamma
            \chi_p(\xi_\gamma)(L_\gamma)_d(u),\\
      Q_p(u)&=\frac{\alpha}{2}
               \sum_{r\perp e}\chi_p(r)\int u{:Y_r^2:},\qquad
               \sigma=\frac{N-1}N .
 \end{aligned}
$$
$\xi_\gamma$ 仍在全部 $N$ 色均匀取值。将证明，对任意实多项式 $P$ 和有界非负内支窗 $u$，
$$
 \begin{gathered}
     d=P(q_1,\ldots,q_j),\qquad
     a=P(a_1,\ldots,a_j),\qquad
     a_j=\int_0^\infty P_j(t)t e^{-t}dt
                     =\frac{jc\alpha}{1+jc\alpha},\\
     \boxed{\qquad
               \mathbb E\sum_\gamma (L_\gamma)_d(u)^2
                                       \ge a^2 C(u).
            \qquad}                                                 \tag{4}
 \end{gathered}
$$
只需用到 $u$ 光滑的情形。把[反射比较的两种数值](../plateau/mirror.md#一组需要保持的双线性式)改成以下普通内积。

取表达式 $A$ 为有限个张量标记的乘积配有界内支位置核，再作有限复线性组合。标记 $i$ 带非零荷 $p_i$ 和一对权 $(d_i,a_i)$，前者是有界实单圈权，后者是实常数。记 $B$ 为有限个 $Q_p(u)$ 的线性组合。按下列规则计算。

* $V(A\bar A)$ 是把所有标记按 $D_{p_i}[d_i]$ 读出的乘积期望。按圈分组，每组内总荷为零才有贡献，每个非空组给因子 $\sigma$，因为纵轴上的字符为零。共轭项把核取共轭，荷反号。
* $J(A;\bar B)$ 对 $B=Q_p(u)$，每次选非空有序子表 $i_1,\ldots,i_k$，改用
$$
    \frac\alpha2\sum_{r\perp e}\overline{\chi_p(r)}\,\overline{u(y)}
       \left(\prod_{l=1}^k a_{i_l}\chi_{p_{i_l}}(r)\right)
       \alpha^k G(y-x_{i_1})\!
          \left(\prod_{l=2}^k G(x_{i_{l-1}}-x_{i_l})\right)
                   G(x_{i_k}-y)\,dy\prod_l dx_{i_l}.
$$
  其余标记按 $V$ 的真空规则，配上旧核，对所有子表求和。也就是说，$y$ 是一枚没有自配、两腿都接向子表的单独标记。

所需比较为
$$
           V(A\bar A)-2\Re J(A;\bar B)+\mathbb E|B|^2\ge0 .           \tag{5}
$$
全部权为 $(1,1)$ 时，由[横向磁链分解](../harmonic/transverse.md#结论)直接展开真实的 $\mathbb E|A-B|^2$。$D_p[1]=Q_p+E_p$，$E$ 与 $Y$ 独立；配对 $\bar B$ 的两条腿时，开链经过的每处都有两种分向，抵消因子 $1/2$，给出上式的 $J$。先对光滑分离变量核成立，再传给所有有界内支核。确实[逐表上界 (2)](table.md#指定配对)及其后的逐边版本给绝对连续密度，固定阶每个圈的边积可积，因 $B(r)$ 的平方局部可积。一般核按一致有界的简单张量有限和作几乎处处逼近即可。以下仍用 $B(r)$ 表短距包络，$B$ 不带半径时表磁测试。

## 复制一处标记

证明 (5) 对任意多次更新保持成立，每次允许把某个已有权变成
$$
                         (d q_j,\ a a_j) .                          \tag{6}
$$
可在同一表达式中更新多个位置，保留其它位置。先以 $t^{k-1}$ 代替 $P_j(t)$。在要更新处用[随机小盒的 $k$ 点测度 (2)](jitter.md#一组取点的平均密度)，第一点沿用旧位置和旧权，其余点权为 $(1,1)$。用各自的最小树分非零荷，$N-1\ge3$ 保证可行。对于每个固定盒尺度，这是有界位置核，因分荷只有有限种结果，按可测区域分开即可。每个位置先作盒平均，故在 $V(A\bar A)$ 中两份小盒是独立平均，(5) 可用于这批复制后的读数。

上述复制在 $V,J$ 中同时给出下列替换，误差随最小的盒层数趋无穷而趋零，
$$
                    (d,a)\longmapsto(d T_{m,t^{k-1}},\,a k!).        \tag{7}
$$

1. 将跨复制组的任意两点距离限制为至少 $\delta$ 所付的绝对误差为 $O(\delta^{3-2\rho})$，由[跨组碰撞 (5)](jitter.md#不同复制组的碰撞)。该页的组内边数条件确实成立。组内每簇荷和非零，不可能由闭合真空圈组成；若有开链标记，开链两端在单独的 $y$，所以该簇仍需向外出边。因而也可只限制旧标记位置互距至少 $\delta$，在复制盒直径小于 $\delta/4$ 后各组自动分离。
2. 固定旧位置的分离限制，把全组叶子分给同一枚真空圈时，所有字符之积等于旧字符，纵轴上也同为零。沿该圈的实际占用对新位置积分，第一点恰好乘上 $T_{m,t^{k-1}}$。有多处时可分别积分。按[分层小盒的树估计](jitter.md#对复制公式的作用)，有一组散落在不同圈上，或一部分在开链上一部分在真空中，其积分均趋零。
3. 开链上每组成一段，给定旧次序，各组有 $k!$ 种展开。每处新增一条边给 $\alpha G$，归一后每个展开的内部质量趋于一，外接边在分离位置可换回旧值。不成一段的部分由同一树估计趋零。此论证对各组的盒层数相互独立成立。
4. (7) 右边折回旧位置后也可一致撤去分离限制。对临时出现的多项式权，先截断到有界。由 (2)，$T_{m,t^{k-1}}$ 在每个固定 $L^p(\lambda_K)$ 一致有界。真空数值对每个权的充分高阶范数多线性连续，见[凸组合与连续性](../plateau/mirror.md#柱函数凸组合与连续性)，只需 $\sum_\gamma L_\gamma(K)^2$ 的全部固定矩。具体地绝对值可放开圈编号的互异限制，对每个标记用
$$
   \left\|\left(\int_K |d(L_\gamma,x)|\,L_\gamma(dx)\right)_\gamma
                       \right\|_{\ell^2}
       \le\left(\sum_\gamma L_\gamma(K)
                       \int_K |d(L_\gamma,x)|^2 L_\gamma(dx)\right)^{1/2},
$$
   再按所引处做 Hölder。$J$ 的开链部分在固定紧盒内按边积的可积性直接支付，不涉及这些单圈权。因此截断误差一致小。有界权时撤去距离限制只用绝对连续的可积密度。先取复制极限再令 $\delta\downarrow0$ 即得 (7)。

线性组合给出多项式 $P$ 的替换，第二个常数乘的是 $\int_0^\infty P(t)t e^{-t}dt$。由 (2)，对 $\lambda_K(dL,dx)v_{m,z}(x)dz$ 再作盒平均后，$t_z$ 的像测度有一致的小正指数矩。故 $P_j$ 可用实多项式在这些测度与 $te^{-t}dt$ 的任意固定有限阶范数下同时逼近。可用[指数权的多项式逼近](screen.md#反射选出全部权重)，Jensen 将误差传给 $T$，再用上面的多线性连续性。最后在任意尾部取盒层数的有限凸组合，令 $T_{m,P_j}$ 在 $L^2(\lambda_K)$ 中强逼近弱极限 $q_j$，由一致有界也在各固定有限阶范数中强逼近。凸组合在 $A$ 及其共轭中分别展开，(7) 的异层估计允许这样做。由此得到 (6)。

取 $A=D_p[d](u)$ 和 $B=aQ_p(u)$，其中 $d,a$ 取 (4) 的值，先用重复更新再线性组合。(5) 中第一项为 $\sigma\mathbb E\sum_\gamma (L_\gamma)_d(u)^2$，其余两项合为 $-\sigma a^2 C(u)$。这就证明了 (4)。

## 取尽非零贡献

令 $\mathcal A$ 为所有 $q_j=a_j$ 同时成立的集合。在 (4) 中可取 $d=\mathbf1_{\mathcal A},a=1$。具体先在前有限个坐标的紧盒内用连续函数有界逼近该点的指标，再用实多项式一致逼近，最后作可数交。由二标记的有限质量可取极限。因在 $\mathcal A$ 上 $q_\infty=1$，对非负光滑内支 $u$ 有
$$
    C(u)\le\mathbb E\sum_\gamma (L_\gamma)_{\mathbf1_{\mathcal A}}(u)^2
          \le\mathbb E\sum_\gamma (L_\gamma)_{q_\infty}(u)L_\gamma(u)
          \le C(u).
$$
中间两项取等，而 $q_\infty\ge q_1>0$ 在相应单圈取点测度几乎处处成立，故 $\mathbb E\sum_\gamma L_\gamma(u)^2=C(u)$。

因此 $D_p[1](u)$ 与 $Q_p(u)$ 的二阶矩一致。由独立余项分解，所有非零字符的余项为零。内部横轴转动及线性组合就给出 (1)，实窗可作非负窗的差。由固定平滑下的磁张量矩收敛和 $G^2$ 局部可积，撤去磁平方的平滑就给出所述二次均值近似。
