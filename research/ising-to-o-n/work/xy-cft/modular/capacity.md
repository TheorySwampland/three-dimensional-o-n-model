# 删角处的有限维代数

**研究推导，待复核。** 三维最近邻自由 XY，取 $\beta_\chi$。在[真空生成的空间](reset.md#真空生成的部分) $\mathcal K_{\rm loc}$ 上采用[单次压缩和对易代数](../equality/physical.md#物理空间) $b,\mathcal N(G)$。这一节不假设带权压强有界。取[删角熵差](../action/capacity.md#近区与远区)的记号
$$
  W=AFL,\quad W^c=BE,\quad Q=AFB,\quad D=ALE,\qquad
  M=\mathcal N(Q^c)\cap\mathcal N(W).
$$
设 $Q,W$ 物理有界，$g$ 为沿定义该空间的超滤所取的极限
$$
       g=\lim_{\mathscr U}
           [S_\Omega(AF)-S_\Omega(F)+S_\Omega(AL)-S_\Omega(L)].
$$
例如[九格的单调阶梯](../entropy/turn.md#一类不需要任意背景的条件)中可以用该文的柱曲率上界。

## 结论

记 $\alpha_t$ 为物理时间平移。任给 $\delta>0$，令
$$
       M_\delta=\bigcap_{|t|<\delta}\alpha_t(M),\qquad
       C_\delta=M_\delta\cap\mathcal N(D^c).
$$
则
$$
       \boxed{\quad \log\dim_{\mathbb C} C_\delta\le g .\quad}         \tag{1}
$$

若 $g<\infty$，一个算子沿任意一根非零时空方向的短段平移都在 $C_\delta$ 中，则它为标量。特别地，若 $T$ 的一小段时间平移均在
$M\cap\mathcal N(D^c)$ 中，也只有标量。这里要求两处都能实现且还能由 $D$ 本身读出。并未得到 $M_\delta\subset\mathcal N(D)$，后者须处理只能读出部分信息的测试。

## 中心支撑

任一非零投影 $p\in M_\delta$ 在 $M$ 中的中心支撑为一。真空 $\Omega$ 在 $M$ 上分离，因为 $Q$ 有界，[远处制备](reset.md#真空生成的部分)已给出循环性。设 $Z\in M$ 为中心投影且 $p Z=0$。对 $|t|<\delta$ 有 $[\alpha_t(p),Z]=0$。用 [Borchers 引理的多重零点法](https://arxiv.org/pdf/hep-th/9901015#page=7)说明
$$
                      \omega(\alpha_t(p)Z)=0\qquad(t\in\mathbb R).
$$
固定 $n$，取互异 $s_1,\ldots,s_n$ 同趋零，$|s_j|<\delta/4$。以 $Y=\prod_j\alpha_{s_j}(Z)$ 代替 $Z$。函数 $\omega(\alpha_t(p)Y)$ 因正能量在下半平面有模至多一的全纯延拓；$|t|<\delta/2$ 时可交换次序，故又接上同样有界的上半平面延拓。它在 $t=s_j$ 全为零。
在半径 $\delta/2$ 的圆盘内除去 $\prod_j(t-s_j)$ 后模至多 $(4/\delta)^n$。因 $Y\to Z$ 强收敛，取极限得任意阶零点，延拓即证。对实 $t$ 取 Cesàro 平均，用[零能唯一性](reset.md#真空生成的部分)得 $\omega(p)\omega(Z)=0$，故 $Z=0$。

从而有 $w_j\in M$ 满足
$$
   p w_j=w_j,\qquad \sum_jw_j^*w_j=1 .
$$
事实上取部分等距的极大族，要求末投影在 $p$ 内、初投影两两正交。若余下 $q\ne0$，由中心支撑 $p M q\ne0$，取极分解可再添一项。由 $\Omega$ 分离，该族至多可数。

## 矩阵块的相干读出

设 $C_\delta$ 中一份保单位有限维子代数有矩阵单位 $e_{ik}^\lambda$，各块大小为 $d_\lambda$。对 $p=e_{11}^\lambda$ 分别取上述 $w_j^\lambda$。引入无能量辅助 $G$，列入 $B$，取
$$
     \xi_i^\lambda=\sum_j e_{i1}^\lambda w_j^\lambda\Omega
                                         \otimes|\lambda,j\rangle_G .
$$
任意 $X\in M'$ 都满足
$$
  \langle \xi_i^\lambda,(X\otimes1)\xi_k^\mu\rangle
      =\delta_{\lambda\mu}\delta_{ik}\omega(X).
$$
特别允许 $W$ 或 $Q^c$ 的任意序列的单次压缩。

取概率 $q_\lambda$，将以下态用单位向量列表示
$$
      \Psi=\sum_{\lambda,i}\sqrt{q_\lambda/d_\lambda}\,
             |\lambda,i\rangle_J\otimes\xi_i^\lambda .
$$
可数辅助先按固定有限项截尾再取极限，即由代数张量到带辅助超积的等距嵌入读取。故 $JW$ 与 $JLE$ 边缘分别在迹范数趋于参考边缘与对应真空边缘的乘积。由[恢复近端边缘及熵恒等式](../action/capacity.md#恢复近端的真空边缘)可直接用
$$
                 \lim_{\mathscr U} I_\Psi(J:D)\le g,                 \tag{2}
$$
该推导只用所述两份边缘和全态纯性。

另一方面在 $D$ 添入初态为 $|0\rangle$ 的有限维寄存器 $K$。取
$V\in C_\delta\otimes\mathcal B(K)$ 为上述矩阵块内的酉，使
$$
    V(e_{i1}^\lambda\otimes |0\rangle)
                    =e_{11}^\lambda\otimes|\lambda,i\rangle_K.
$$
在每块只须把一组标准正交向量送到另一组。因 $V$ 与 $D^c$ 的全部单次压缩对易，[同时纯化](../equality/physical.md#物理空间)能在真实的 $DK$ 实现这份酉在任意给定有限组向量上的作用。
只取辅助 $G$ 的有限项，尾误差可任意小。因此 $J K$ 的输出可逼近
$$
 \sum_\lambda q_\lambda|\Phi_\lambda\rangle\langle\Phi_\lambda|,
 \qquad
 \Phi_\lambda=d_\lambda^{-1/2}\sum_i|\lambda,i\rangle_J
                                          |\lambda,i\rangle_K .
$$
由数据处理及固定维数的连续性，(2) 给
$$
          H(q)+2\sum_\lambda q_\lambda\log d_\lambda\le g .
$$
取 $q_\lambda\propto d_\lambda^2$ 即得有限维子代数的 (1)。若 $g<\infty$，先对阿贝尔子代数用此式，任意一族非零正交投影个数有界。取最大族即以极小投影分解单位，每对极小投影之间的角至多一维，故 $C_\delta$ 已有限维。

## 小段平移

任意非零时空向量 $a$，$s\mapsto U(sa)$ 的本征向量都在 $\mathbb C\Omega$。事实上由[两轴推进](axisboost.md#楔代数)，在正 Lorentz 群单位附近有一族强连续酉 $V_\Lambda$，$V_1=1$，将平移按 $\Lambda$ 变换。可取两根轴的推进和其中一根经另一根固定非零快度共轭的推进，用逆函数定理取局部参数。

若有本征频率 $\tau$ 的非零向量 $\eta\perp\Omega$，则 $V_\Lambda\eta$ 支在联合谱的超平面 $k\cdot \Lambda a=\tau$ 上。对每个非零 $k$，左端关于 $\Lambda$ 是非常值实解析函数，因 $a$ 的轨道仿射张成整个时空。后一点亦可由轨道差的张成为非零 Lorentz 不变子空间直接看出。故此等式只在零测集成立。由零能唯一性，$\eta$ 的联合谱在零点无原子，Fubini 遂给几乎处处 $\langle\eta,V_\Lambda\eta\rangle=0$，与连续性矛盾。

设 $\alpha_{sa}(T)\in C_\delta$ 对 $s$ 属于零附近的开区间成立。向量 $U(sa)T\Omega$ 在此区间的张成有限维，取有限个内点给出一组基，小平移保持这份空间，遂全部平移 $U(sa)$ 保持它。因此 $T\Omega$ 在真空线上，由分离性证毕。
