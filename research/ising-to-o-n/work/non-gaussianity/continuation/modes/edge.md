# 用不对称的双角插值估计三荷终点商

**研究推导，待复核。** [两条旋转式](../response/bulk.md#有限图)中的三荷项可以单独得到幂次改进。关键是用高次角核的行和加权三荷质量，再沿电荷方向作不对称插值，使两个端点都留下三根跨点配对。全篇允许任意固定有限整数 $N\ge3$。所得上界仍有幂损失，未证明临界四阶亏损有正底。

## 有限图结论

沿用上引有限零场连通铁磁图的 $z=(X+\mathrm iZ)/\sqrt2$、$F=z_f$、$M=X_f$、$G_{ik}=\mathbb E z_i\bar z_k$、$a_i=\mathbb E z_i\bar F$。各点入射耦合之和有一致上界，$f\ge0$，$\mathbb E M^2=1$，$\delta=1-\mathbb E M^4/3$。帽号只给定第三根实轴 $Y$，故
$$
  T_{ij}=\widehat{z_i^3\bar z_j\bar F^2},\qquad
  Q_{ij}=\tfrac12\widehat{z_i z_j\bar F^2}.
$$
在非空点集 $D$ 上要求 $f_i\ge h>0$。令
$$
 A=\sum_{i\in D}\mathbb E z_i^3\bar F^3,\qquad
 W=\sum_{i,k\in D} a_i^2 a_k G_{ik}^3.
$$
则常数只依赖分量数和耦合度上界，有
$$
 \boxed{\quad
 S:=\mathbb E\sum_{i,j\in D}\frac{T_{ij}^2}{Q_{ij}}
  \ \lesssim\ \frac A h\min\left\{1,
                     \left(\frac{W}{A^2}\right)^{1/17}\right\}.
 \quad}                                                        \tag{1}
$$
由[旋转式 (1)、(2)](../response/bulk.md#有限图)取 $u=\mathbf1_D,v=0$，立即得到只用原图矩的下界
$$
  \delta\ \gtrsim\
   \frac{A^2}{\displaystyle\sum_{i,k\in D}(G_{ik}^3+a_i a_k G_{ik}^2)
             + (A/h)\min\{1,(W/A^2)^{1/17}\}} .          \tag{2}
$$

## 高次角核与三荷质量同时平均

进一步给定平面外所有坐标，条件期望记作 $\langle\cdot\rangle_*$。写 $z_i=\lambda_i w_i$，其中 $|w_i|=1$，$\lambda_i>0$ 几乎处处，角图的 Fourier 矩记作 $C(\cdot)$，电荷用点名表示。写
$$
 b_{ik}=C(i-k),\quad B_i=\sum_{k\in D}b_{ik}^{18},\quad
 L_i^*=\langle z_i^3\bar F^3\rangle_* .
$$
先证
$$
                \mathbb E\sum_{i\in D} B_i L_i^*\lesssim W .   \tag{3}
$$
固定三枚磁标签 $x,y,l$，令 $U=3i-x-y-l$，$J=i-k$。对 $U+jJ,J$ 应用[双角 Gram 式](../../elliptic/forecast/gram.md#两份角度)，
$$
 b_{ik}^2 C(U+jJ)^2\le C(U+(j+1)J)C(U+(j-1)J).
$$
故 $\log C(U+jJ)-j^2\log b_{ik}$ 是 $j$ 的离散凸函数。连通正边图上平衡电荷角矩严格为正，直接将边 Fourier 展开并沿树输运即可。取端点 $3,-6$，有
$$
 b_{ik}^{18} C(U)\le C(U+3J)^{2/3}C(U-6J)^{1/3}.
$$
两端电荷在 $i,k$ 的指定部分分别为 $(6,-3)$ 和 $(-3,6)$。这使得同一套双点三荷上界可用于两端。

将左端乘 $\lambda_i^3\lambda_x\lambda_y\lambda_l$ 再平均时，可先补入 $\lambda_i^2\lambda_k^4$，只损失固定倍数。确实条件于其余点的平面外报告，两点的报告密度和独立球面先验相比上下有界。角图的非负 Fourier 矩随两半径递增，见[三荷与三维](../../replica/visit.md#三荷与三维)中对圆周 Ginibre 的使用。于是把两半径都限制到至少 $1/2$ 保留固定比例，即使磁标签重合也成立。若 $i=k$ 只限制一个半径。

补全后的半径恰好是以下两种带标签角矩所需半径的加权几何平均。对报告和带权磁标签同时用 Hölder 得
$$
 \mathbb E\, b_{ik}^{18} L_i^*
 \lesssim
 (\mathbb E[z_i^6\bar z_k^3\bar F^3])^{2/3}
 (\mathbb E[z_k^6\bar z_i^3\bar F^3])^{1/3}
 \lesssim G_{ik}^3 a_i^2 a_k .
$$
最后一步用[多荷积和式](../../discovery/charge.md#带重数的两端)。求和即为 (3)。若只估计 $\mathbb E B_i$ 再把 $L_i^*$ 放大为条件磁矩，就会丢掉 $a_i^2 a_k$。

## 两种权的分档求和

在条件圆周上记
$$
 T_{ij}^*=\langle z_i^3\bar z_j\bar F^2\rangle_*,\quad
 Q_{ij}^*=\tfrac12\langle z_i z_j\bar F^2\rangle_*,\quad
 m_i=\langle w_i\bar F\rangle_*,\quad V=\langle|F|^2\rangle_*,
 \quad p_{ij}=m_i b_{ij}/m_j .
$$
条件 Cauchy 把 $S$ 上控为 $\mathbb E\sum_{i,j\in D}(T_{ij}^*)^2/Q_{ij}^*$。由[两种单访](../../replica/visit.md#两种单访)有 $0<p_{ij}\le1$。用[三荷与二荷比较 (10)](../response/bulk.md#只用一份二荷终点律来支付差值)得
$$
  T_{ij}^*\lesssim p_{ij}Q_{ij}^*,\qquad
  Q_{ij}^*\lesssim \lambda_i\lambda_j m_i m_j .
$$
具体地，记 $r_i^*=\lambda_i m_i$，$H_{ij}^*=\langle z_i^2\bar z_j\bar F\rangle_*$，
则 $T_{ij}^*/Q_{ij}^*\le 6H_{ij}^*/r_j^*\lesssim\lambda_i^2 p_{ij}$。第二式直接用条件图的多荷积和式。

取二进 $p=1,1/2,\ldots$，记 $\sum_p'$ 为限制在 $D^2$ 中 $p/2<p_{ij}\le p$ 的求和。由 $\sum_j f_j T_{ij}^*=L_i^*$（全图求和）及 (3)，
$$
 \mathbb E\sum_p' T_{ij}^*\le A/h,\qquad
 \mathbb E\sum_p' B_i T_{ij}^*\lesssim W/h .                  \tag{4}
$$
固定 $j$ 再按 $s\le m_i<2s$ 分组，$s$ 取二的任意整数次幂。每组的起点集合 $E$ 满足
$$
              \sum_{i\in E}1/B_i\lesssim p^{-18}.
$$
这正是[双副本二访计数](../../replica/visit.md#哪些起点能有较大的返回概率)在指数 $18$ 的结论。因 $m_i\le\sqrt V$，乘以 $2s$ 后在所有非空组上求和，得 $\sum_{i:\ p/2<p_{ij}\le p}m_i/B_i\lesssim\sqrt V p^{-18}$，起点只取 $D$。由 $\sum_{j\in D}\lambda_j m_j\le V/h$，
$$
 \mathbb E\sum_p' T_{ij}^*/B_i\lesssim
  p^{-17}\mathbb E[V^{3/2}]/h\lesssim p^{-17}/h .           \tag{5}
$$
末步用条件 Jensen 和原图磁四阶矩界。

以 (4) 第一式或 (4) 第二式与 (5) 的几何平均估计，得到
$$
 \mathbb E\sum_p' (T_{ij}^*)^2/Q_{ij}^*
  \lesssim h^{-1}\min\{p A,\ p^{-15/2}\sqrt{W}\}.
$$
在交点两侧求几何级数即证 (1)。

## 三维量级

取[周期磁化率端点及选态](../beyond/README.md#模型和目标)，不作有序阈值等同。用固定实心盒的指标或光滑非负非零紧支窗按 $\mathbb E M^2=1$ 归一，$D$ 是窗有正底的一座内盒，$n=|D|\asymp R^3$。举例假设一列上 $g_R=G_{0,Re_1}\asymp R^{-1}$ 且 $A\gtrsim n g_R^{3/2}$。后一项是额外假设。由[普通核的逐点尺度比较](../../../continuity/prediction.md#逐点的尺度比较)与红外界，窗方差在归一前为 $\asymp R^5$，故 $h\asymp R^{-5/2}$，$a_i\lesssim R^{-1/2}$。多荷积和式给 $A\lesssim nR^{-3/2}$。此处均可先在每个固定 $R$ 上从充分大周期图传递 (2)，因为它只涉及有限个原图矩。

由 $\sum_{k\in D}G_{ik}^3\lesssim\log(2R)$ 有 $W\lesssim nR^{-3/2}\log(2R)$，故 $W/A^2\lesssim R^{-3/2}\log(2R)$。式 (1) 的费用上界为 $O(nR^{31/34}\log^{1/17}(2R))$，(2) 的分母第一项为 $O(n\log(2R))$。因此
$$
                     \delta\gtrsim R^{-31/34}\log^{-1/17}(2R).
$$
这改进了只用 $T_{ij}^*\lesssim Q_{ij}^*$ 得到的三荷费用 $O(nR)$。在同时满足[二荷纪录](../crossing/tail.md#结论)且二荷尺度也为 $R^{-1}$ 时，已有的二荷下界更强。这里没有得到 $O(n)$ 的三荷费用，也没有证明三荷质量下界必在无穷多个尺度上成立。
