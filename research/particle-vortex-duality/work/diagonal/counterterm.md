# 共同质量反项的线性发散系数

**研究推导，待复核。** 使用 GG [构造共同反项](tilt.md#一次缩小气体的参数)时的逐层小场界。对固定 $\kappa>0$、所选 $\delta_0,\ell$，令 $g=e_f=e^{-\ell}5^{-N/2}$，$\epsilon=\delta_0 5^{-N}$。记 $G_*=G(0)$ 为[每个实分量的格点 Green 函数对角值](ultraviolet.md#结论)。则在每层充分大的全部容许环面上，

$$
 \boxed{\quad
   \delta m(N,n)=-2(8\kappa+1)G_*\,g^2
                     + O_{\kappa,\delta_0,\ell}\big((N+1)g^4\big).
       \quad}                                                      \tag{1}
$$

同一结论适用于每个[冻结的层反项](freeze.md)。这里的反项在作用中乘 $\rho^2/2$。若用固定物理耦合 $e$，除以 $\epsilon^2$ 后首项为 $-2(8\kappa+1)G_*\, e^2/\epsilon$，余项至多为固定参数下的对数量级。没有确定对数系数或有限部。

## 由局部相互作用限制二次系数

按[反项的构造](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L97-L105)，在充分大的容许环面写 $\delta m(N,n)=2g^2\mu_0$。[Good 参数的取得](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopG.lean#L18-L29)给同一份 $\mu_0$ 的[无移除递推界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L50-L71)。记 $W_j$ 为这一递推在做完 $j$ 步时的逐站相互作用，即源码高度 $h=N-j$ 的 $\mathrm{WW}$，$V=n^3$，$L_j=5^j$。仍用[小场一步的背景与符号](window.md#结论)，特别 $F_c=(c,c,0)$ 是缩放后常量构形，$x_0=g\rho_f=\epsilon$。取一个整数 $k\le N$，使所有 $1\le j\le k$ 的 $x_0 L_j$、$g_j=g\sqrt{L_{j-1}}$ 都充分小。

沿 $F_c$，由[相互作用和的递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L109-L132)及[推导](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L980-L996)有
$$
  \sum_q W_k(q,F_c)-\sum_q W_k(q,F_0)
          =V\mu_0 c^2+\sum_{j=1}^k(B_j(c)-B_j(0)).                  \tag{2}
$$
这里 $F_0$ 指零标量与零键角。确实，最细 $W_0=\mu_0(c^2-x_0^2)$，每步作二阶项的位置重排，其总和为零。每步还减去一份真空数，在两背景相减时消失。

为核实 (2) 所用的 $\mathrm{FlowSum}$ 的局部性条件，可先将 Good 给出的 [Loc 速率减小](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAsm.lean#L121-L137)，在这个速率处取[一步局部定理 StepOne](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperSer.lean#L41-L50)允许的更小正域，取原域与它的交。原 $W$ 的界在较小域仍成立。各步 $x_0L_j$ 在该域内，窗口半径 $P_j=K_0^2(-\log g_j)^8$ 足够大，$(P_j^3+C_W P_j)g_j$ 足够小。故该步密度有 $\mathrm{FlowSum}$ 所需的局部界。[StepOne 的证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepOneProof.lean#L2906)不要求改变实际的 $W$。这里允许把 $k$ 向最细端退固定几步以满足这些小量，见下文。

写 $L=L_k$。当 $|c|<r/L$、$r>0$ 足够小时，$F_c$ 是整个递推各高度均有界的临界构形。由 [Loc 的全纯性和逐站界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L30-L42)，(2) 左边在该复盘内有界于 $2C_W V/L^3$。Cauchy 估计给
$$
          \left|\mu_0+\frac1V\sum_{j=1}^k[c^2]B_j(c)\right|
                         \le C/L .                                 \tag{3}
$$
这一界只用到原相互作用的逐站控制，不需要把最终的相关系数为零额外用一次。

## 逐步压力与累积行列式

[一步压力余项 (1)](window.md#结论)将每个 $[c^2] B_j(c)$ 换为 $[c^2]\tfrac12\log\det H_j(c)$。$H_j$ 只包含经典能量和一步核。按细体积计的误差至多
$$
                \frac{C}{V}\frac{V}{L_{j-1}^3}L_j^2 g_j^2
                       =25 C g^2 .
$$
[块树消元 (1)](tree.md)把行列式之和的二次系数除以 $2V$ 后化为
$(8\kappa+1)G_n(0)+O_\kappa(L^{-1}+x_0^2 L)$。于是
$$
           |\mu_0+(8\kappa+1)G_n(0)|
                 \le C(L^{-1}+x_0^2 L+k g^2).
$$

取 $k=N-k_0$，固定 $k_0$ 足够大，因 $x_0 L=\delta_0 5^{-k_0}$ 和 $g_k=e^{-\ell}5^{-(k_0+1)/2}$，这满足全部小量。此时 $L^{-1}+x_0^2 L=O_{\delta_0,\ell,k_0}(g^2)$。由三维频率壳求和，$|G_n(0)-G_*|\le C/n$。具体地，靠零的固定个网格胞积分及非零采样各为 $O(1/n)$，其它胞作中心求积，二阶导数界 $C |p|^{-4}$，乘网格宽平方后求和仍为 $O(1/n)$。因 $n\ge5^N$，这也在允许误差中。有限个初层可用原有反项界放大常数。乘回 $2g^2$ 即得 (1)。

## 对紫外局部律的后果

[固定格步公式 (1)](ultraviolet.md#结论)与[变分](variation.md)中的 $\mu$ 在本窗口必为 $-(8\kappa+1)G_*$，所以共同常模 $W$ 几乎必然为零。每个允许的冻结层族在固定格步的联合紫外极限均相同。模长的单点极限是两个独立、方差为 $G_*$ 的实高斯分量的欧氏范数，$\lim\mathbb E\rho_0^2=2G_*$。

因此[早期构造约定下的固定有界密度](density.md#结论)在连续聚点中给出同一个确定常数
$$
               b=\int_0^\infty
                    g_d(r)\frac{r}{G_*}e^{-r^2/(2G_*)}\,dr .
$$
这里 $g_d$ 是作用于 $\widetilde\rho=\rho-\rho_f$ 的任意固定有界 Borel 函数。总变差和 $\rho_f\to0$ 见[局部极限](ultraviolet.md#回到逐层和密度)。该公式也给出 $\rho$ 和 $\rho^2$ 等固定多项式的极限均值。未重标的密度涨落由[两类反射的红外界](infrared.md#物理格距下的局部平均)消失。这个结论没有构造物理尺度上的非平凡重整化复合标量。
