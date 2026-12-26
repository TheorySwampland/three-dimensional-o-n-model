# 一次局部质量导数的频带迹

**研究推导，待复核。** 固定[原处方](unique.md)，$r\downarrow0$，取物理质量平方增量 $c/r^2$，$c$ 取正实数。令
$$
  \alpha=e^2r,\qquad
  U_r(f)=(er^2)^{-1} T(f(\cdot/r)),\qquad
   R_r(h)=R(r^{-3/2}h(\cdot/r)).
$$
$R$ 是[物质互补场](../diagonal/matter.md#横向场)，故 $R_r(\operatorname{curl}b)=\sqrt\alpha K_r(b)$。这里的 $R_r$ 读测试 $h$，不同于直接在联络 $b$ 上归一后的物质流 $K_r$。在实向量 $L^2$ 空间上记对称算子
$$
 \begin{aligned}
    A_{r,c}[h]&=\alpha^{-1}\mathbb E_{r,c} R_r(h)^2,\\
    D_{r,c}(f)[h]&=(2\alpha)^{-1}
                \operatorname{Cov}_{r,c}(U_r(f),R_r(h)^2).
 \end{aligned}
$$
下标 $r,c$ 表 $c/r^2$ 处的真空；方括号表示二次型，配对用实极化。在该作用上增加重标表 $sf$ 即按 $e^{-sU_r(f)/2}$ 改权，故 $D_{r,c}(f)$ 是 $A$ 对局部增量导数的相反数。若 $f\ge0$ 则 $D_{r,c}(f)\succeq0$，由[逐站质量下物质流的比较](crossover.md#不同质量下的正核)微分即得。

## 结论

记 $\Lambda$ 为[布朗闭桥测度](loop.md)，$u$ 为时长。按[有质量窗口](crossover.md)定义以下极限算子，先在 $h=\operatorname{curl}b$ 上写作
$$
    A_c^*[h]=\int e^{-cu/2}\Phi_b^2\,d\Lambda,\qquad
    D_c^*(f)[h]=\tfrac12\int O_f e^{-cu/2}\Phi_b^2\,d\Lambda.
$$
对非横向测试，均定义为在其横向投影的取值。$A_c^*$ 的横向乘子为 $\Pi_{\sqrt c}(|p|^2)/|p|^2$，在 $c$ 的正紧段内有界；$|O_f|\le u\|f\|_\infty$，故 $D_c^*(f)$ 亦有界。这也给出对 $b$ 的任意 $\dot H^1$ 逼近的线积分均方定义。

令 $\chi$ 表 Fourier 乘子，符号为实、偶、光滑紧支函数，可以在零点非零。对任意非负光滑紧支 $f$ 和 $0<a<b<\infty$，
$$
 \boxed{\qquad
   \int_a^b\|\chi D_{r,c}(f)\chi-\chi D_c^*(f)\chi\|_{\mathfrak S_1}\,dc
                              \longrightarrow0 .
 \qquad}                                                           \tag{1}
$$
$\mathfrak S_1$ 是迹范数。可以在每个 $r$ 忽略压强不可微的可数个 $c$，无须给这些点的全轴导数选值。(1) 为对齐次参数积分的结论，未把迹范数收敛断言到每一个 $c$ 上。

## 有界性与弱收敛

由[留数和全动量比较](../convex/residue.md#结论)，$\|A_{r,c}\|\le C_a$ 对小 $r$ 和 $c\ge a$ 一致成立。任意逐站表不小于 $a/r^2$ 的改权律也有该界，由[径向序](limit.md#热场的全律)及物质流比较。取固定 $z>0$ 使 $2z\|f\|_\infty\le a/2$，则
$$
       \alpha^{-1}\mathbb E_{r,c}
                   R_r(h)^2 e^{\pm zU_r(f)}
                                  \le C_{a,b,f}\|h\|^2 .           \tag{2}
$$
确实左边是齐次真空的指数矩乘改权后 $A$ 的值。指数矩由[压强棋盘界](thermal.md#结论)和[大质量首项](asymptotic.md#结论)一致控制，重标乘在压强前的因子为 $r^3$。这给出 $D_{r,c}(f)$ 的统一算子界。取 $h=\operatorname{curl}b_0$、$b_0$ 光滑紧支，[共同回路的累积量](crossover.md#结论)给
$$
        D_{r,c}(f)[h]\longrightarrow D_c^*(f)[h] .
$$
由 (2) 扩至全部 $L^2$，可容许 $c$ 在正紧段内变化，因为任意趋于 $c_*$ 的序列仍给上述极限的 $c_*$ 值。特别，极限对每份固定的有限维压缩在算子范数下成立。

## 有限体积中的迹恒等式

令 $\sigma=\epsilon/r$，$n$ 为最细环面边长，$S=n\sigma$。以下用重标坐标边长 $S$，格步为 $\sigma$，键、面系数用计数内积。质量表为 $c/r^2$。用格上 $U_r(f)=\sigma^2\sum f_x(\rho_x^2-m_{N,0})$，其中 $f_x$ 取胞平均。任意面表 $j$ 先投影到恰当二形式，记投影 $P_{\rm f}$。解
$$
                      d u_j=g_N P_{\rm f} j
$$
并在[整数流表示](../diagonal/matter.md#有限格与极限)中定义 $R_{\rm lat}(j)=(I,u_j)$。整数流无散、零绕数，故解的选择无关。对三个有向面分量按 Hodge 星号作向量识别。对应 $A_{\rm lat},D_{\rm lat}(f)$ 用同一 $\alpha$ 及 $U_r$，$D_{\rm lat}(f)$ 非负。

以 $\chi_n$ 表对三个分量相同的格 Fourier 乘子，重标动量 $p\in 2\pi\mathbb Z^3/S$ 在基本胞内，符号为 $\chi(p)$。取 $\sigma$ 小到支撑内无折回，面心的平移相位不影响自伴乘子。有限体积中，
$$
  \int_a^b\operatorname{Tr}(\chi_n D_{\rm lat}(f)\chi_n)\,dc
       =\frac{\int f}{S^3}\operatorname{Tr}
              \big[\chi_n(A_{{\rm lat},a}-A_{{\rm lat},b})\chi_n\big].
                                                                    \tag{3}
$$
因为齐次律下左侧被积式平移不变且对 $f$ 线性，故将 $f$ 换为全环面平均。常量一的插入是 $-\partial_c A_{\rm lat}$，于是积分即得。这里 $f$ 先周期化，$S$ 大时其副本互离。允许加共同的微小齐次质量误差，求导时保持该误差固定。

## 有限体积的传递

写 $h_i$ 为 Fourier 变换 $\chi(p)e_i$ 的实 Schwartz 窗。按有限 Fourier 正交，
$$
        S^{-3}\operatorname{Tr}(\chi_n A_{\rm lat}\chi_n)
                      =\sum_{i=1}^3 A_{\rm lat}[h_{i,n}],
$$
其中 $h_{i,n}$ 是 $h_i$ 的周期化格采样乘 $\sigma^{3/2}$。实际上其单位范数 Fourier 基下的系数模为 $S^{-3/2}|\chi(p)|$。故 (3) 右边可在固定 $r$ 时按三个测试传到连续端点。

具体说明该传递。对任意频率光滑紧支的测试，将星号识别后在各面心周期采样并乘 $\sigma^{3/2}$。按[源变换](joint.md#两份联合律)，$R_{\rm lat}$ 的联合矩由 $P_{\rm f}$ 后的面测试和标量测试给出。格频域内投影是按格差分符号的横向投影。先送体积，去格距时该投影在非零动量处逐点趋 $P_T$，范数不超过一。可在原点外的环带逼近；原点小球对采样的二阶误差由相应频率平方和控制，三个常量模式的权亦随体积消失。故用[真面和热场的源界](thermal.md#结论)可传到相应连续读数。这一论证同时适用于 $D_{\rm lat}(f)$ 的任意有限个矩阵元。

取以上测试中可数的一组实正交基，可先取频域避开零的光滑紧支稠密集再作 Gram–Schmidt。对每份有限基组，取其周期采样，Gram 阵在所用极限中趋于单位阵，有限次正交化不改极限。对 $\chi_n D_{\rm lat}(f)\chi_n$ 取这一组的部分迹，以 (3) 上界。可沿一列共同体积和细层取极限，$c$ 的选择只在压强可微点使用。具体可在固定 $r$ 的区间上先按[共同抽取](thermal.md#逐点单调的联合源)对齐次正源及可数个测试取列，复源的局部一致界给混合矩收敛；也可在各层先送体积对该区间作同一选择。前两端点若有歧义则留下任一共同选出的周期端点。由非负性、Fatou 与部分迹递增，
$$
  \int_a^b\operatorname{Tr}(\chi D_{r,c}(f)\chi)\,dc
       \le \left(\int f\right)
                 \sum_i (A_{r,a}[h_i]-A_{r,b}[h_i]) .             \tag{4}
$$
右边对端点选择的细小差异只需在 $r\downarrow0$ 时消除。

## 自由极限饱和

连续的正算子有
$$
   \operatorname{Tr}(\chi D_c^*(f)\chi)
                 =\sum_i\int_{\mathbb R^3}D_c^*(f)[h_i(\cdot-x)]\,dx .
$$
这是把 $D_c^*(f)^{1/2}$ 的一组正交基系数平方，按 Parseval 求和，允许取值无穷。将 $D_c^*(f)$ 写成回路公式，按回路平移以及 Tonelli，积分 $x$ 将 $O_f$ 换成 $u\int f$。严格地，先对 $h_i$ 作非零频率环带截断，平移只改对应联络的根点。随后去截断，单窗在 $\int u e^{-cu/2}\Phi^2\,d\Lambda$ 下的连续性由 $u e^{-cu/2}\le C_a e^{-cu/4}$ 保证，故平移族也在上述整体平方和中收敛。于是
$$
   \int_a^b\operatorname{Tr}(\chi D_c^*(f)\chi)\,dc
             =\left(\int f\right)\sum_i(A_a^*[h_i]-A_b^*[h_i]).
$$
由[齐次方差的全频率极限](../convex/residue.md#结论)，这恰为 (4) 右侧的极限。故 (4) 左边收敛到同一值，既无正的尾迹损失，也不需对齐次二阶压力的存在作假设。

最后用正交基前 $l$ 个向量的投影 $P_l$，$Q_l=1-P_l$。每份有限压缩在积分后依迹范数收敛，故两份正算子的 $Q_l$ 尾迹在 $r\to0$ 的上极限后随 $l$ 递减至零。交叉块用
$\|P_l A Q_l\|_{\mathfrak S_1}\le
  (\operatorname{Tr}P_l A P_l)^{1/2}(\operatorname{Tr}Q_l A Q_l)^{1/2}$
及积分 Cauchy–Schwarz 即得 (1)。
