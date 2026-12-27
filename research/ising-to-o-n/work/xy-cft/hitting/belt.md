# 任意正离内外球帽和挖缝后的分离

**磁空间的推导，待复核。** 取[三球面源态](hemisphere.md)的坐标，$x_0$ 是原欧氏时间方向。$a$ 为 $S^3$ 上关于 $x_0$ 反射对称的 Lipschitz 标量窗，$0<b\le a\le B$，$T\ge1$。取
$$
        \xi_{T,\epsilon}
          =\frac{[\exp T\widehat X(a\mathbf1_{x_0>\epsilon})]}
                 {\|[\exp T\widehat X(a\mathbf1_{x_0>\epsilon})]\|} ,
                           \qquad \epsilon\ge0 .
$$
两个球帽支在一张任意小圆的相对两侧，离该圆各有固定正隙。即在赤道上可取它们为两只余量互离的同心内盘、外盘或其中任意子片。在这些帽的磁双锥代数取任意有限量子输出，记互信息的上确界为 $I_{T,\epsilon}$。置 $\nu=(3-h)^{-1},\rho=3\nu$。

## 结论

有
$$
 \boxed{\begin{aligned}
        I_{T,0}&\le C e^{-c T^\nu},\\
        I_{T,\epsilon}&\le C_{k,\eta}\,T^{-k}
                \qquad\big(0<\epsilon\le T^{-\rho-\eta},
                              \ \eta>0,\ k<\infty\big).
 \end{aligned}}                                                     \tag{1}
$$
第二式对充分大 $T$ 成立。常数可依赖帽间隙、窗的上下界和 Lipschitz 常数，均与输出维数无关。后一情形还有
$$
         \|\xi_{T,\epsilon}-\xi_{T,0}\|\le C(\epsilon T^\rho)^{1/2},
               \qquad \|(1+D)^k\xi_{T,\epsilon}\|\le C_k\epsilon^{-k}.          \tag{2}
$$
这比[大圆的分离](mutual.md)放宽了几何及制备，但仍限于磁子网。下面用的量子读数不必是磁乘子。

## 区段及各自的参考

转动坐标使分隔小圆为 $x_1=\mathrm{const}$。用 $v=-\operatorname{arctanh}x_1$ 为新的球柱时间，取长度固定的区段 $[l,r]$，两帽闭包分别在 $v<l$ 和 $v>r$。原三球面源写到这里是
$$
             q(v,n)=T\operatorname{sech}^{3-h}(v)\,
                  a(-\tanh v,\operatorname{sech}(v)n),
$$
参数中把 $x_1$ 列在首位。$\epsilon>0$ 时再乘 $\mathbf1_{\{|x_0|>\epsilon\}}$ 得 $q_\epsilon$。用 $K_\epsilon$ 表该段的未扣能量传递，$\eta_{L,\epsilon},\eta_{R,\epsilon}$ 表两端由段外源分别制备的单位向量。记
$$
                      N_\epsilon=\langle\eta_{R,\epsilon},
                                         K_\epsilon\eta_{L,\epsilon}\rangle .
