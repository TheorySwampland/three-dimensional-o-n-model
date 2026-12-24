# 真点与普通窗只用一根实轴的稀疏高矩

**研究推导，待复核。** 取[留侧真点一访](front.md#区域和单位)的三维最近邻零场铁磁单位球面，固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态工作，先送热力学极限。沿用该页的内盒 $Q_r$、真点 $i$ 和非负体积窗 $f$。取 $1<\rho<3/2$ 的可积二荷纪录，$g=g_r,\ b=b_r,\ c=b/g,\ I=\delta_i/\sqrt g$。本页没有 $c$ 的下界假设，也不需要 W。

## 结论

取 $X=\sqrt2 s^a$，$a$ 为任一实单位轴。给两种只用这一轴的读数
$$
          D_1=X_I X_f,\qquad
          D_2=\frac{N}{(N-1)b}\,(X_i^2-2/N)X_f^2 .
$$
取[三向消矩](front.md#三向平移与单块高矩)的 $h,k,\ell,m_j,w_j,\nu_u$。允许沿任一带号坐标轴平移，以下用 $+e_1$。令
$$
   \mathcal U D=\sum_{j=1}^{hk}w_j
                   \sum_u\nu_u\tau_{m_je_1+u}D .
$$
对任意固定 $m,h\ge1$，
$$
   \boxed{\qquad
      \|\mathcal U D-\langle D\rangle\|_{2m}\lesssim_{m,h} k^{-1/32},
                         \qquad D=D_1,D_2 .
      \qquad}                                                       \tag{1}
$$
这里只用原图的真实自旋范数。$\mathcal U D$ 在余图上仍按原式读取，特别是常数 $2/N$ 不随余图半径改变。

## 三种平面词

取 $a$ 的一组正交补单位轴 $a'$，每次只用其中一个，记 $Y=\sqrt2 s^{a'}$，$z=(X+\mathrm iY)/\sqrt2$。有
$$
       X_i^2-2/N=\frac1N\sum_{a'}(X_i^2-Y_i^2),\qquad
       X_i^2-Y_i^2=2\Re z_i^2,\qquad
       X_f^2=(z_f^2+2|z_f|^2+\bar z_f^2)/2 .
$$
故 $D_2$ 只需处理
$$
       \Re W_d,\qquad
       W_d=c^{-1}z_I^2 z_f^d\bar z_f^{\,2-d},
                               \qquad d=0,1,2 .                    \tag{2}
$$
$d=0$ 的 (1) 已由[第一对标签与无放回抽样](../replica/anchor.md#代回真点读数)证明。$D_1$ 中的 $\Re(z_I\bar z_f)$ 已有[稀疏两窗高矩](front.md#块间的经验矩)。余下的 $\Re(z_I z_f)$ 和 $d>0$ 的各式原图均值为零。

可假定 $V(I,f)=\langle z_I\bar z_f\rangle=1$。确实可先按[第一对标签的代回](../replica/anchor.md#代回真点读数)，取 $V(I,f_0)\asymp1$ 的辅助体积窗 $f_0$，用 $f_0+t f$ 于 $t=0,1,2$，分别作有界归一并提取最高次。所有中间窗仍在固定倍数内盒，满足相同类型的高度界。

## 净荷非零的块

在任意 $2m$ 个互异块中，各选定一次平移和取原词或共轭的方向。以下块数固定为 $2m$，$k$ 仍是 (1) 里的稀疏参数。块距至少 $k^{46}r$。每块上的目标词暂不含 $c^{-1}$，以 $I_j,f_j$ 记这次平移后的两窗。称用原词的块为正块，共轭为负块。两种块数不相等则矩为零。

先在每块用默认词 $Z_j=z_{I_j}\bar z_{f_j}$，负块用其共轭，记 $C_0=\langle\prod_j Z_j\rangle$。由[默认表的估计 (2)](../replica/anchor.md#稀疏块和第一对标签)，$C_0\asymp1$，同样适用于任意子表。在正块上，从默认词到目标词有如下改变。

| 目标词 | 改变 |
|---|---|
| $z_I^2 z_f\bar z_f$ | 添 $+I,+f$ |
| $z_I^2 z_f^2$ | 添 $+I,+f,+f$，撤 $-f$ |

负块做相反号的改变。把每枚改变编号，添 $I$ 的权为 $c$，其余权为一，记作 $u_\alpha$。若仅实施一枚正块改变 $\alpha$ 和一枚负块改变 $\beta$，记所得矩为 $C_{\alpha\beta}$。则
$$
             C_{\alpha\beta}/C_0\lesssim_m
                       k^{-46}u_\alpha u_\beta .                   \tag{3}
$$
说明[默认表异块估计](../replica/anchor.md#稀疏块和第一对标签)在这里的用法。先只留有改变的两个块，其各自的净一荷词在距中心固定倍数 $r$ 的六张面上，反射范数至多为权的常数倍。正块的三种可能为
$$
                z_I^2\bar z_f,\qquad z_I |z_f|^2,\qquad z_I .
$$
第一种用[普通磁窗经过二荷](../offdiagonal/window.md#结论)，反射平方至多 $C b^2/g^2$。后两种用[逐对抽取](../reconnect/exchange.md#结论)即可。两块由[远处预测 (2)](../../continuity/prediction.md#结论)额外付 $O(k^{-46})$。相同估计适用于其中一个或两个净一荷词换成尚无默认标签的另一块的一枚普通腿，权取一。

再添其余默认对。记 $T$ 为两枚改变所依赖的默认对及已添的其它默认对，$P,Q$ 为下一对的正负两腿。以 $C(T;S)$ 表在 $T$ 上实施改变集 $S$ 后的矩，添普通腿也记作一枚改变。由[四标签三角式](../../large-charge/labelexchange.md#三角不等式)，
$$
       \sqrt{C(T;\alpha\beta P Q)C(T;\varnothing)}
          \le\sqrt{C(T;\alpha\beta)C(T;P Q)}
                     +\sqrt{C(T;\alpha Q)C(T;P\beta)} .
$$
若改变是撤 $-f$，在四标签式中用一枚负标签，其缺席即正向改变。其余未改变标签在两表中共同冻结。分母 $C(T;\varnothing)$ 和 $C(T;P Q)$ 均与一可比。按默认对总数归纳，允许改变处的块没有默认对而只添一枚普通腿。加下一对时，右边三份带改变的表均只从 $T$ 出发，第二项至多 $C_m k^{-46}\sqrt{u_\alpha u_\beta}$，第一项至多 $C_m k^{-23}\sqrt{u_\alpha u_\beta}$。这给出 (3)。

现在以全部默认块作基准。设 $C_S$ 表实施一组正负数相等的改变之后的矩。由[任意标签根式交换 (1)](../reconnect/exchange.md#结论)，对任一正向改变 $\alpha\in S$，
$$
             \sqrt{C_S C_0}
                  \le\sum_{\substack{\beta\in S\\\text{负向}}}
                         \sqrt{C_{S\setminus\{\alpha,\beta\}}\,
                                                        C_{\alpha\beta}} .
$$
确实，添正与撤负在该交换的同一侧，其余未变的标签为共同背景。经 (3) 逐对归纳得
$$
            C_S/C_0\lesssim_m
                  k^{-46|S|/2}\prod_{\alpha\in S}u_\alpha .
$$
对全组改变，权的乘积恰为 $c^{2m}$。所以恢复 (2) 的归一后，任意这些互异块的矩至多 $C_m k^{-46m}$。对 $\Re(z_I z_f)$ 直接从空表逐对抽取，每对都必须跨块，得到同一上界。

## 从互异块回到幂和

把 $\Re W_d$ 或 $\Re(z_I z_f)$ 的第 $j$ 块平移平均乘 $k w_j$，记为 $Y_j$。取 $d>0$。由上面的互异块估计和 $\sum|\nu_u|\lesssim_h1$，
$$
                |\langle e_{2m}(Y)\rangle|\lesssim_{m,h}1
$$
对初等对称式成立。同块有 $\|Y_j\|_{2m}\lesssim_{m,h}1$，仍用[体积二荷和普通窗的高矩](front.md#三向平移与单块高矩)。具体地，在偶次矩平面展开中保留真点的同号双腿，普通窗不论符号一律换成同块共同上界。取平移权的绝对值并放大为 $C_h r^{-3}$，则真点组成 $z_x^2$ 或其共轭的体积和，除以 $r^3 b$ 后的固定阶矩有界。一次读数只用普通磁窗。最后用[幂和与初等对称式的比较](sparse.md#每一块只取一次的高矩)，得 $\|k^{-1}\sum_jY_j\|_{2m}\lesssim_{m,h}k^{-1/2}$。合并净荷为零的情形即得 (1)。
