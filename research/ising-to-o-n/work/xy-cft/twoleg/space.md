# 用一只远盒或六条远缝检验磁空间是否完备

**条件定理，研究推导待复核。** 三维零场最近邻自由 XY，临界点 $\beta_\chi$。取[任一方差单位磁聚点](../armmotion/subsequence.md)及给定的整面 Hilbert 超积，物理真空生成空间记作 $\mathcal K$，磁子空间记作 $\mathcal H$。下面的三个条件各自足以推出 $\mathcal H=\mathcal K$。不需 W、伸缩不动性或共形性。

## 只在一张壁上检验

以 $N$ 表格距的倒数，$h/N$ 趋于固定正数，取
$$
      n=64h,\qquad l=n/2,\qquad
      I=Q_{n/8},\qquad S=\partial Q_l ,
      \qquad Q_r=[-r,r]^3\cap\mathbb Z^3 .
$$
$P$ 是全格律，$q$ 是切断所有出 $I$ 的键得到的律，保留 $I$ 内的独立自由盒。记 $b_I=dq/dP$，以 $q^{-D}$ 表在 $q$ 中再删一批键 $D$，若 $D$ 用盒名表示就删去出盒键。取 $\Pi$ 为时间零面，$\theta_d$ 为关于时间 $d=8n$ 的反射，$e$ 是任一固定空间格轴。

对只读真角壁 $S$、关于整体内部旋转不变的事件 $E=E_N$，考虑
$$
               q(E)\to0\quad\Longrightarrow\quad
                           q^{-D}(E)\to0.                            \tag{1}
$$
取以下三种检验中的任一种。

