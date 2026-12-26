# 改变真空参数时的小场比较

**研究推导，待复核。** 本页为[固定物理质量差](range.md)准备实参数估计。取同一细环面、同一核与锐窗、同一
$$
 L=5^N,\quad L_j=5^j,\quad \epsilon=d/L,\quad
          g=e\sqrt\epsilon,\quad E=g\sqrt L=e^{-\ell}.
$$
由细到粗编号 $0\le j\le N$。源代码高度是 $N-j$。两组参数的 $x_0$ 分别取 $\lambda\epsilon$ 与 $\epsilon$，$\lambda>0$。下标 $\lambda,1$ 表示这两组。$d,\lambda d$ 都充分小。记
$$
       \delta_j=|\lambda^2-1|\,\epsilon^2 L_j^2,\qquad
       m_j=n^3/L_j^3
$$
为这一级的无量纲改变量和站点数。本页所有小量条件都可在选 $d,\lambda d$ 前确定。使用[已有小场解、位移](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L59-L76)、[数据全纯性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L20-L28)及[无移除递推所用的局部类](stability.md#变量和局部界)。标量核要求的整除倍数已在[小场解的选取](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMinProof.lean#L2958-L2991)和[共同倍数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L39-L54)中保留。

## 同一数据的两个解

对 $j$ 级细场构形 $F=(\psi,\psi',A)$ 记
$$
    |F|_j=L_j\|F\|_\infty+L_j^2\|\nabla F\|_\infty,
         \qquad |u|_j^{\rm dat}=L_j\|u\|_\infty ,
$$
取各分量的最大范数，$\nabla$ 用普通正向差分。小球内这与[点系统的场界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L150-L166)只差绝对常数，因为换协变差分时多出 $O(\|A\|_\infty\|\psi\|_\infty)$。令 $u=(\zeta,\zeta',a)$ 为第 $j$ 级数据，$F_j^\lambda(u)$ 为相应小球解，$u_j^\lambda(F)$ 表示[从临界构形读出的数据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L31-L48)。

存在与格数无关的充分小半径，半径内允许复数据及复构形。对相应解有
$$
 \begin{aligned}
   |F_j^\lambda(u)-F_j^1(v)|_j
       &\le C(|u-v|_j^{\rm dat}+\delta_j |u|_j^{\rm dat}),          \tag{1}\\
   |u_j^\lambda(F)|_j^{\rm dat}&\le C |F|_j .
 \end{aligned}
$$
若 $F,F'$ 分别是两套第 $j$ 级临界构形，$l\le j$，还满足
$$
    |u_l^\lambda(F)-u_l^1(F')|_l^{\rm dat}
         \le C (L_l/L_j)\big(|F-F'|_j+\delta_j |F|_j\big).
                                                                      \tag{2}
$$
同一组参数比较时相应 $\delta$ 项可删。只有数据需作复延拓，质量参数始终实。

**证明。** 写 $R=L_j$。为说明常数一致性，直接用[临界方程](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L123-L150)相减。$j=0$ 是恒等映射，下设 $j\ge1$。

* 线性标量部取 $-\Delta_f+\mathrm{pin}(j)R^{-2}P$，$P$ 为细站上按 $R^3$ 盒平均的正交投影。逆把上确界范数 $B$ 的源送到 $|\cdot|_j$ 范数至多 $CR^3 B$ 的场。由[标量核估计](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L87-L92)取距离零，先加任意正的缩放质量再送零即可，有限环面无零模。实虚部分开使用。
* 键场线性项 $\mathrm{HH}$ 满足 $|\mathrm{HH}\,a|_j\le C R\|a\|_\infty$。$\mathrm{DD}$ 将上确界范数 $B$ 的源送至 $|\cdot|_j$ 范数至多 $C R^3 B$。事实上[核界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L97-L118)使每个细化比为 $r$ 的 $H$ 行绝对和至多 $C$，差分行至多 $C/r$，列至多 $C r^3$，$C$ 核行和也有界。乘 $\mathrm{DD}$ 中的 $1/r$ 后，该步的场值和一阶差至多 $C r^2 B, C r B$，对 $r=1,5,\ldots,R/5$ 求和得出。
* [树相位 $\mathrm{th}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L50-L71)的行和与列和都至多 $C R$。在比为 $r$ 的项中，键均值的行绝对和为一，列和为 $r^{-3}$。后者可把每次均值按五进偏移展开成全部站点发出的 $r$ 格长线段均值，每个键恰被 $r$ 条线段经过。$\mathrm{tw}$ 的行、列绝对和有常数界，复合向细站的复制乘列和 $r^3$，该层另乘 $r$，求和即可。
* 将前述线性部移到左边。若所用数据及解的相应范数都至多小数 $c$，两标量非线性源和键流之差的上确界范数至多
  $$
      C R^{-3}\big[
             (c+\epsilon^2R^2)\,|F-F'|_j
             + |u-v|_j^{\rm dat}+\delta_j |F|_j\big].
  $$
  具体地，在 $(-\Delta_A)-(-\Delta_f)$ 中，一次角项可写成角乘标量差分及角差分乘标量，余项为二次角乘标量。三者均有 $R^{-3}$。标量软钉中，去掉不带相位的 $P\psi$，剩下的相位扰动有 $C|A|_j$，数据源带 $R^{-2}$。势的标量源中先用旧质量乘两解差，再以质量差乘新解。键流的动能部分将邻站场写成本点加差分，无差分且无角的两项相消。其软钉部分带 $R^{-2}$，两场因子各为 $O(c/R)$，相位导数的列和至多 $C R$。以上估计对复变量逐个用有界盘内的指数函数差界。

结合三项线性估计，小量可吸收。新解的大小由原小场结论控制，得到 (1) 第一行。对第二行，标量方程给
$\mathrm{pin}(j) R^{-2} e^{-i\mathrm{th}}(\zeta-\mathrm{mea}\,\psi)$
等于协变拉普拉斯和势导数之和。固定一个 $R^3$ 块，在块上乘 $e^{i\mathrm{th}}$ 以前，左端的剩余数据为常量乘一个离一很近的数。直接取块平均，指数平均的模有正下界。普通拉普拉斯的平均由边界通量至多 $C |F|_j R^{-3}$，其余由上面的局部估计有同一界，得所需数据界。对两份方程相减，平均指数的差至多 $C|F-F'|_j$，由刚证的数据界同样得到
$$
        |u_j^\lambda(F)-u_j^1(F')|_j^{\rm dat}
                        \le C(|F-F'|_j+\delta_j |F|_j).
$$
键数据由平均直接控制。[临界构形的逐层相容性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L53-L56)允许在 $l$ 重复此式，且 $|\cdot|_l\le(L_l/L_j)|\cdot|_j$，给 (2)。

## 一步经典能量与实积分

从第 $j-1$ 级到第 $j$ 级，取第 $j$ 级同一小数据 $u$，解为 $F,F'$。置
$$
        r_j=g\sqrt{L_{j-1}},\qquad
        P_j=K^2(-\log r_j)^8 .
$$
取[步标签及位移](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L102-L134) $y$，细一级的位移数据为 $r_j/L_{j-1}$ 乘固定的有界线性表。记两个位移解为 $Y_\lambda(y),Y_1(y)$，零位移分别为 $F,F'$。所有 $r_j y$ 在固定小复上确界球内时，由 (1)–(2) 有
$$
              |Y_\lambda(y)-Y_1(y)|_{j-1}\le C\delta_j .
$$
取不含 $W$ 的步作用 $\mathcal E_\lambda(y),\mathcal E_1(y)$，包括一步核及 $g^{-2}$。任取固定 $0<\alpha<1$，在真实窗口有
$$
 \boxed{\quad
    \left\|\nabla_y^2(\mathcal E_\lambda-\mathcal E_1)(y)\right\|
                   \le C_\alpha\delta_j^\alpha .
       \quad}                                                       \tag{3}
$$
这里是欧氏算子范数。说明逐站和全矩阵的过渡。

把步作用按步前站点分配，一步核可在各自的 $125$ 个子站平均分摊。每个站项乘 $r_j^2$ 后两套之差至多 $C\delta_j$，在上面的复球内成立。对[局部经典能量的合并形式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVaci.lean#L21-L33)，记 $R=L_{j-1}$。每细站势、动能和曲率能之差为 $O(\delta_j R^{-4})$，合并钉项为 $O(\delta_j/R)$，因残差本身是 $O(1/R)$，两套残差相差 $O(\delta_j/R)$。再乘 $R=r_j^2/g^2$ 并对 $R^3$ 个细站求和。一步核的两个残差也各是 $O(1/R)$，差为 $O(\delta_j/R)$，相位差由树和控制。这给所述界。

在 $r_jy$ 变量的小盘内 Cauchy 估计，每个站项的二阶 $y$ 导数差至多 $C\delta_j$。另一方面单独每套在所用小场上对位移标签有[指数局部性](pressure.md#带窗实积分的统一二次界)。具体取 [EngLoc](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L44-L46) 的能量类及[位移的系统界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L67-L73)，在各步前标签的固定小复邻域内将离该站最远的一枚标签开关。其对数据的扰动仅支撑于固定邻域，故用单开关权和 Cauchy 可得二阶 $y$ 导数至多 $C e^{-cD}$，$D$ 为站点到两个标签的最大距离。一步核本身只读本块数据。两界取几何插值，得 $C_\alpha\delta_j^\alpha e^{-c(1-\alpha)D}$。对站点和任一行内另一标签求和，得 (3)。

对实数据及实标签，取两套步前的 $W$ 都在同一固定局部上界内。完整的实步指数减去各自零标签值为 $V_\lambda,V_1$。在整个步窗，任一线性插值 $V$ 均满足
$$
        c I\le V''\le C I,\qquad
           \|\nabla V(0)\|_2\le C r_j\sqrt{m_{j-1}},
     \qquad \mathbb E_V\|y\|_2^2\le C m_{j-1}.                       \tag{4}
$$
第一式先取零场由[零背景谱界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVaci.lean#L38-L52)。将小数据沿复线从零放大到固定小半径。上述单套二阶导数仍有一致指数下降，故在原点附近对数据按缩小比例连续，$r_j y$ 的变化同理，选小半径及小 $r_j P_j$ 后保留下界。相互作用项的 Hessian 为 $O(r_j^2)$，一阶每坐标为 $O(r_j)$，理由同单开关界。经典一阶总和在零标签消失，由[驻定性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVaci.lean#L38-L42)。最后式在窗口按 $y e^{-V}$ 取散度，边界项符号控制与[实积分 (5)](pressure.md#带窗实积分的统一二次界)相同。于是对两步积分的对数作线性插值时，来自经典部分之差减其零标签值的代价至多
$$
                         C_\alpha m_{j-1}\delta_j^\alpha .           \tag{5}
$$
这里是积分均值估计。若仅在窗上取最大值，会多出依赖 $\ell$ 的 $P_j^2$，不能直接用于固定的物理质量差。
