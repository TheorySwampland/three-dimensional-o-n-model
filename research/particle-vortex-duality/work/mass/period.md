# 真实截面周期在 GG 分量上的精确分解

**研究推导，待复核。** 沿用[真实 GG 末层密度](../gauge/coarse.md#末层的输入)，不加两枚预留标记。最细高度 $N\ge1$，最粗高度零，最细边长 $n=5^NM$。在本文只考察垂直于固定轴的周期 $\mathsf K\in\mathbb Z$，以 $2\pi$ 为一。用投影在这方向的面取向，所有求和都只取这个分量。其余两轴完全一样。

## 结论

每个无标记分量 $c$ 有整数读数 $k_c(x,w_c)$，只用 $\Phi_c$ 容许读取的实标签 $x$ 和该分量的保留变量 $w_c$。在非零的每一分离族 $\sigma$ 上，
$$
              \boxed{\qquad
                   \mathsf K=\sum_{c\in\sigma}k_c(x,w_c).
                    \qquad}                                        \tag{1}
$$
这在活动积分**之前**对整份有权历史成立。固定分量为单独一族，在[点态质量证明的外部延拓](rigid.md#保留塔的能量)上，确定性塔的真实最细面闭合，周期仍为 $k_c$。特别该塔能量有下界
$$
               \boxed{\qquad
       \mathcal E_{\{c\}}\ge \frac{n\epsilon}{e^2}
                              I_{\epsilon,n}(k_c) .
               \qquad}                                             \tag{2}
$$
$I_{\epsilon,n}$ 为[二维格点的经典最小值](classical.md#固定荷的精细下界)。这里取物理单位下 $t=0$、最细格距 $\epsilon$、电荷 $e$。推导只用当层有效轨道的共同条件，允许按[提前停止](../diagonal/segment.md#停在较细高度)改变单位。

## 每一层的实面差

对第 $j$ 层真实圆周键记 $f_j(p)$ 为面环量的主角，统一在 $(-\pi,\pi]$。以 $F_N=f_N+2\pi l_N$ 为最细实提升，$l_N$ 为主角上的整数差额。对一步定义
$$
         \delta_j=\mathcal Q_2^{(5)} f_j-f_{j-1},\qquad 1\le j\le N ,
$$
$\mathcal Q_2^{(5)}$ 为按 $125$ 个偏移平均的五乘五面和。它保持各分量的全格和至因子 $1/5$。取 $A_0(l)$ 为末层非负实站规范中每键的主角。恒等地
$$
 \begin{split}
     \mathsf K
        ={}&\frac{1}{2\pi M}\sum_p
                          (f_0-d_{\rm lat}A_0)_p\\
           &+\sum_{j=1}^N\frac1{2\pi\,5^{j-1}M}
                                \sum_p\delta_j(p)
                      +\frac1n\sum_p l_N(p).                       \tag{3}
 \end{split}
$$
只需从最细全格和除以 $2\pi n$ 逐次迭代，每层均为实际圈平均，$d_{\rm lat}A_0$ 全和为零。此式不要求 $f_j$ 或 $\delta_j$ 闭合，也不要求它们各自有整数周期。

若父面 $p$ 的相应有限个子块内所有子面主角模都至多 $1/100$，则 $\delta_j(p)=0$。这里可用父面四角各自的子块并加二十子格步的余地。所用圈按[原平均与扫面](../guard/half.md#实面提升与角字符)至多六十枚面，主角都不跨支，该处六面和为 $2\pi$ 整数且很小，故为零。于是父角是实面平均，仍未跨支。

## 所有非零项均在保留区

对 $j\ge1$ 记 $H_j=\mathrm{HO}(\sigma,j-1)$，$R_j=\mathrm{RR}(\sigma,j)$，$r_j=\mathrm{rh}(j)$。对每个保留变量和实标签使末层分量因子非零的构形，所有内部窗口中的活动历史有[原参考场界 (5)](../diagonal/history.md#全部窗口内的小参考场)。也包括所有移心标签取零的确定性塔。故
$$
         |f_j(p)|>1/100\quad\Longrightarrow\quad
          \operatorname{dist}(\operatorname{base}p,
                                   \mathrm{dpS}(\sigma,j))\le r_j.
$$
原上界为 $K^6 r_j g_j\ell_j^8$，在充分小电荷下对全部 $j$ 小于 $1/100$。在最细层也有这一步。对 $j<N$，[深处集合](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L130-L145)包含在 $R_j$ 内。$j=N$ 时是该步的 $\mathrm{layA}\,1$。按[几何距离 (a)、(c)、(d) 及分量取并](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L45-L65)，两者到 $H_j$ 外至少有 $10r_j$。因此每个大面附近至少八倍 $r_j$ 的球都在 $H_j$ 中。$r_j$ 的下端可取足。不同分量的保留站在该层相距至少 $5^j(g.r-1)$，故相邻的保留站属于同一分量。以上每一球整体属于一份 $H_j(c)$。

于是 (3) 中的三类非零项按下列规则分到各分量。

* 若 $\delta_j(p)\ne0$，上述子块邻域必有大面。故读取 $\mathcal Q_2^{(5)} f_j$ 所需的**全部**面角点和当前父面四个五进块都在同一 $H_j(c)$ 内。父面四角属于 $R_{j-1}(c)$。在同一结构的所有实际窗口中，这些子级键的值由本分量的保留自由键和父级键固定，不受未保留标签影响。确实[保留数据的逐层相合](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldProof.lean#L720-L734)以保留集是五进块的并及[角纤维公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L106-L119)为依据。跨块键两块都被保留，因此同一论证适用于全族与单独的 $c$，也可把活动标签换成任意其它窗内值。向粗端归纳至 $R_0(c)$ 即得。这里无需对大面作小实提升。
* $l_N$ 仅支于[自由整数面 $\mathrm{Pfc}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L125-L141)，其值正是 $w_c$ 给出的整数，见[整面重编号和分量的互斥性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L357-L405)。实际支撑上有唯一这样的重编号，见[原和的对应](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L895-L953)。
* 末层 $f_0-d_{\rm lat} A_0$ 只可能在某边主角绝对值大于 $1/4$ 的面非零。按[末层大角判据](winding.md#真实增广律的大角键)，这类边邻接 $R_0(c)$。整个面读取的键都在 $\mathrm{WW}(c)$ 中，给定相应末层标签即固定。对于后面使用的外部极小延拓，$\mathrm{WW}$ 外各角仍至多 $C_{\kappa,d} E\ell^4$；不需要原来的窄窗恰成立。

在第一条，可把分量的候选面定义为上述所需子块及其邻域都在 $H_j(c)$ 的面，实际只需四块及所有读到的角点。若不在任一候选集，由小角论证该项为零。各层选择仅用离散结构。

## 单分量及延拓

取 $c$ 单独一族，在 $\mathrm{WW}(c)$ 内保持 $\Phi_c$ 所读标签，外部全部置零，按原 $\mathrm{fldC}$ 或全窗口中心生成一份塔。取 (3) 的值为 $k_c$。只在 $\Phi_c\ne0$、各移除标签位于其取值域时读取，余处可置零。其可测性由[中心塔可测性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKepA.lean#L24-L42)给出。这个单分量的真实最细面闭合，因[局部闭性指标和远处小面判据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L573-L617)成立。具体地，接触自由整数面的三胞在 $\mathrm{Rgc}$ 中已检查，所有其它三胞的主角在最细层小。后一点也可直接用 $\mathrm{OKw}$ 对未违反的保留面、对触及活动的面用上述参考球。故 $k_c$ 是整数。由上一节相合性，全族每处的可能非零项恰在单独 $c$ 上读出相同的值，证得 (1)。

在单分量的[外部延拓](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPtProof.lean#L1227-L1265)中，$\mathrm{WW}(c)$ 内全部标签不变，$\mathrm{OKw},\mathrm{OKz}$ 及[可容许性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPtProof.lean#L1280-L1320)仍成立。对这份确定性塔用[保留区外的小面界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEnlProof.lean#L945-L983)和同一 $\mathrm{OKw}$，得到同样的闭性与非零项支撑。因此其周期也恰为 $k_c$。未将其余实际最细场值同确定性塔作逐点等同。

从[完整塔能量](rigid.md#保留塔的能量)舍去非负软钉、纵向键及其余两种面。最细标量除以 $\sqrt\epsilon/e$。乘 $e^2$ 后，对每个横截面正得到 $\epsilon\mathcal I_\epsilon$，且周期都是 $k_c$。按全部 $n$ 个截面相加得到 (2)。
