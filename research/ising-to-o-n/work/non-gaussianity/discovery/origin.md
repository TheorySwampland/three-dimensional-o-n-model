# 宏观分离对的三次矩初值

**研究推导，待复核。** 在[三次矩报告](column.md)的零场原图，四分量时两块等维，反号对称使所有 $\kappa_{ijk}(0)=0$。三分量时以下估计不用 W。用[快纪录](../symmetric/intersection.md#记号与结论)
$$
         1<\rho<7/6,\qquad B(s)=\max_{1\le l\le s}(l/s)^\rho b_l,
                 \qquad B(R)\lesssim b_R .
$$
在全格偶周期磁化率端点取态，$I\subset Q_{CR}$，$k\in I$，固定 $\epsilon>0$。有
$$
   \boxed{\quad
      \sum_{i,j\in I:\,|i-j|\ge\epsilon R}
                         \kappa_{ijk}(0)^2\ \lesssim_\epsilon R^6 b_R^6 .
          \quad}                                                     \tag{1}
$$
若再限 $\min(|i-k|,|j-k|)\le l$，$1\le l\le R$，右侧还能乘 $(l/R)^\eta$，$\eta>0$。特别 $I$ 为固定实心盒时，[每列的量](column.md#每一列的试验) $Z_k(0)$ 一致有界。证明把[两条普通桥的二次矩](../symmetric/intersection.md)的磁窗改成同一点的两枚根标签，在远端分格和反射各保留一次额外的 $b_R$。

## 三个颜色

用三根坐标 $X,Y,Z$，记 $D_i=X_i^2-Y_i^2$。给定 $|i-j|\ge\epsilon R$，按交换使 $|j-k|\ge\epsilon R/2$，将 $j$ 平移至零，记 $u=i-j,v=k-j$。固定 $k$ 时这对坐标确定原来两点。只须对 $u,v$ 都在 $cR\le |u|,|v|\le C'R$ 的环中求和，近对尾再要求 $|u-v|\le l$，允许处理 $l\ge\epsilon R/2$ 时直接放大常数。

由实色置换和每点坐标平方和为一，三枚对角无迹矩阵的期望三线性式是其乘积迹的倍数。把和式按三个色标相等、两个相等、全不等拆分即得，因为每份系数向量之和为零。$q$ 的矩阵立方迹为 $\pm 2/9$，而 $X^2-Z^2$ 与两枚 $D$ 的乘积迹为一。故
$$
      \kappa_{uv0}(0)=\pm\tfrac29\langle (X_0^2-Z_0^2)D_uD_v\rangle .
                                                                    \tag{2}
$$
对 $u\ne v$，按[对称矩阵切口](../tensor/cut.md#原格点恒等式)，右侧尖括号就是
$$
          M_{uv}=\int T_u T_v\,d\mu,\qquad
             \mu=\tfrac12\mu_{00},\qquad \mu(1)=1/N .
$$
用的是不带 $\sqrt2$ 的普通根磁腿。两枚全在余图时相减为零，只有一枚在余图时也是零。两枚均落在根桥时只留第一色的贡献。以下可先在有限图取 $\mu$，再取所需时间表的弱极限。$u=v$ 时直接用
$|\kappa_{uu0}(0)|\le C_{u0}(0)\lesssim b_R^2$，
由[单点拆成两个后验](../symmetric/rank.md#先删去短距对)得之。其平方和至多 $C R^3 b_R^4$，占 (1) 的 $O(1/Y_R)$。

## 远根的一次和高次

设 $U$ 是边长 $O(r)$ 的方块与该环的交，$1\le r\le R$，记 $T_U=\sum_U T_u$。有
$$
     \int T_U\,d\mu\lesssim r^3 b_R^2,\qquad
     \int T_U^m\,d\mu\lesssim_m b_R (r^3 B(r))^m
                                 \quad(m\ge3\ \text{为奇数}).         \tag{3}
$$
首式用[一次切口 (2)](../tensor/cut.md#原格点恒等式)。为证第二式，取互异的 $u_1,\ldots,u_m\in U$。仍按矩阵切口，有
$$
       2\int\prod_a T_{u_a}\,d\mu
                       \le\langle D_0\prod_a D_{u_a}\rangle .
$$
根上实际放奇数枚 $D$ 才有贡献，此时两根颜色相减给二。余图的 $D$ 乘积均非负，用同平面傅里叶展开即可。取全部标记都在桥上的一项即得。

用[分离多点 (1)](../twoplane/envelope.md#分离多点)，根上付 $O(b_R)$，其它点各付
$$
         C B(r)\left(1+\sum_{b\ne a}(r/|u_a-u_b|)^\rho\right).
$$
各括号乘积对所有位置求和至多 $C_m r^{3m}$。逐项给各点指定至多一条出边，先积叶，再以 Cauchy 及 $2\rho<3$ 积各圈，如[普通桥高次时间](../symmetric/intersection.md#一访和高次时间)。重复点可一次性处理。$T_U\ge 2m^2$ 时按权 $T_u/T_U$ 有放回抽 $m$ 点，因 $T_u\le1$，过半概率全异。较小时 $T_U^m\le C_m T_U$，再用首式及 $r^3 B(r)\gtrsim1$。得到 (3)。

## 平方和

当 $r\le|u-v|<2r$ 时有
$$
           M_{uv}\lesssim_\epsilon
                       b_R (r/R)^{1/2} B(r)^2.                      \tag{4}
$$
若 $r\ll_\epsilon R$，在两点附近取 $D_u D_v-\langle D_u D_v\rangle$。其间距阶为 $r$ 的六个反射范数至多 $C B(r)^2$，由四个分离的同平面二荷。用[反射预测](../../continuity/prediction.md#结论)传到距这对点及根都至少 $c_\epsilon R$ 的坐标分面，得额外的 $(r/R)^{1/2}$。根上的 $X_0^2-Z_0^2$ 在同一面的反射范数至多 $C_\epsilon b_R$。若 $r\asymp_\epsilon R$，三个点互相有宏观距离。沿其中一个坐标按三点排序，取最大间隙的中分面，孤立一端付 $C_\epsilon b_R$，两点一侧付 $C_\epsilon b_R^2$。需要让两点的两个张量同平面时，先用 (2) 的对称性把 $X^2-Z^2$ 放到孤立端即可。固定倍数超出 $R$ 的壳也并入最后一档。

取 $\theta=(m-2)/(m-1)$。在 (3) 的两项间插值得
$$
          \int T_U^2\,d\mu
               \lesssim_m r^6 b_R^{1+\theta}B(r)^{2-\theta}.
$$
用 $O((R/r)^3)$ 个放大方块覆盖一档点对，以 (4) 付一次上确界，以刚得的二次矩付另一次，得到
$$
    \sum_{r\le |u-v|<2r} M_{uv}^2
       \lesssim R^6 b_R^6 (r/R)^{7/2-\rho(4-\theta)} .
$$
因 $\rho<7/6$ 可取充分大的固定奇数 $m$ 使指数为正。二进求和，并用 $Y_R\gtrsim R^{3-2\rho}$ 处理同点，得到 (1) 及所述幂尾。
