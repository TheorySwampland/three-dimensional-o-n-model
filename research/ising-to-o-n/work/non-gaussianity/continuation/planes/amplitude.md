# 四道相隔的壳消去游程的中间档

**研究推导，待复核。** 任意固定有限整数 $N\ge3$。沿用[条件角图游程](../response/excursion.md)，证明带二荷权的远游程在**所有距离档**可和。由此在[三、四分量的严格上增长改进](../response/bridge.md)中，若只要求 $x>1+1/3000$，推广到任意分量只剩异点混合径向导数的估计。本页尚未证明这个导数界，也未给出四点亏损的正底。

## 同表两臂下远游的四阶矩

在充分大三维偶周期格上用最近邻有界非负边强和零场单位球面。记 $z=s^1+\mathrm i s^2$，初图磁二点为 $G(i,j)=\langle z_i\bar z_j\rangle$。用[绝对时间密度](../../traceaxis/active.md#普通链的绝对时间)依次读 $w\to i$ 与 $f\to j$ 两臂，后读者扣除前一臂的实际占时，$\Pi_{ij}$ 为同表未归一测度，$q$ 为两条臂所余的平方半径。起窗 $w,f$ 非负，$i\ne j$。记 $R_q=R_q(i,j;D)$ 为该余图从 $i$ 到 $j$ 的普通桥中到过距离 $i$ 至少 $D$ 处的质量，距离取最大模。

取 $L\le|i-j|<2L$，$D\ge32L$，周期边长充分大使所用壳无绕行。在 $Q_D(i)$ 内要求
$$
 G(w,v),G(f,v)\le Ca,\qquad G(u,v)\le C(1+|u-v|)^{-\lambda},
                    \qquad 0<\lambda\le2.
$$
则
$$
 \boxed{\qquad
          \int R_q^4\,d\Pi_{ij}\lesssim a^2 D^{8-6\lambda}.
 \qquad}                                                           \tag{1}
$$
这里 $D$ 有界时可直接用 $R_q\le1$ 和 $\int d\Pi_{ij}\le\langle z_i z_j\bar z_w\bar z_f\rangle\lesssim a^2$。取 $D$ 充分大。

### 每对壳用一次双角式

给定余表 $q$，按相应的振幅律抽出第一平面全部振幅 $\rho_x=|z_x|$，点自旋已含实际半径。帽号表示在由此决定的 XY 角图中取期望或普通桥质量。前稿[逐步列的分块 (1)](../response/excursion.md#给定平面振幅的游程)给 $R_q=\mathbb E_{\rm amp}\widehat R$。一次抽取的同一张角图用于以下四道壳。

对 $b=1,2,3,4$，令 $\mathcal S_b$ 是起点距 $i$ 在
$[(4b+4)D/32,(4b+6)D/32]$ 内的所有有向最近邻边。不同壳上边端点彼此以及到 $i,j$ 的距离至少 $cD$。每条计入 $\widehat R$ 的路在每壳至少走过 $cD$ 步。记 $e=(h,h')$，$Z_e=z_h z_{h'}$，$\widehat H_e=\widehat{z_i z_j\bar Z_e}$。在壳上删掉一步，保留与其相接两端的停留，让 $i,j$ 同号。放开游程和配法，得
$$
                 \widehat R\ \lesssim\
                        D^{-1}\sum_{e\in\mathcal S_b}\widehat H_e ,
                     \qquad b=1,2,3,4.                             \tag{2}
$$
这里两端权含 $\rho_h,\rho_{h'}$，故删边所余因子为原边强除以二。与[游程删步](../response/excursion.md#一根直达线与四枚外端)相同，不要求这些步在实际时间下占据等长区间。

对一对不同壳 $b,c$ 定义
$$
      A_{bc}=\sum_{e\in\mathcal S_b,\ t\in\mathcal S_c}
                          \widehat{z_i^2 z_j^2\bar Z_e\bar Z_t},
      \qquad
      B_{bc}=\sum_{e\in\mathcal S_b,\ t\in\mathcal S_c}
                          \widehat{\bar Z_e Z_t}.
$$
每个角荷矩均实且非负。对两张整数角荷 $P,Q$ 用[双角比较](../../slow/angle.md#有限图)
$C(P)^2 C(Q)^2\le C(P+Q)C(P-Q)$。此式将两份独立角图上和角、差角各读一枚余弦作 Ginibre 比较即可，不限荷的腿数。在 $\widehat H_e,\widehat H_t$ 上使用时，和荷给 $A_{bc}$ 中的一项，差荷给 $B_{bc}$ 中的一项，后者还应乘 $\rho_i^2\rho_j^2\le1$。先开平方再用 Cauchy 求和，故
$$
        \widehat R^4
          \lesssim D^{-4}
          \left(\sum_{e\in\mathcal S_b,\ t\in\mathcal S_c}
                    \widehat H_e\widehat H_t\right)^2
          \le C D^{-4} A_{bc} B_{bc}.                              \tag{3}
$$

### 换配两对壳

直接合并同一对壳的 $A$ 和 $B$，会遇到两枚异号腿在同壳内抵消。用 (3) 于 $(1,2)$ 和 $(3,4)$，取几何平均再重排，
$$
           \widehat R^4\lesssim D^{-4}
                         \sqrt{(A_{12} B_{34})(A_{34} B_{12})}.
                                                                    \tag{4}
$$
以下只需估计交叉乘积。由 Jensen、Cauchy，只要两项的 $\Pi_{ij}$ 和振幅联合积分均至多 $C a^2 D^{12-6\lambda}$ 就有 (1)。

在固定的角图中展开 $A_{12} B_{34}$，记 $e_b\in\mathcal S_b$，$Z_b=Z_{e_b}$。用余弦 Ginibre 和和差公式，逐项放大至
$$
  \tfrac12\widehat{z_i^2 z_j^2 \bar Z_1\bar Z_2\bar Z_3 Z_4}
 +\tfrac12\widehat{z_i^2 z_j^2 \bar Z_1\bar Z_2 Z_3\bar Z_4}.
$$
这两张单表可以直接平均掉振幅。接回同表两条外臂，用 $\bar z_w z_i,\bar z_f z_j$，再放开配法。例如第一项得
$$
       \left\langle z_i^3 z_j^3 Z_4
                     \bar z_w\bar z_f\bar Z_1\bar Z_2\bar Z_3
       \right\rangle
          \lesssim a^2 D^{-6\lambda}.                              \tag{5}
$$
确实按[多标签与真空交换](../../../large-charge/labelexchange.md#多标签交换)依次抽对，两枚窗端分别付 $C a$，其余六枚负腿各只能配至 $i,j$ 或第四壳，每次都付 $C D^{-\lambda}$。这里没有在原图中分离两种颜色，也没有对角图的振幅律使用正关联。四枚壳边至多 $C D^{12}$ 组，另一项及 $A_{34} B_{12}$ 同样处理，完成 (1)。

## 全部游程档

写 $r=q_iq_j$，$k=K_{2,q}(i,j)=\langle z_i^2\bar z_j^2\rangle_q$，$U=k/r^2$。由[反幂矩及第一矩](../response/excursion.md#目前能覆盖的尺度)有
$$
   \int U^{5/2}\,d\Pi_{ij}\lesssim a^2 L^{-3\lambda},\qquad
   \int R_q\,d\Pi_{ij}\lesssim a^2 D^{2-2\lambda}.
$$
第一式用 $k^{5/2}\lesssim r K_{3,q}$，在两枚根上分别留有三次接合外加参数 $N/2$ 的空槽，故足以支付逆四次幂。按 Hölder 及 (1) 得
$$
 \begin{aligned}
     \int U R_q\,d\Pi_{ij}
       &\le
       \left(\int U^{5/2}\,d\Pi_{ij}\right)^{2/5}
       \left(\int R_q\,d\Pi_{ij}\right)^{7/15}
       \left(\int R_q^4\,d\Pi_{ij}\right)^{2/15}\\
       &\lesssim a^2 L^{-6\lambda/5} D^{2-26\lambda/15}.
 \end{aligned}
$$
另有[不限制中段 (6)](../response/all.md#两臂以后的二荷矩)，故
$$
  \boxed{\quad
   \frac{D L^3}{a^2}\int U R_q\,d\Pi_{ij}\lesssim
        \min\{D L^{3-13\lambda/6},\
                  D^{3-26\lambda/15}L^{3-6\lambda/5}\}.
  \quad}                                                           \tag{6}
$$
当 $L\le D<32L$ 时只需第一项。对 $\lambda$ 接近二，第一项随 $L$ 递减，第二项递增，在 $L=D^\theta$ 相等，其中
$$
      \theta=\frac{52\lambda-60}{29\lambda},\qquad
      \tau_*=(13\lambda/6-3)\theta-1 .
$$
因此对 $1\le L\le D$ 二进求和得 $C D^{-\tau_*}$。在 $\lambda=2$ 时 $\theta=22/29$，$\tau_*=1/87$。特别地，对 $\lambda\ge2-1/3000$ 有 $\tau_*>1/100$，稍减 $\lambda$ 也成立。这消去了此前 $D^{1/2}$ 至 $D^{3/4}$ 附近的空档。

## 严格指数所剩的假设

在[三维端点设定](../response/README.md#模型和判据)中，以 $\beta_*$ 的偶周期极限读数，仍不预设自发磁化起点。若在足够大偶周期图、所用的正平方半径余表 $q\le1$ 上对每对异点有一致界
$$
 \left|\partial_{q_i}\partial_{q_j}\log H(q)\right|
          \le C\frac{K_{2,q}(i,j)}{q_i^2 q_j^2},\quad
             H(q)=Z(q)\prod_h q_h^{N/2-1},                          \tag{7}
$$
$Z$ 为方向配分，则
$$
                 x=\limsup_R\frac{\log X_R}{\log R}>1+1/3000.
                                                                    \tag{8}
$$
不假设四点 Wick。这里的 (7) 是额外假设，尚未证明适用于任意分量。

为说明常数，反设 $x\le1+1/3000$，取 $\varepsilon$ 略大于 $1/3000$，$\lambda=2-\varepsilon$，$\tau=1/100$。按[首达稿的几何与极限次序](../response/bridge.md#假设和桥的质量)，令 $a=a_R=\sqrt{X_R/R^3}$，$R$ 取无穷多次宽二荷纪录。在[两外段的密度比](../../stair/outer.md#先扣两外段)中，同点导数非正对任意分量成立，异点用 (7)。对留盒质量积分、按高度平均，沿[游程分档](../excursion.md#对高度求和)求和。若两标记之间游程在 $[D,2D)$，可用高度数至多 $C D$，第一标记有 $O(R^3)$ 个位置，第二标记有 $O(L^3)$ 个位置。这些因素正是 (6) 左边的 $D L^3$ 及尚余的 $R^3 a_R^2/R\lesssim R^\varepsilon$。所以在首次抵达高度和从该点首次走出半径 $m$ 之间留出一段路时，其两外段对数密度比 $L_m>1$ 的质量按高度平均至多 $C R^\varepsilon m^{-\tau}$，因横跨该路段的游程至少 $m/2$。令 $m=\lceil C_2 R^{\varepsilon/\tau}\rceil$、$C_2$ 充分大，满足[首达正质量 (8)](../response/all.md#哪一步还依赖分量数)。

后续按该文任意分量的两桥矩和[首达稿 (2)](../response/bridge.md#假设和桥的质量)，(7) 的负部估计用于上界，即得同一首达桥平方和 $S_R$ 满足
$$
   R^{1-(5/3+(8+4\varepsilon)/(3\tau))\varepsilon}
            \lesssim S_R\lesssim_\zeta R^{9/10+3\varepsilon+\zeta}
                \quad(\zeta>0).
$$
在 $\varepsilon=1/3000$ 左幂大于 $0.910$，右幂不计 $\zeta$ 为 $0.901$。微增 $\varepsilon$ 再取充分小的 $\zeta$ 仍矛盾，得 (8)。$N=3,4$ 已有[更强下界](../response/bridge.md)，本页的用途是把高分量的这项指数问题进一步归约到径向导数。
