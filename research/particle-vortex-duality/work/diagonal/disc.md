# 整个截面磁通的复无零盘

**研究推导，待复核。** 用[局部探针的 GG 参数](tilt.md#一次缩小气体的参数)，$N\ge1$ 固定，$g=e\sqrt\epsilon\le1/\sqrt2$。$n=M5^N$ 取原构造的充分大容许环面。$F=db+2\pi m$ 是单位电荷联络曲率，$K_i$ 为[沿坐标轴的整数周期](winding.md)。

## 结论

存在 $r_N>0$，与该层环面大小无关，使
$$
              \boxed{\qquad
           \mathbb E\exp(z n K_i)\ne0\qquad (|z|\le r_N).
                       \qquad}                                     \tag{1}
$$
允许[稳定段](stability.md#结论)内的给定质量增量。这里是**同时**在整个环面加入线性复磁源。逐个小窗着色后用实参数 Hölder 不能推出 (1)。本页将最细格的全部面按起点分组，并在自由面整数的高斯求和中留出一半指数。半径可以很小，下文给的选择随 $N$ 退化。

## 同时迫使每一块的读数可取

把最细层分成第一步的 $5^3$ 站点块 $B$。对给定法向 $i$，按正面起点分配所有这类面给块，记为 $\mathcal P_B$，按法向定向。定义
$$
               L_B=\frac1{2\pi}\sum_{p\in\mathcal P_B}F_p,
                          \qquad \sum_B L_B=nK_i .
$$
每个 $B$ 取一条内部边及其四面整数轨道，如[单块构造](tilt.md#一条边的整数轨道)，四面连同全部顶点都在本块内。令 $P_B$ 为轨道条件平均，$E_B$ 为其中指定一面不在主值支的事件。四面集互离，且对每种方向，轨道位移在本块所分配的面上总和为零。因此**每个** $L_B$ 是全部这些轨道的共同不变量。分块的界面上有跨块面并不妨碍这一点。写 $p_B=P_B\mathbf1_{E_B}\ge p_*=(1+e^{8\pi^2/g^2})^{-1}$。

暂将 $L_B$ 奇截断在 $[-J,J]$，记 $L_B^{(J)}$。共同条件平均给
$$
 \begin{split}
   \mathbb E\exp\big(z\sum_B L_B^{(J)}\big)
      &=\mathbb E\prod_B(1+U_B),\\
   U_B&=\frac{\mathbf1_{E_B}}{p_B}
                               (e^{zL_B^{(J)}}-1).
 \end{split}                                                        \tag{2}
$$
右侧在每个有限体积中先是有界乘子。若 $U_B\ne0$，该指定面为首步违反面。所在分量的首步保留集包含 $\mathcal P_B$ 的所有角点。为说明所需的一格扩大，从指定面的任一角点出发，块内及块外一格的这些点与它的最大范数距离至多五。每走一步，所处铺分胞相同或相邻。故至多五层相邻扩大已覆盖它们，落在首步的十一层保留区内。见[从违反元到保留点](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L325-L354)中用到的铺分相邻性和十一层包含。给定轮廓后，$p_B$ 亦只读同块的四面。因而 (2) 的全部乘子可以同时按[真空分量插入法](tilt.md#在真空积分公式中插入)放入相应的 $\Phi_c$。具体将指定面在分量 $c$ 首步违反集中的所有块记为 $\mathcal B_c$，置
$$
             \widetilde\Phi_c=\Phi_c\prod_{B\in\mathcal B_c}(1+U_B).
$$
在同一个分离族中这些块集互离，且 $|\mathcal B_c|\le125^N |W(c)|$。不在任何此类集合中的块在非零被积项上 $U_B=0$。对原分量数据使用[保留真曲率的等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L354-L405)时，任一有自由整数的所读面只属于当前分量。无预留标记的配分只使用无标记分量，其余分量可不改。

## 自由整数的实际余量

令 $\mathcal D_c$ 为分量的最细自由整数面集，即原文的 $Pfc$，$f_p^{\,c}$ 为其实际动能归一化曲率，即 $F_p/g$。在分量数据中按[定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L146-L155)从 $\mathrm{ftr}$ 读取。有
$$
   \log|1+U_B|
       \le (1+p_*^{-1})|z|\,|L_B|
       \le C(1+p_*^{-1})|z|
           \left(1+\sum_{p\in\mathcal P_B\cap\mathcal D_c}
                                           (f_p^{\,c})^2\right).
$$
第一步用 $|e^w-1|\le |w|e^{|w|}$，第二步用其余面满足 $|F_p|\le\pi$。绝对常数可含固定块大小。令 $\kappa_0$ 为原气体指数，取
$$
      C(1+p_*^{-1})|z|
                          \le\min(1/8,\kappa_0/(2\cdot125^N)).
$$
于是
$$
  |\widetilde\Phi_c|
     \le e^{\kappa_0 |W(c)|/2}|\Phi_c|
              \exp\!\left(\frac18\sum_{p\in\mathcal D_c}(f_p^{\,c})^2\right).
                                                                    \tag{3}
$$
每面只按自己的起点计一次。最后的增益不能仅用原来的抽象气体界，需要回到它的证明。

在[点态能量界及保留因子](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L79-L114)中，$\mathrm{kepF}$ 包含
$$
                \exp\left(-\tfrac14
                       \sum_c\sum_{p\in\mathcal D_c}(f_p^{\,c})^2\right).
$$
将 (3) 的最后一项逐分量并入，只需把 $1/4$ 改为 $1/8$。以下核对在该处之后的估计为何仍用同一组常数。

* [保留变量的逐点上界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKepG.lean#L178)把这一高斯原样留到[整数求和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKepH.lean#L95-L151)。对固定其余变量，$f_p^{\,c}=f+2\pi l/g$，$f$ 不依赖整数表。于是
  $$
                \sum_{l\in\mathbb Z}e^{-(f+2\pi l/g)^2/8}
                       \le C_i .
  $$
  正是[原一维求和式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKepC.lean#L135-L147)取 $f/\sqrt2,\sqrt2g$。因 $\sqrt2g\le1$，连 $C_i$ 都不用换。其它变量的测度和积分全未变，故 $\mathrm{KepInt}$ 的右端逐字保留。
* 在[钉扎质量积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPinE.lean#L125-L201)的步骤中，先将各单分量绝对积分乘成一次联合积分，重排标签坐标后才用点态上界。就在该上界处把原被积函数乘 (3)，原本为零的项仍为零，所需的标签支撑限制也不变。保留曲率在[重排后的标签读法](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPinC.lean#L72)中相同，所以 $1/8$ 的修改同样相容。上一项的积分上界适用，标签高斯及其余数值界未变。因此[钉扎质量结论](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThmC0Proof.lean#L245-L260)只增加 $\prod_{c\in\sigma} e^{\kappa_0|W(c)|/2}$。此处是重用积分证明，没有说改后的因子还满足原 $\mathrm{IsExp}$ 等式。
* 将这个确定因子先逐分量除去，便满足[形状求和所需的前提](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L124-L145)。乘回来时把分量价格改成 $p_c e^{\kappa_0|W(c)|/2}$，由 $W(c)\subset S(c)$ 可按[已留余量的气体参数](tilt.md#一次缩小气体的参数)使用指数 $\kappa_0/2$。连接项的上界仍从原项取得。固定截断 $J$ 时乘子有界，$\mathrm{Conv}$ 亦不变。

因此无标记配分的[单位格及气体估计](tilt.md#一次缩小气体的参数)给 (2) 在上述复盘内无零。最后固定有限环面，$J\to\infty$。原模型有全部线性指数矩，故 (2) 左侧在紧复盘一致收敛。零点定理给开盘内的极限仍无零，因为原点值为一。将所得半径减半即得 (1)。
