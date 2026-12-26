# 首次超额水平上的符号簇与高频投影

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取周期热力学极限，W、可积二荷纪录和磁根共同子列。取[首次超额水平](../largefield/level.md#结论)的真实双层图，写 $q=q_R\to1$，$0\le q\le1$，
$$
       J=q I+(1-q) vv^{\mathsf T},\qquad
       dQ=\frac{\exp(U+q B)}{\mathbb E\exp(U+q B)}\,d\mathbb P,\qquad
       U+qB=\sum_{a=1}^N (Y^a)^{\mathsf T} J (Y')^a.
$$
$\mathbb P$ 表单层零场起始图的独立两份，$Y$ 的单轴协方差 $K$ 满足 $Kv=v>0$、$\|v\|_2=\|K\|_{\rm op}=1$，$-\operatorname{cum}_4 Y_v^a=3\eta^4$，$\tau=\eta^2$。不限制 $1-q$ 与 $\tau$ 的相对大小。以下均在充分大的有限偶周期图操作。

## 结论

选任意一轴，省略轴标，**本页固定用** $X=\eta Y,\ X'=\eta Y'$。令 $F$ 为[胞内主模投影](../harmonic/cell.md#低空间模式与一层内部的符号簇)，各胞边长 $\asymp\delta R$，$0<\delta<1$ 固定，$D=I-F$。取第二层内部的同轴 FK 簇 $C$，记
$$
             w_C=|X'|\mathbf1_C,\quad a_C=v^{\mathsf T}w_C,\qquad
                         X'=\sum_C\sigma_C w_C .
$$
可取仅依赖纪录指数 $\rho\in(1,3/2)$ 的 $c>0$，使
$$
 \boxed{\qquad
    \limsup_R\mathbb E_Q
         \left|\sum_{a_C\ge\tau}\sigma_C X^{\mathsf T}D w_C\right|
                         \lesssim \delta^c .
       \qquad}                                                       \tag{1}
$$
对小簇 $a_C<\tau$ 令 $W$ 为这些 $w_C$ 作列的矩阵。存在仅由第二层及内部开边决定的逐项非负且半正定的实矩阵 $\Lambda,\Lambda_0$，对任意 $u\ge0$ 有
$$
      (u,W^{\mathsf T} D K D W u)\le (u,\Lambda u),\qquad
      (u,W^{\mathsf T}(K+F K F)W u)\le(u,\Lambda_0 u).               \tag{2}
$$
对任意固定 $1\le p<\infty$，
$$
 \boxed{\begin{aligned}
  \big\|\,\|\Lambda\|_{\rm op}\big\|_p&\lesssim_p\tau\delta^c,
          &\big\|\,\|\Lambda_0\|_{\rm op}\big\|_p&\lesssim_p\tau,\\
  \|\operatorname{tr}\Lambda\|_p+\|\operatorname{tr}\Lambda_0\|_p
                     &\lesssim_p\tau^c .
 \end{aligned}}                                                      \tag{3}
$$
各上界的常数不依赖于 $\delta$。给定第一层、第二层除本轴符号外的资料及第二层内部的开边，簇号独立，且
$$
      t_C=\mathbb E[\sigma_C\mid\text{上述资料}]
            =\tanh(X^{\mathsf T}Jw_C/\tau),\qquad
      \left\|\sum_C t_C^2\right\|_p\lesssim_p 1/\tau.                \tag{4}
$$
这使得小簇上只需控制 $\sum_C (X^{\mathsf T}D w_C)^2$ 的期望，见下文。所有矩范数均在 $Q$ 及附加的内部开边下。

## 总量与各胞二点

记 $\mathcal Z=\tau(U+qB)$。由[首次水平的指数矩 (1)](../largefield/level.md#结论)，$\mathcal Z$ 及每一轴的 $X^{\mathsf T}J X'$ 有一致小指数矩，而且
$$
                        dQ/d\mathbb P\le e^{\mathcal Z/\tau}.
                                                                    \tag{5}
$$
因为分母至少一。内部开边按给定第二层的同一方案抽取，因此加上它们后仍有 (5)。给定振幅，原轴符号图是铁磁 Ising，跨层边矩阵现在是 $J$，逐项非负。仅在第二层内部抽其 FK 边，给定第一层时留在各簇上的场恰为 (4) 所示。于是
$$
      \tau \sum_C t_C^2\le
           \sum_C t_C X^{\mathsf T}Jw_C
$$
是由 $X^{\mathsf T} J X'$ 的条件均值上控，得到 (4)。

另外有
$$
            \mathbb E_Q[(g^{\mathsf T}X')^2]\lesssim
                (v^{\mathsf T}g)^2+\tau K(g,g) \qquad(g\ge0).       \tag{6}
$$
这是[正弱窗界 (2)](../largefield/pin.md#正的弱磁窗)，说明所用范围。只加 $U$ 的秩一模型，在右侧两项之和归一到一后读数紧。事实上在主模线性化积分的任意辅助参数紧集上，单层均值用非负窗的一弱腿界，方差用[强场比较](../harmonic/strong.md#一张有限图上的比较)，辅助参数本身有可积尾。由[首次水平的有界密度部分](../largefield/level.md#先取压强的一个水平)，除任意预先指定的小常数概率外，$Q$ 相对该秩一模型的密度有界，取超额水平充分小即可。$Q$ 下非负磁窗沿单轴的四阶矩至多三倍方差平方，所以有固定概率达到标准差的一半，以绝对值计。两者合用得 (6)。这里不需要再扣任何 $\tau vv^{\mathsf T}$ 耦合，也未用钉住极限的推论。

## 小簇的两张矩阵

对 $g\ge0$、$K(g,g)=1$，仍有
$$
      \left\|\tau\sum_C\log\cosh(g^{\mathsf T}w_C/\tau)\right\|_p
                       \lesssim_p1 .                               \tag{7}
$$
这是[参考律中的符号](weight.md#参考律中的符号)取 $s=\tau$ 的同一证明。具体在 $\mathbb P$ 下，去掉最前面的 $\tau$ 后对和取指数，其期望是 $\mathbb E e^{Y_g/\eta}\le e^{1/(2\tau)}$。按 (5) 将 $\mathcal Z$ 在所测阈值的一半处分割，得到 (7)。

因此[非负列包络 (3)](weight.md#自选列的包络)仍成立，具体是
$$
            \|\langle g,w\rangle\|_p
                        \lesssim_p\sqrt{K(g,g)}\qquad(g\ge0)
                                                                    \tag{8}
$$
适用于 $0\le w\le \sum_{a_C\ge\tau}w_C$，也适用于 $w=\sum_{a_C<\tau} (a_C/\tau)w_C$。前者用 $\tau\#\{a_C\ge\tau\}$ 有全部固定矩，后者用 $\tau^{-1}\sum_{a_C<\tau} a_C^2$ 有全部固定矩，均由 (7) 的 $g=v$ 得到。再用 $u b\le \log\cosh b+u^2$ 对 $0\le u\le1$ 即可。

沿用[小簇矩阵 (3)–(6)](shell.md#盒质量与算子范数)的覆盖盒及两张逐项上界 $\mathcal K,\mathcal K_\delta$。取
$$
      \Lambda_0=C_0 W^{\mathsf T}(I+F)\mathcal K(I+F) W,\qquad
             \Lambda=C_0 W^{\mathsf T}\mathcal K_\delta W .
$$
这直接给 (2)。说明 (3) 需要的输入。对算子范数，在[行和公式 (3)](shell.md#盒质量与算子范数)中取 (8) 的第二种 $w$，得每个 $t$ 档的上界 $\tau U_* t^{3-\rho/2-\xi}$，其中 $0<\xi<\min(3-3\rho/2,1-\rho/2)$，$U_*$ 有全部固定矩。按两种距离费用求和给 $\tau$ 与 $\tau\delta^{3-3\rho/2-\xi}$。对迹，内部簇合并进全图簇仍只增加非负窗质量的平方和。故[小簇的迹 (6)](shell.md#小簇的迹)只须把各盒二点上界换成这里的 (6)，使用 (7) 给的小簇质量界，得到两迹的 $L^p$ 界 $C_p\tau^{1-\rho/3}$。由于本页取初始零场作参照，无须该文中带实场的核替换。

## 大簇的高频

取非负 $w$ 满足 (8) 且只读第二层及独立种子。记
$$
        b_\delta(w)=K(Dw,Dw)+
                  \delta\,\big(K(w,w)+K(Fw,Fw)\big).
$$
由[包络及双差分 (4)–(5)](weight.md#自选列的包络)，
$$
              \|b_\delta(w)\|_p\lesssim_p
                            \delta^{3-2\rho}+\delta.                \tag{9}
$$
现在必须用[两窗的带号大场 (1)](compact.md#两根磁窗中一根近高斯时的带号大场上界)。令 $\ell=K(w,w)+K(Fw,Fw)>0$，零时 $w=0$。两窗 $Y_{Fw}/\sqrt\ell$ 和 $Y_w/\sqrt\ell$ 方差至多一，且
$$
   0\le Fw/\sqrt\ell\le C\delta^{-3}v
$$
因 $v^{\mathsf T}w\le\sqrt{K(w,w)}$。
第一窗的四阶亏损四次根为 $O_\delta(\eta)$，由[非负窗的亏损单调性](../summable/average.md#两对变量的正性)。在参考律 $\mathbb P$ 下先固定第二层及种子，用这两根窗及相反号的参数 $\pm\sqrt{\ell/(\tau b_\delta(w))}$。参数绝对值至多 $\delta^{-1/2}/\eta$。对每个固定 $\delta$，取充分大 $R$ 使 (1) 中除以参数平方的误差小于 $\delta/2$，得到
$$
         \tau \log\mathbb E_{\rm 第一层}
              e^{\,\pm\langle X,Dw\rangle/(\tau\sqrt{b_\delta(w)})}
                              \le 2 .
$$
此处右侧常数与 $\delta$ 无关，允许起效半径依赖 $\delta$。按 (5) 和 $\mathcal Z$ 的指数尾，和 (7) 一样分割，得在 $Q$ 下 $\langle X,Dw\rangle/\sqrt{b_\delta(w)}$ 的各固定矩有界，零分母时取零。结合 (9)，并将大簇按实际正负号分组，各用一次非负列比较，得 (1)，可在各式采用同一更小的 $c>0$。

小簇部分若已有
$$
     \limsup_R \tau^{-1}
             \mathbb E_Q \sum_{a_C<\tau}\langle X,Dw_C\rangle^2
                                 \lesssim\delta^{c'},
$$
则其高频贡献的一次绝对矩上极限至多 $C\delta^{c'/2}$。确实簇号条件均值项用 (4) 与 Cauchy，中心项用条件独立的方差上界，多得一项 $\sqrt\tau$。这里给出的是相应的矩阵及大簇估计，不以单列比较代替小簇的集体高矩。
