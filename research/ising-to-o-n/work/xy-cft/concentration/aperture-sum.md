# 共同祖先的抵消与窄缝判据

**条件定理，研究推导待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的标度协变磁场极限，二点无接触且为 $\delta_{ab}|x-y|^{-q}$，$1<q=2\Delta<2$。假设[真实 $L^p$ 的镜奇和普通偶混合](../separated/spectrum.md#直接插值行列式)，这可由标准柱曲率一致有界得到。令
$$
      0<\beta<\min\left\{\frac{q-1}{3-q},\frac13\right\}.
$$
若[留缝参数的单个预测风险 (2)](aperture.md#风险和局部差)为 $O(K^{-\kappa})$，其中 $\kappa>2-2\beta$，则所有磁矩和场律共形协变。可取 $\kappa<2$。这里两项输入尚未从 XY 得到。位移的有限相位公开，预测风险条件取每个给定相位的一致上界。

## 只看参数造成的相关

沿用[探针](aperture-probe.md)和[局部差](aperture.md#风险和局部差)的记号，$u=K/N$。令
$$
     A_J(\Gamma)=E_{\Phi,\xi}R_J,\qquad B(\Gamma)=E_\Phi F^\Gamma .
$$
有 $E[A_J\mid S]=0$，故只须估计给定 $S$ 的两个参数均值的协方差，最后对 $S$ 平均。给定相位后从大到小逐层揭露独立的参数，在一层中也逐枚揭露。按[鞅差配对](chart-sum.md#先处理给定平移的独立参数)，每步只付 $A_J$ 的条件均值鞅差的一阶范数乘 $B$ 的最大振荡。对边长 $L$ 的一枚参数，后者至多
$$
                         C L^{-1+\beta}(L/N)^3.                      \tag{1}
$$
确实仍是[互离探针的坐标变化](chart-sum.md#给定随机参数后的两个均值)，位移项至多 $C L^\beta/N$，长度因子变化至多 $C L^{-1+\beta}$。被删点的指示只依赖 $S$。

当 $L\le K$ 时，相关参数至多 $C(K/L)^3$ 枚。故用 $B_K=C rK^{1-\eta}$ 的局部差界后，合计至多 $C B_K u^3$。乘总表的第 $K$ 层绝对系数和 $C u^{-3}$ 后，二幂求和趋零。

当 $L>K$ 且 $J$ 内所有保留格心同在一个 $L$ 块中时，用[未揭露细层的祖先变化 (4)](aperture.md#未揭露细层时的小端变化)。计入外层系数和之后，这些项至多
$$
        C u^{-3} B_K\sum_{L>K}
                   L^{-1+\beta}(L/N)^3 (K/L)^{2-\beta}
             \le C N^{-1+2\beta}K^{-\beta-\eta}.
$$
这里二幂求和没有按整数计数。再对 $K$ 求和趋零，因为 $\beta<1/2$。

当 $L>K$ 且有两个 $L$ 块含 $J$ 内的保留点时，此事只依赖 $S$，概率至多 $C K/L$，且必有 $L^\beta\le C K$。相关的块只有固定多个，给定 $S$ 后鞅差一阶范数至多 $C B_K$。于是该部分至多
$$
 \begin{aligned}
   C u^{-3} B_K \sum_{\substack{K<L\le2N\\L^\beta\le C K}}
                     L^{-1+\beta}(L/N)^3 K/L
       &\le C N^{-1}K^{-1-\eta}
                      \min(N,C' K^{1/\beta})^{1+\beta}\\
       &\le C K^{-\eta}\min(1,C' K^{1/\beta}/N).
 \end{aligned}
$$
按 $K$ 用支配收敛即趋零。这里同时用到了相位概率和保留点的间距，单有前者不足。

## 局部磁支持的移心

对 $J$ 中的保留格心取 $g_i(i)-i$ 的算术平均 $\theta_J$，没有保留点时取零。$|\theta_J|\le C N^\beta$，并且在格表反射下是普通向量。由保留格心的双 Lipschitz 性，给定 $\Gamma$ 后，局部读数 $U_J^\Gamma=E_\xi[R_J\mid\Phi,\Gamma]$ 的磁支持在移心 $r\theta_J$ 后的 $C u$ 邻域内。把它按给定平移移回 $J$ 的物理中心，记为 $\widetilde U_J^\Gamma$。它的 $L^p$ 范数不变。

对固定光滑探针 $F$，平移不变性允许把相反方向的改动放在探针上。探针平移差各项含一枚大小 $O(N^{-1+\beta})$ 的有界窗，均值差为零。由[普通混合的逐层删窗](chart-probe.md#只用普通混合处理随机误差)，
$$
        |E[U_J^\Gamma F]-E[\widetilde U_J^\Gamma F]|
                       \le C B_K u^q N^{-1+\beta}.                  \tag{2}
$$
在此处和下文 $E$ 也包括 $\Gamma$。移心后，$E_\Gamma\widetilde U_J^\Gamma$ 只用确定的 $C u$ 邻域，关于 $J$ 自身的镜面反射为奇，且内部正交不变。确实相位的均匀分布保持反射，删点、位置修正与得分都按相同规则反射。对该读数用[真场镜奇混合](../separated/spectrum.md#直接插值行列式)及固定探针增量，得
$$
             |E[\widetilde U_J^\Gamma F]|\le C B_K u^\rho,
                      \qquad 2<\rho<\min(q+1,3-\Delta).
$$

## 合计

先把真实探针在 $J$ 上共用的噪声独立化，每个矩形误差至多 $C B_K u^{3-\Delta}$。对剩下的 $E[U_J^\Gamma F^\Gamma]$，用参数均值配对、[磁协方差误差 (4)](aperture-probe.md#分离探针与移心)及本页移心估计。除已处理的参数项外，乘第 $K$ 层绝对系数和之后至多付
$$
          C K^{-\eta}(K/N)^{\rho-2}
                  + C N^{2-q-\sigma} K^{q-2-\eta}.
$$
这里 $2-q<\sigma<(1-\beta)\min(\gamma,3-\Delta-q)$，$\gamma=(3-q)/2$，故也覆盖 (2)。按二幂求和趋零。固定首层的估计相同。由[逐级消去](rotation.md#区间求和的乘法)和[宏观响应 (3)](aperture-probe.md#分离探针与移心)，得全部互离磁窗的响应 $W=0$。最后以分离域上的特殊共形流、无对角质量与指数矩得共形协变。
