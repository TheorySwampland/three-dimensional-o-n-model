# 用一步高斯核强迫固定高度的读数落入保留区

**研究推导，待复核。** 固定 $\kappa,d,\ell$ 与[共同反项](stability.md#结论)。取固定高度 $i\ge1$，$N>i$。在[原格增广正律](witness.md#正律上的径向读数)上，从最细高度 $N$ 到最粗高度零，依次取真实的标量高斯核与键平均。记配置为 $Y_j=(z_j,U_j)$，格距 $d5^{-j}$。本页的 $Y_j$ 表示配置，连续磁通 $Y$ 不带这一格层下标。记 $g_j=E5^{-j/2},\,l_j=-\log g_j$。

## 结论

取一个规范不变的实有界 Borel 读数 $O(Y_i)$，只用固定有限盒内的站点及两端都在盒内的键，$|O|\le1$。对最粗格上一组等距平移 $x\in T$，令 $O_x$ 为相应平移。在容许环面上可使 $|T|\ge c_i M^3$，$M$ 为最粗边长。记
$$
      Z(s,1)=Z\,\mathbb E\prod_{x\in T}(1+sO_x),
$$
$Z$ 是真实配分。取高度 $H>i$。把气体中每个含任一高度 $h\ge H$ 的非空 $\mathrm{HO}(c,h)$ 的无标记分量另乘 $w$，所得多项式记为 $Z(s,w)$。当 $H<N$ 时，有
$$
 \boxed{\quad
              Z(s,w)\ne0\qquad
               (|s|\le a_i,\ |w|\le e^{l_H}).
          \quad}                                                     \tag{1}
$$
$a_i>0$ 可依赖固定读数的支撑及固定参数，**不依赖 $N,H,M$**。只要求环面在原构造下足够大。这一点与[最细面整数位移](tilt.md#一次缩小气体的参数)的 $N$ 依赖不同。$Z(s,0)$ 是删去全部高处保留区之后的积分，见[高层截断](cut.md)。

## 选定稀疏平移

用高度 $i-1$ 的相邻有限站点矩形 $B$，使它的 $5^3$ 块的并含第 $i$ 层所读全部格点。取各 $x$ 对应的 $B_x$ 互不交。具体可在最粗周期盒内每隔固定整数 $p$ 步取一点，$p$ 足够大，在周期边界再留 $p$ 步。忽略有限初段，$|T|\ge c_i M^3$。对固定 $M$ 这一选择与 $N$ 无关。真实增广律在最粗格整步平移下不变。

取步 $i\to i-1$ 的噪声
$$
     \xi(y)=z_{i-1}(y)-(\mathrm{avz}(U_i) z_i)(y).
$$
给定 $Y_i$ 及全部较细历史，这些变量是相互独立的圆对称复高斯，密度 $\pi^{-1}e^{-|\xi|^2}$。令
$$
    \mathcal A_x=\{|\xi(y)|>D_i\text{ 对每个 }y\in B_x\},\qquad
             p_i=\exp(-D_i^2 |B|).
$$
这里 $D_i$ 稍后选为固定大常数。因各 $B_x$ 不交，有正律恒等式
$$
     \mathbb E\prod_{x\in T}(1+sO_x)
          =\mathbb E\prod_{x\in T}
                        (1+s p_i^{-1}\mathbf1_{\mathcal A_x} O_x).
                                                                    \tag{2}
$$
相应指标在整条历史作规范变换时不变。将实噪声取大只为修改被积函数，不在改变模型之后假定它仍有原理论的估计。

## 为何这些块一定保留

对原展开的任一非零结构，令 $h=i-1$。若 $y$ 对应的整个 $5^3$ 块没有落入 $\mathrm{HO}(\sigma,h)$，则这块全在活动区，因为[保留集为整块的并](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L46-L55)。由[结构的外边界条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L87-L111)和[实际窗口](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L43-L63)，整个块上都适用 $\mathrm{Rgl}$ 及相对于中心的 $K^2 l_i^8$ 上界。

[折叠数据正则性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L69-L91)给
$|z_{i-1}(y)|\le c_7/g_{i-1}$。
该中心来自折叠小场解。若有解，它在规定小球内，[各级数据界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L101-L120)使中心的细一级标量逐站至多 $C/g_i$。无解回零时也有这个界。再由[相对标签条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCndF.lean#L41-L49)及轴规范保持模长，得块内每个
$|z_i|\le C/g_i+K^2 l_i^8$。所以
$$
                  |\xi(y)|\le c_7/g_{i-1}
                              +\sqrt5(C/g_i+K^2 l_i^8).
$$
取 $D_i$ 比右边大一。此处只用活动区窗口，未把一般被违反的截止条件误作必然的结构标号。故 $\mathcal A_x$ 成立时，$B_x$ 上方的每个块都已保留。

对分离族，保留集是各分量保留集的不交并，且[不同分量在该高度的距离有下界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L48-L65)。$B_x$ 的块并连通，故只可能由一个分量承载。对于单个无标记分量 $c$，令 $T_c$ 为 $B_x$ 的全部块均落在 $\mathrm{HO}(\{c\},h)$ 内的 $x$。族内不同 $T_c$ 互不交。$B_x$ 本身落在 $\mathrm{RR}(\{c\},h)$。由[两级场的保留等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFactProof.lean#L456-L475)，$\xi$ 和 $O_x$ 所读站点及内部键可在该分量的场上计算，等式包括两端均在集合内的所有键。$\mathrm{avz}$ 只读块内部路径。

## 分量乘数

在[逐历史的结构和](witness.md#正律上的径向读数)中使用 (2) 右侧。先在原格配分乘全部高斯核，再应用对每个实际新标量成立的[逐步结构等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L87-L100)。整份读数按每步的角点规范变换不变，所以可在按结构换元时保留。若未满足上述几何包含关系，该处指标为零。满足时由保留等式，每个分量可直接乘
$$
          \prod_{x\in T_c}
            (1+s p_i^{-1}\mathbf1_{\mathcal A_x}O_x).               \tag{3}
$$
读数在该分量相应高度的 $\mathrm{fldC}$ 上计算。它只读该分量的保留变量和最后的区域标签，见[各高度的可读关系](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldProof.lean#L712-L753)及[保留积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldUse.lean#L29-L119)。因而在活动积分前可提出，原气体只变分量因子 $\Phi_c$。这些都是有界可测乘法。绝对可积性在固定有限体积上随原界保留。有预留标记的分量不进入无标记配分，可原样保留。

每个被承载的 $x$ 至少占据高度 $i$ 的一个站，其单位格像落入 $W(c)$。故 $|T_c|\le125^i|W(c)|$。以 $\gamma$ 记原气体指数 $\kappa'/16$。取 $a_i>0$ 使
$$
                 (1+a_i/p_i)^{125^i}\le e^{\gamma/2}.
$$
(3) 的模于是至多 $e^{\gamma |W(c)|/2}$，可由[原有长度权](tilt.md#一次缩小气体的参数)的一半支付。$\gamma$ 在所有高度上固定。

## 高处分量的变量

对无标记分量，若某 $h\ge H$ 有非空 $\mathrm{HO}(\{c\},h)$，就再乘 $w$。对任一分离族，这些因子的模乘积在 $|w|\le e^{l_H}$ 时至多
$$
        \exp\left(\sum_{h=H}^{N-1}
                               l_{h+1}|\mathrm{HO}(\sigma,h)|\right)
                      \le e^{\mathrm{costF}(\sigma)} .
$$
用到了各高度保留集的不交性和[成本定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L73-L82)。按[高层保留区的价格](history.md#保留区与有符号权重的总量)，在分量积分上界的 $C_t^{12}\mathrm{costF}$ 中再加一份 $\mathrm{costF}$，用 $2C_t$ 作[形状价格](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriceProof.lean#L96-L131)的常数即可。

这里要在整个高斯膨胀区间处理价格，故先把气体类的膨胀参数选为 $\eta=1/(2C_t)$。原来的[分量积分估计](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L120-L139)对 $1\le\mathrm{lam}\le1+2/C_t$ 成立，因而覆盖形状求和采用的较小区间 $1\le\mathrm{lam}\le1+2\eta$。对这一类及指数 $\gamma/2$ 先选无根定理所需的小量，再按[统一门槛](uniform.md#二次型及积分的下界参数)把原证明与 $2C_t$ 费用所需门槛一起满足。二次型上下界及逆矩阵衰减仍用 $C_t$，只在价格的 $C_t^{12}$ 系数处支付额外成本。最后将 (3) 的因子付入各分量价格，长度指数由 $\gamma$ 减至 $\gamma/2$。其余连接项的条件在非零处不变。这样两种乘数同时满足[无根气体条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L211-L246)，即得 (1)。

## 两个对数后果

对固定 $s$，$w$ 的次数至多 $M^3$，因为分离族的非空支撑两两不交。取 $H$ 足够大，由 (1) 按根展开对数，
$$
      M^{-3}\left|\log\frac{Z(s,1)}{Z(s,0)}\right|
                             \le 2 e^{-l_H}.                         \tag{4}
$$
取从 $w=0$ 延拓的分支。对实 $s$ 且 $|s|\le a_i$，可令 $a_i<1/2$，原 $Z(s,1)>0$ 且实 $w$ 上无零，故为实对数。$s$ 的次数至多 $|T|$。同样对实 $|s|\le a_i/2$，
$$
    \left|
      |T|^{-1}\log\frac{Z(s,1)}{Z(0,1)}
                      -s\,\mathbb E O\right|\le C_i s^2 .           \tag{5}
$$
一次系数来自 (2) 及真实平移对称。这里 $C_i$ 可以极大，但在随后 $N,H\to\infty$ 时不再发生变化。