* 只用 $D=\theta_d I$。
* 只用 $D=\theta_d I+\lfloor un\rfloor e$，对某一非空实开区间中的每个固定 $u$ 各自成立。可将整个区间置于 $(2,3)$。
* 只用[偏心六臂 (2)](../mask/twin.md#单份图上的结论)的 $\mathcal D_n$。对每个充分小的固定 $\delta>0$，允许逐格任选一组 $D\in\mathcal D_n$。

沿实现磁聚点的序列并允许任取子列检验即可。若沿给定超滤使用，也可将 (1) 中两处极限都理解为超滤极限。第三项中若有正的异常质量，先限制到该质量有固定下界的指标集，在此集用六臂结论，再逐格取近最优的 $D$。这里 $I$ 为整个内盒，$S$ 只有一格厚。反过来，若存在额外物理向量，三种检验都必失败。

## 有界的壁读数

取 $Q_h\cap\Pi$ 上任意一枚连续有限秩核的量子收缩 $A_N$，以 $Z(A_N)$ 表[整数切口](slit.md#结论)，记
$$
     \ell_r=E_P[Z(A_N)\mid\partial Q_r],\qquad
     \alpha=\frac{dP_S}{dq_S},\qquad f=\alpha|\ell_l| .
$$
所有壁预测在包含该壁的较大自由盒内仍是同一函数。由[切口估计 (2)](slit.md#结论)，
$$
        E^{\rm free}_{I}|\ell_{2h}|\le C .
$$
对任意非负 $W(S)$，用内壁分隔及[真角联合删边上盖 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)，
$$
    E_q[Wf]\le E_P[W|\ell_{2h}|]
             \le C E_qW\,E^{\rm free}_{I}|\ell_{2h}| .
$$
内外所读两壁离此次删键都有固定正比例的余量，费用由[全尺度柱曲率](../cofinal/bound.md)及固定次分片控制。因此
$$
                      0\le f\le C,\qquad E_q f=E_P|\ell_l| .         \tag{2}
$$
若 $E_P|\ell_l|\to0$，(1) 给 $E_{q^{-D}}f\to0$。确实，令 $\bar f$ 为将 $S$ 上全部自旋同时转动并对转角作 Haar 平均的函数。它在各零场律下与 $f$ 同均值。对 $\{\bar f>\epsilon\}$ 应用 (1)，由 (2) 再令 $\epsilon\downarrow0$ 即可。

## 直接用一只远盒

令 $a=b_I f$。给定 $S$，有 $E_P[b_I\mid S]=1/\alpha$。由于 $S$ 分隔内洞与远处时间面 $\Pi_d$，
$$
            E_P[a\mid\Pi_d]=E_P[|\ell_l|\mid\Pi_d].
$$
由[切口与单边热步 (2)](../copy/slit.md#用单边正热隙)，右侧逐点上盖 $T^d A_N\Omega$ 的绝对值。这里 $T$ 是全格真实热转移，$\Omega$ 是真空，切口方向取为向 $\Pi_d$ 传播。
由[整面分隔](../../ising-ii/plane.md#整层-markov-性)及 (2)，
$$
 \begin{aligned}
      \|T^d A_N\Omega\|^2
      &\le \|E_P[a\mid\Pi_d]\|_2^2
       =E_P[a\,\theta_d a]\\
      &\le C E_P[a\, b_{\theta_d I}]
       = C E_P[b_I b_{\theta_d I}]\, E_{q^{-\theta_d I}}f .
 \end{aligned}                                                       \tag{3}
$$
[两处删键的配分交比 (2)](outside.md#中面以外和中面外部)给 $E_P[b_I b_{\theta_d I}]\le C'$。所以第一种检验给出
$$
                   E_P|\ell_l|\to0\quad\Longrightarrow\quad
                         \|T^d A_N\Omega\|\to0 .                     \tag{4}
$$

第二种检验中，把 $a$ 及 $b_{\theta_d I}$ 分别投到 $\Pi_{d-n}$、$\Pi_{d+n}$，将所得向量平移回同一面，记作 $\xi_N,\eta_N$。仍由 (2) 和两处删键比较，它们二阶一致有界。令 $U$ 为沿 $e$ 的一步平移，定向使
$$
     E_P[a b_{\theta_d I+je}]
                       =\langle\xi_N,T^{2n}U^j\eta_N\rangle .
$$
对 $j=\lfloor un\rfloor$，左侧在给定开区间内逐个 $u$ 趋零，因平移后的交比亦有界。
写 $U=e^{ip}$，$p$ 取主支。由[联合谱的下界](../../ward/flux/cone.md#联合谱的下界)，有 $c|p|\le-\log T$。故
$$
            z\longmapsto
               \langle\xi_N,T^{2n} e^{iznp}\eta_N\rangle
$$
在 $|\Im z|<c$ 一致有界。实轴取整的误差为 $O(1/n)$，由同一谱界即可。任一局部一致极限都在上述实开段上为零，由恒等定理在零点也为零。于是 (3) 中 $E_P[a\, b_{\theta_d I}]$ 趋零，仍得 (4)。这里不需把 (1) 的事件或分母随 $u$ 作解析延拓。

## 经由有限环

第三种检验不需要移动盒。记 $O$ 为出 $Q_{4n}$ 的键，$b_O$ 是该次删键的均值一密度。以 $\pi$ 表 $Q_{4n}$ 自由律，$Q$ 表再删内洞的有限环律。用[六片删键 (3)](../mask/twin.md#单份图上的结论)，若 $E_P|\ell_l|\to0$，则 $Q(\bar f>\epsilon)\to0$。否则沿质量下界固定的子列取充分小的 $\delta$，同一组事件违反 (1)。故 $E_Q f\to0$。

$S$ 分隔两处删键，给定 $S$ 时两份密度乘子条件独立。按[原格的同点相乘 (4)](../smoothing/collar.md#两次拆边的同点相乘)，
$$
           d\pi_S=\chi\alpha\,dQ_S,\qquad
           \chi=E_P[b_I b_O]\le C .
$$
交比仍用两处删键的几何比较。这里只用原格的条件独立公式，不用该文的标度假设。遂有 $E_\pi|\ell_l|=\chi E_Q f\to0$。对远平面作条件期望平方，读两个镜像壁。再同时切出两座半径 $4n$ 的盒，其间距 $\ge 8n$，由同一联合删边上盖，
$$
     \|T^d A_N\Omega\|^2
        \le E_P[|\ell_l|\ \theta_d|\ell_l|]
        \le C (E_\pi|\ell_l|)^2\longrightarrow0 .
$$
这再次得到 (4)。这里所用的外盒为 $Q_{4n}=Q_{8l}$，不必再将一阶收敛换到更小的自由盒。

## 消去物理特征标

若 $\mathcal H\ne\mathcal K$，按[紧交换群的不动向量 (8)](../comparison/symmetry.md#从有限表取出酉)有一个非平凡的物理特征标。由[局部循环及特征标投影](../armmotion/boost.md#用一只重叠开盒补入各荷)，可在上述物理水平片的紧内矩形上取有该特征标的局域算子 $A$，满足
$$
                  A\Omega\ne0,\qquad P_{\mathcal H}A P_{\mathcal H}=0 .
$$
确实，先取该矩形上真空像在此特征标空间的投影非零的算子，再对紧群作相应 Fourier 平均。

把 $A$ 写成有限个局部酉的线性组合，乘一非零常数令系数的绝对值和至多一。按[紧内酉在原格上的实现](../cofinal/exact.md#所有边界位置的对偶)，可以取一列片内量子收缩 $A_N$ 在 $\mathcal H$ 上强实现 $A$。具体先在可分磁空间的一张可数稠密表的每个有限首段上实现，含真空。用递减的超滤大集作对角选择，使每个固定首段的实现误差沿超滤趋零。每格可以在片内 Haar 空间以有限 Fourier 投影从两侧截断算子，得到连续有限秩核，在当格选定的有限表上使误差再增加至多 $1/N$。

于是[磁压缩为零的壁切口 (2)](vanish.md#结论)给 $E_P|\ell_l|\to0$。用 (4) 及[正热步的实现](../cofinal/family.md#一个共同的嵌入)，
$$
                 e^{-tH_{\rm phys}}A\Omega=0,\qquad t=\lim d/N>0 .
$$
正热半群单射，矛盾。故
$$
                        \boxed{\mathcal H=\mathcal K.}              \tag{5}
$$

本页所留的条件是 (1)。在第一、二种检验中，(2)–(3) 只需要内洞及远洞两份删边，不要求改变内洞上的配分比仍有一致的二阶上界。
