# 从球内有界标记到任意多只末环

**研究推导，待复核。** 用[零层上的正场](reference.md) $P_z$ 和驻定字母律 $p=p(z)$。用 $\Delta_z$ 表磁维数，$b$ 是计算报告倍率。要把[实际一端的展开](mixed.md)传给整张磁表，这里给出仅涉及 $p$ 的零次估计。特别是字母真实生成时的条件标记可以直接在最细层停止。

## 球面上的积

取互离球 $D_i=B(c_i,R_i)$，允许固定的外扩余量。第 $i$ 枚奇标记 $m_i$ 在球心所在的格位生成，格宽 $d_i\ll R_i$，其严格内支在 $B(c_i,C d_i)$ 中，中心可偏离球心 $O(d_i)$。记
$$
             U_i(R)= (R/d_i)^{\Delta_z}
                         E_{P_z}[m_i\mid\mathcal J_{i,R}] ,
$$
$\mathcal J_{i,R}$ 是相应真球面芽，先把标记的私有数积掉。对任意子集 $I$，有
$$
         \boxed{\qquad E_{P_z}\prod_{i\in I}|U_i(R_i)|^2
                                        \le C^{|I|} .\qquad}       \tag{1}
$$
常数不依赖所取球数。只用一份[固定倍率嵌套环的失配量](../analytic/portion.md)及[Markov 性](../tag/wall.md#任意固定分隔面)。

先有每只球在 $R\ge C_1 d_i$ 时的共同二阶上盖。由[实际奇谱隙](../leaf/actual.md#最低奇双层和两盒)，奇向量从 $C_1d_i$ 向外传播至少有 $\Delta_z$ 次幂。$C_1$ 使全支撑在内。反射二阶与球面芽普通二阶等距，起始模有界。

对每个球用[逐段的证明 (4)–(5)](../leaf/flag.md#一次缩球)。按固定倍率 $T$ 和固定空档 $G$ 缩球。在下一段可容纳时有
$$
      U_i(R)=T^{\Delta_z} E[U_i(R/T)\mid\mathcal J_{i,R}]
$$
及空档上的对应等式。每次 Jensen 后，未留失配量的一项将内面平方条件化到本环的固定有限报告，报告有正底，故只付 $C_T$。留下失配量的一项连同空档至多付 $(TG)^{2\Delta_z}$，以缩小后的 $U_i$ 继续。若 $R/(TG)<C_1d_i$，直接以 $(C_1 TG)^{2\Delta_z}\|m_i\|_\infty^2$ 停止。按各球留失配量的次数 $l_i$ 求和，
$$
 E\prod_{i\in I}|U_i(R_i)|^2
       \le C_{T,G}^{|I|}
                 \sum_{(l_i)}\big((TG)^{2\sup\Delta_z}T^{-M}\big)^{\sum l_i}.
$$
先给大 $M$ 再取 $T$，得 (1)。所有回溯在实际标记处已停止，不用对同一个点取无限多份高矩。

## 把末环预测换回球面

取[实际磁词的几何 (1)](../analytic/wordjet.md#定义及细化误差)，深度 $J$，$d_i=d=b^{-J}$，$b^{-J/3}\le r_i\le C$，总腿数 $n\le J$，$H=\lceil J^{K_0}\rceil$，$K_0>3$。记 $m_i$ 为离 $x_i$ 最近处标记，$Y_i$ 为[末环](../analytic/sensor.md#位置及未校准的读数)，
$$
    a_i=\big(p(m^1\,\tau_{\rho_i}m^1)\big)^{1/2},
       \qquad f_i=E_p[m_i\mid Y_i]/a_i .
$$
$\rho_i$ 是离 $r_i e_1/d$ 最近的整格向量。末环参数 $\kappa$ 可使所需固定外扩以后仍互离。在每只末环靠内留下真球面，球心为实际标记的位置，半径 $R_i\asymp r_i$，在内球和末环以及末环和其它位置之间保留固定比例余量。常数允许依赖 $b$。由[第一磁层的投影](../leaf/actual.md#最低奇双层和两盒)及真二点归一，存在共同正数 $\sigma$ 和 $l_z$，$0<c\le l_z\le C$，使
$$
        a_i=l_z (d/r_i)^{\Delta_z}(1+O((d/r_i)^\sigma)).
                                                                    \tag{2}
$$
具体地将每端标记在距离四分之一的球面上取代表。首项为 $l_z$ 乘 $d$ 单位磁点，余项由奇谱隙在该面付 $(d/r_i)^{\Delta_z+\sigma}$，两端用 Cauchy，位置取整在首项只付 $O(d/r_i)$ 相对误差。$l_z$ 由[近表球](../leaf/actual.md#同一个近表球)固定。

写 $V_i=E[m_i\mid\mathcal J_{i,R_i}]/a_i$。在 (1) 中对每枚只多一个常数因子，因而对每个子集有 $\|\prod_{i\in I} V_i\|_2\le C^n$。由 Markov 性 $f_i=E[V_i\mid Y_i]$。对 $g=1,2$，在含有球外其余位置的乘积中，将
$$
                E[V_i^g\mid Y_i]\quad\text{换回}\quad V_i^g
$$
所付的绝对误差最多为 $e^{C J^2-c H}$。这是[完整带上内外端可取真磁资料](../tag/wall.md#任意固定分隔面)的分隔，$V_i$ 是内端，其他位置均为外端，所用真实私有数不重叠。各因子的模只需用标记有界、(2) 及 $n\le J$。若所有端点的总跨度另付固定幂，该幂也在 $e^{C J^2}$ 内。

用 Jensen 及 $g=2$ 逐个换回，或直接在一阶用 $g=1$，分别得到
$$
 \boxed{\begin{aligned}
         \left\|\prod_{i\in I} f_i\right\|_{2,p}&\le C^n,\\
         \left|p\prod_i f_i-E_{P_z}\prod_i V_i\right|
                                        &\le e^{C J^2-c H}.
       \end{aligned}}                                               \tag{3}
$$
这里 $p\prod_i f_i$ 表所有末环的实际联合平均。末环位于不同层时，每处只需按自己的格宽取真场上的实际私有核，因为互离的胞树给定场后用独立的私有数。

## 还原普通磁矩

在同一球面上取真正 $x_i$ 处以 $r_i$ 为腿单位的磁点代表 $\Psi_i$。由 (2) 所用的谱及归一，
$$
              \|V_i-\Psi_i\|_2\le C (d/r_i)^\sigma\le C e^{-cJ}.
$$
移动标记中心至 $x_i$ 的费用可由反演后[磁点的二点内积核](../analytic/magnetickernel.md)直接计算。在单位球中，原点到 $v$ 的差的平方范数是 $(1-|v|^2)^{-2\Delta_z}-1$，这里 $|v|\le C d/r_i$。

其余位置每处可任取 $V_j$ 或 $\Psi_j$，乘积仍有 $C^n$ 的二阶上盖。对前者用 (1)，对后者用[多球磁点](../leaf/flag.md#固定厚度的嵌套版本)，两种球在同一份回溯中处理。后者的读数球可改成以 $x_j$ 为中心的更小球，其代表经球面条件平均给原球面代表，Jensen 及其它读数都在外部即可。未停止磁点的尾先固定球数，按该文逐球加深至 $N$，用单点高矩和剩余失配量的平方根使尾趋零。停止处费用同前。

逐处用 Cauchy，再用[真实磁读数的球面替换](../leaf/twin.md#两只球面上的内读数)，得
$$
             \left|p\prod_i f_i -
               \left\langle\prod_i r_i^{\Delta_z}\phi^{a_i'}(x_i)
                                  \right\rangle_{P_z}\right|
                              \le C^n e^{-cJ}.                     \tag{4}
$$
$a_i'$ 仅记颜色。球面替换可先以光滑小窗逐球作条件平均再取极限，固定 $n$ 时[各阶磁点矩](../leaf/legmoment.md)保证乘积收敛，增长 $n$ 的共同界已经单独估计。
