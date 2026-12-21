# 在受限穿越的两个端点保留局部响应

**研究推导，待复核。** 用[实心柱](slab.md)的 $D_r,P_0,P_1$，$u\in P_0,\ v\in P_1$，$a=u-e_1,\ b=v+e_1$。取 $d=\lfloor r/4\rfloor$，$A=a+Q_d,\ B=b+Q_d$。两块互不相交，但可分别伸入实心柱。辅助图 $\Lambda$ 至少含柱和这些端点块内以及两条切边上的全部原临界耦合。记
$$
 d\Sigma(\sigma)=
   \sum_{u\in P_0,v\in P_1} \mathbf1_{\{\sigma\subset D_r\}}\,
                                          d\mu^\Lambda_{uv}(\sigma),
$$
其中 $\sigma$ 保留实际时间。沿受限开迹读到的剩余半径场是 $p$，改图 $\Lambda^\sigma$ 的系数为 $p_i p_j J^\Lambda_{ij}$。定义
$$
 \begin{aligned}
   \ell_-(\sigma)
      &=X_r^{-1}\sum_{z\in A} p_z\,
             \mu^{\Lambda^\sigma}_{z a}\{\gamma\subset A\},\\
   \ell_+(\sigma)
      &=X_r^{-1}\sum_{z\in B} p_z\,
             \mu^{\Lambda^\sigma}_{b z}\{\gamma\subset B\}.
 \end{aligned}
$$
$a,b$ 在柱外，故端点半径都是一。$p_z$ 只记每一根测试外腿的额外因子。结论是
$$
     \boxed{\qquad \int \ell_-\ell_+\,d\Sigma \le C/g_r .\qquad}    \tag{1}
$$
这里假设 $X_r\asymp r^3g_r$，只为写法方便。无此比较时右端可写成 $C r^6 g_r/X_r^2$。这已经是[受限柱标量下界](slab.md#同一标量的下界)所要求的上界量级，代价在两端的 $\ell_-,\ell_+$。对每一条允许的 $\sigma$，两个因子都严格正且至多一。

## 两条短端路

给定 $\sigma$，在 $\Lambda^\sigma$ 上另取两条普通开迹，第一条从 $z\in A$ 至 $a$，全在 $A$ 内；第二条从 $b$ 至 $z'\in B$，全在 $B$ 内。两条的步列不可能共点。将其作为同一份剩余真空上的两条路时，联合权至少为分别求和的权之积。事实上若 $q,q'$ 为这两次相对削弱，所需比较是
$$
          Z(q q') Z(1)\ \ge\ Z(q) Z(q'),
$$
这里 $Z$ 用 $\Lambda^\sigma$，自旋与边通过相对半径同时缩放。将 $q$ 从一降到终值，在有无 $q'$ 两种图上比较对数配分的变化，已作 $q'$ 的图各边当前点积更小且边强变化量更小。由 Ginibre 即得。由于没有公共点，还不用付重访的阶乘，见[普通链合并权](../passage/peak.md#同侧与异侧)。

接上两条权重为 $\beta_\chi/2$ 的切边 $a\to u,\ v\to b$，得到一条 $z\to z'$ 普通桥。按[先抽中段](slab.md#保留柱外的真空)的时间单纯形分解，$p_z p_{z'}$ 立即恢复，左右两路若与中段有共同点，其可用时间已按 $\Lambda^\sigma$ 换过单位。不论两条短路在各自块中怎样重访，拼接后都可从完整步列恢复两条切边。第一条短路不会到第 $2r+1$ 层，故首次到该层的入步是 $v\to b$。此前最后一次从 $-1$ 到 $0$ 的入步即为 $a\to u$。保持步列和时间时，拆分无重数。于是在 $\Lambda$ 上
$$
  (\beta_\chi/2)^2 X_r^2\int\ell_-\ell_+\,d\Sigma
           \le \sum_{z,z'} G^\Lambda_{zz'}\le C r^6 g_r ,
$$
右侧两端分别限于所有允许的 $A$ 和 $B$ 的并，端距至少 $r$。于是 (1) 成立。在全格上可先对有限步列积分再用 Fatou。

## 用于弱外腿的比较

把柱按[小盒截断](slab.md#对盒心求和)置于图中，此处 $\Lambda$ 可以直接取原图 $J$，只要求上述局部边全在。于是 (4) 的两个外端因子改写为
$$
 \int G^{J^\sigma}_{w a}G^{J^\sigma}_{bt}\,d\Sigma
  = \int
       \frac{G^{J^\sigma}_{w a}}{\ell_-(\sigma)}
       \frac{G^{J^\sigma}_{b t}}{\ell_+(\sigma)}
                \,d\Pi(\sigma),\qquad d\Pi=\ell_-\ell_+\,d\Sigma.     \tag{2}
$$
这里柱内外图都与所求几何同步平移，$\Pi(1)\le C/g_r$。所余问题是两个长腿相对于**同一受限中段后局部响应**的放大，允许保持 (2) 的共同测度平均。若将两端的 $\ell$ 都换成一，则回到[未加权的柱条件](slab.md#保留柱外的真空)。目前未证明这两个比能同时控制到所需水平。该权的用处是让受限穿越发生的端点削弱明确进入参照测度。
