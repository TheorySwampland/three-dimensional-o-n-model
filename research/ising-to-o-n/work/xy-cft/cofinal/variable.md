# 允许两端磁维数同时改变的真实磁门变分

**条件定理，研究推导待复核。** 在[有序真时间式 (1)](ordered.md#圆柱径向隙)中允许 $P_i,Q_i$ 的磁维数变化，$d_m^\circ$ 采用[计入磁维数差的定义](../comparison/gate.md)。右侧仍为[分离二点单位的 $\mathcal V_P(A)$](../isolation/continuum.md#结论与输入)。$A$ 仍为维三普通实磁标量初级，内部不变，三点系数 $\lambda$ **可以非零**。每一实际磁场酉门仍用同一份圆柱数值窗。

## 减去一枚局部磁场

记 $I_\epsilon$ 为[参照磁腿的二点积分](../isolation/insertion.md#单磁腿附近)，$c_\epsilon$ 为[圆柱单侧减项](renormalized.md#两种截断)。取
$$
       d_A^{\rm cyl}=4\pi\lambda+
           \lim_{\epsilon\downarrow0}
                  [\,2c_\epsilon(e^{-\,\cdot})-\tfrac12 I_\epsilon\,].
                                                                    \tag{1}
$$
有有限极限。确实 $I_\epsilon=8\pi\lambda\log(1/\epsilon)+c_A+o(1)$，而
$$
       c_\epsilon(e^{-\,\cdot})=
                 4\pi\lambda\int_\epsilon^\infty
                           \frac{e^{-3t/2}}{1-e^{-2t}}\,dt
            =2\pi\lambda\log(1/\epsilon)+O(1)
$$
且余项有极限，由在零点减去 $1/(2t)$ 即得。

对任一实磁窗 $F$，令 $\dot F_{\chi,\epsilon}$ 为[局部真时间修正 (1)](retarded.md#公式)用实偶窗 $\rho_\epsilon$ 作时间正则所得的算子，尚未送极限。取
$$
   \boxed{\quad
       \dot F^{\,\rm ren}_\chi
          =\lim_{\epsilon\downarrow0}\left[
               \dot F_{\chi,\epsilon}
                 -2c_\epsilon(\widehat\rho)F\right]+d_A^{\rm cyl}F .
            \quad}                                                  \tag{2}
$$
则[实时间磁词和全部固定酉门的变分 (2)](retarded.md#公式)仍成立，用相同的 $v_\chi$，单窗改取 (2)。该文图阶 (4)、每槽费用 (5)、局部性和补片一次不变也仍成立。若使用[依位置收窄的时窗](../membrane/switch.md#时间核与局部交换子)，核差给出的变化与本页减项无关，故该文 (1)–(6) 保留。

## 欧氏隙的两种切法

由磁二点在两种固定距离的比值，或其互离窗版本，
$$
           \lim_i\frac{\Delta(Q_i)-\Delta(P_i)}{b_i}
                          =-4\pi\lambda ,
$$
参见[磁二点的变分 (3)](../isolation/insertion.md#单磁腿附近)。用窗时可将两份窗整体按任一非一倍率缩放，保留测试质量，二点值之比精确为该倍率的 $-2\Delta$ 次幂。

在严格正实隙上取 $r_1>\cdots>r_k$，点为 $x_j=r_j n_j$。写 $S$ 为[圆柱中的普通期望](renormalized.md#两种截断)，即欧氏值乘 $\prod r_j^\Delta$。把欧氏插入积分依 $|z-x_j|>\epsilon$ 切掉小球，先乘固定的圆柱权，所得值记为 $T^{\rm ball}_\epsilon$。则
$$
  \begin{aligned}
     \lim_i\frac{S_{Q_i}-S_{P_i}}{b_i}
       &=\lim_{\epsilon\downarrow0}
            [T^{\rm ball}_\epsilon-\tfrac{k}2 I_\epsilon S]
                       -4\pi\lambda\sum_j(\log r_j)S ,\\
     T^{\rm ball}_\epsilon-T^{\rm gap}_\epsilon
       &=4\pi\lambda\sum_j(1+\log r_j)S+o(1).
  \end{aligned}                                                       \tag{3}
$$
首式只须按正隙中的互离小窗作测试，随后用[正隙解析性](ordered.md#欧氏实隙上的识别)。若磁腿上的圆柱权也在测试中，先在两端都用极限的权，最后由共同单腿权导数及磁矩连续性补回首式最后一项。

证明第二式。在每个 $x_j$ 旁只须比较
$\lambda S |z-x_j|^{-3}\,d^3 z$ 的两种截断。余核为 $O(|z-x_j|^{-3+\eta})$，由[扣除最低磁层](../isolation/insertion.md#单磁腿附近)即得，故绝对可积。在无穷远按反演取得可积上盖。

取局部圆柱正交坐标 $y=(u,\vartheta)$，其中 $u=\log(|z|/r_j)$，$\vartheta$ 为 $n_j$ 的球面正规坐标。则
$|z-x_j|=r_j|y|(1+O(|y|))$，
$|z-x_j|^{-3}d^3z=(|y|^{-3}+O(|y|^{-2}))d^3y$。两种截断可分别用 $|y|>\epsilon/r_j$ 及 $|u|>\epsilon$，第一种仅在相对厚度 $O(\epsilon)$ 的薄层中有变动。沿射线 $\omega\in S^2$ 比较径向积分，其极限差为 $\log r_j-\log|\omega_0|$，有固定常数加 $|\log|\omega_0||$ 的可积上盖。球面积分为 $4\pi(1+\log r_j)$，即得 (3)。

所以，全部 $\log r_j$ 项抵消，以[两种截断的等同 (1)–(2)](renormalized.md#两种截断)得到真实割线极限
$$
                      T^\circ(z)+k d_A^{\rm cyl} S(z).             \tag{4}
$$
如[有序真时间上的证明](ordered.md#两场差商到实时间边界)，在各正实隙延拓后有同一边值。左侧传递所用的 $U$、$D$ 和磁点比较，均已按[磁维数可变的定义](../comparison/gate.md#逐带估计)计费，故不需原来的共同维数。

## 一枚校正磁场的图界

在[单窗修正的分带计算 (3)](retarded.md#单窗的图阶与局域性)上看 (2)。固定外带 $P_E$，内部带 $M>16(1+E)$。含 $\widehat\chi$ 的部分仍以任意逆幂下降，$E$ 以下及可比带按原粗界估计，至多多付 $O(1+\log(2+E))$ 的首项减量。只需核对内带很高而 $\widehat\rho$ 尚未衰减时，不含 $\widehat\chi$ 的两项。

当 $V$ 在左时，能量 $x\le E$，$y\asymp M$。内相位抵消后，乘子为
$\widehat\rho(\epsilon(y-x))/(y-x)$。
当 $V$ 在右时，$x\asymp M$，$y\le E$，交换两个符号并考虑交换子本身的负号，乘子为
$\widehat\rho(\epsilon(x-y))/(x-y)$。故两项均有正号。将各乘子改为只在高带能量 $u$ 上的
$\widehat\rho(\epsilon u)/u$，如[分带减项](renormalized.md#分带减项)只多收 $O((1+E)^a/M)$，$a$ 固定。各项再依[中间带的首项 (1)](resonance.md#结论)减去 $c_{\epsilon,M}(\widehat\rho)$ 倍的原磁点，剩余带得 $M^{-\gamma}$ 下降。

对两时间的共同平移求导，所得 $\chi$ 导数的积分为零，不带发散项，只有 $f$ 的各次导数需相同的局部减法。因此[共同域及图收敛的证明](retarded.md#单窗的图阶与局域性)仍照用。局部减项本身在原双锥内，亦不改变支撑结论。实时间换核的式子中减项完全相消。

最后在 $\epsilon$ 正时用[每个内部隙的时间积分](retarded.md#每个内部隙只剩一条时间积分)。每一个磁窗作 (2) 的减法，整个 $k$ 点词恰多出
$k[d_A^{\rm cyl}-2c_\epsilon(\widehat\rho)] S$，而共同初态的极限不变。因此由 (4) 和 (2) 的图收敛，得到全部有序磁窗词的真实变化。再按[门的整展开](series.md)进入含任意辅助矩阵的固定试验。
