# 普通桥几何像的维数

**原格推论，待复核。** 取[普通桥的占据测度](../pressure/dimension.md)中的三维最近邻自由 XY、全空间零场普通桥及趋于两个不同位置的定标端点。用实际二点将每条桥的律归一。记 $K_R$ 为访问集除以 $R$，$\nu_R=\sum_i T_i\delta_{i/R}/\Gamma_R$。先不假设全格距极限。沿任一子列再抽取，使对每个 $j\ge1$ 有
$$
            u_j=\lim_R\Gamma_{\lfloor 2^{-j}R\rfloor}/\Gamma_R .
$$
这些数为正且相邻可比，由[时间单位 (3)](collar.md#一座小盒上的时间代价)。$K_R,\nu_R$ 的联合律在紧集的 Hausdorff 拓扑及测度的局部弱拓扑下紧。任一联合极限 $(K,\nu)$ 几乎必然满足
$$
 \boxed{\begin{aligned}
       K&=\operatorname{supp}\nu ,\\
       \dim_{\rm H}K=\underline{\dim}_{\rm B}K
          &=\liminf_j j^{-1}\log_2(1/u_j),\\
       \overline{\dim}_{\rm B}K
          &=\limsup_j j^{-1}\log_2(1/u_j).
 \end{aligned}}
$$
因此各维数都在一个固定的 $(3/2,2)$ 紧子区间内。在[格距极限非零且全列存在](../normalization.md)时均等于 $3-D_2$，由[二荷正规变化](../endpoint/coincidence.md)。这里不判断与一张给定平面的交集维数。

确实，$K_R$ 紧且任一极限是含两端的连通集，见[六面出盒上界](../drift/domain.md#低盒质量的尺度)。由[一远端三点 (2)](../../large-charge/onefar.md#结论)及一访，距最近端 $l$ 的点有 $E T_i\lesssim b_{1\vee l}$。在各有界定标区域分壳求和得 $\nu_R$ 的期望质量有界，从而紧。固定格距先送自由穷竭可用[有限路径的收敛](../drift/image.md#不损失的方向)，同一路的时间只在有限多点改动真空配分。

记 $e=2^{-j}$。在固定有界区域用步长 $e$ 的网格，对每个中心 $z$ 以 $D=\lfloor 2eR\rfloor$ 和同样壳宽在最近格点用[短时下尾 (2)](collar.md#两个命中事件)。$j$ 足够大时，总有一端在外。因而在联合极限中
$$
 \Pr\{K\cap(z+(-e,e)^3)\ne\varnothing,\,
             \nu(z+[-5e,5e]^3)<t u_j\}\le C e^{-c t^{-p}}
                       \quad(0<t\le1)
$$
其中右侧的指数函数用自然底。该事件为开集，故用弱收敛下极限，两个倍率余量吸收取整。取 $t=j^{-2}$，对 $O(e^{-3})$ 个中心及 $j$ 求和。几乎必然所有充分小尺度下，每个 $x\in K$ 的 $6e$ 邻域都有质量至少 $j^{-2}u_j$。反向包含由定标前的支撑关系直接传递。对极大 $13e$ 分离集求和，覆盖数至多 $j^2\nu(\mathbb R^3)/u_j$。

离开两端的任意固定紧区内，半径 $e$ 盒的质量有任意固定阶矩至多 $C_m u_j^m$。确实用[两弱端时间矩](../../non-gaussianity/fourarm/pair.md#结论)及[合格半径的交换](../column/pair.md#消去已释放的辅助偶极)，合并后用二阶矩和 Cauchy 将一阶矩除以桥总质量上盖为常数。也可在[稀疏集 (2)](../aperture/thin.md#单个近纪录的稀疏集)取整盒和充分大的奇数阶。用略大开盒传到极限。对任意 $\epsilon>0$ 取 $m\epsilon>3$，按网格求和得几乎必然所有充分小盒的质量至多 $C 2^{\epsilon j}u_j$。由连通性和已证的支撑等式，在离开两端的某座紧区内有正质量，可取可数族。所以上界给该区内的覆盖数下界 $c2^{-\epsilon j}/u_j$，也给任意小于所述下极限减 $\epsilon$ 的 Hausdorff 维数下界。取 $\epsilon\downarrow0$ 即得结论。