$$
对每份矩阵输出，仍有[传递上界 (1)](transfer.md#端部参考与结论)，即存在两份端部参考的乘积 $Q$ 使加权态按槽展开的奇异值至多为
$$
                         \sigma_j(K_\epsilon)/N_\epsilon.          \tag{3}
$$
说明不对称的修改。两边各自用本端外源在其端面 $v=l$ 或 $v=r$ 上反射，得参考制备，配分记为 $Z_L,Z_R$。以 $Z$ 表实际全源配分，则 $N_\epsilon=Z/\sqrt{Z_L Z_R}$。左、右端各用自己反射下的[内积 (3)](transfer.md#先挖开赤道)第一行构造向量，右边先在中间球面反射回左面作为坐标标记，**源也一起搬动**。两端交叉配对的第二行则变成 $\sqrt{Z_LZ_R}/Z$ 乘两向量之间的 $K_\epsilon$，因为两份外源都正是各自参考的本侧。实时间传递只需每一组配对单独用[互离两组的延拓 (1)](angle.md#延拓结论)，中间反射不须保持全源不变。故相同的向量续接及两端三线收缩给 (3)。$\epsilon=0$ 仍按[撤去空带](transfer.md#对矩阵读数取收缩并撤去空带)处理。

不给空带时，[匹配端态 (5)](match.md#与实际端态耦合的首奇异值)和[周期迹 (1)](period.md#结论)给
$$
          N_0\gtrsim\|K_0\|,\qquad
          \sum_{j\ge2}\sigma_j(K_0)^2
                                 \le C e^{-c T^\nu}\|K_0\|^2       \tag{4}
$$
对足够大的 $T$ 成立。在有限的有界 $T$ 区间用普通压强和有限时间迹范数上界即可。于是照[近似秩一和参考平滑](mutual.md#一枚近似秩一的矩阵)得到 (1) 首式。

## 源挖缝的乘性费用

取 $[l,r]$ 的任一固定正长子段，两端任意非负有界芽读数夹住该段的传递。将 $q$ 换为 $q_\epsilon$，所得配对介于原配对的 $e^{\pm C\gamma}$ 倍之间，其中
$$
                            \gamma=\epsilon T^\rho.                \tag{5}
$$
确实按[中央插入 (3)](heat.md#两端任意非负读数的中央上盖)的全齐比较，在两端给任意真角后，离两端最小时间距离为 $u>0$ 的点，其第一色均值在实际磁单位中绝对值至多
$$
                            C(T^{h\nu}+u^{-h}).
$$
取自然长度和 $u$ 的较小者之充分小倍为内壁半宽即可。此处只要求纵场上界。因在每个柱截面上挖去部分的面积至多 $C\epsilon$，沿删去的纵场积分，$\int u^{-h}$ 有界，且 $1+h\nu=\rho$，得到 (5)。

在传递这一步时先不改两端任意小的固定留白内的源，芽读数只用更窄的两端薄层逼近。固定该留白后取格距极限，再取真实芽。最后令留白趋零，上述可积界的一半余量仍可保留。体源的指数连续性给出真实配对。因此在各子段中，传递作为 Hilbert–Schmidt 核满足同一个逐点乘性界，按非负矩形测试即可。对 $Z_L,Z_R,Z$ 亦有同阶费用，因为在球面上各自源变化的一阶积分为 $O(T\epsilon)$，反射所用共形因子有界，逐点均值至多 $CT^{h\nu}$。于是
$$
            N_\epsilon/N_0=e^{O(\gamma)},\qquad
            \|K_\epsilon-K_0\|_2\le C\gamma\|K_0\|_2 ,
                                                                    \tag{6}
$$
后式取 $\gamma\le1$，下标二为 Hilbert–Schmidt 范数。

## 多段合并

把 $[l,r]$ 分为任意固定份数 $m$ 的等长小段，记未挖缝和挖缝的各段传递为 $K_j,L_j$。对每段用 (4) 及 (6)，得
$$
       \|L_j\|_2\le C_m\|K_j\|,\qquad
      \sigma_2(L_j)\le C_m(\gamma+e^{-c_m T^\nu})\|K_j\|.
$$
还需要
$$
                       N_0\ge c_m\prod_{j=1}^m\|K_j\| .            \tag{7}
$$
确实各 $K_j$ 除以范数后，在算子范数中与首秩一项相差至多 $C_m e^{-c_mT^\nu}$。相邻两段的首向量按[两端匹配 (1)](match.md)有共同正的重叠。它们由各自柱段的反复镜像给出，接缝处两边强度相同，离缝为 $s$ 时差至多 $C T s$。首尾的实际端态同理，取固定 $m$ 后 $T$ 充分大即得 (7)。

令 $S=K_\epsilon/N_\epsilon$，由 (6) 有 $\sigma_1(S)\ge1$，且 $\|S\|_2\le C$。对各子段用二次外幂的乘积及 (7)，得
$$
      \sigma_2(S)\le \sigma_1(S)\sigma_2(S)
                  \le C_m(\gamma+e^{-c_m T^\nu})^m .
$$
取 $m\ge2$，以开头两段的 Hilbert–Schmidt 范数和其余段算子范数还得 $\|S\|_1\le C_m$。故 $\sum_{i\ge2}\sigma_i(S)^2\le C_m\sigma_2(S)$。给定任意 $k$ 后取 $m$ 足够大，用 (3) 和[向真实边缘传递](mutual.md#不用真实边缘的逆)得 (1) 第二式。

## 挖缝的图范数

两份向量的重叠由一边的半源取挖后、另一边取挖前的配分，再除以各自平方根配分。三者对数之差为 $O(\gamma)$，因任何高度至少零、至多 $C T$ 的同向球面源的均值都至多 $C T^{h\nu}$，按[局部近远界](pulse.md#把各片摊成体源)在单位立体图内即可。故有 (2) 首式。

在**原**赤道的柱时间上，源离赤道留有 $\operatorname{arctanh}\epsilon$ 的间隙。施 $e^{\epsilon D/2}$ 即把整个上半源向赤道平移这一距离。在三球面坐标中，新源仍至多 $C T$，与挖缝源的一阶距离至多 $C T\epsilon$，因为这是有界速度的光滑共形换元，原窗 Lipschitz，跳跃只在边带。故新向量相对于原向量的范数至多 $e^{C\gamma}$。由谱定理得 (2) 末式。
