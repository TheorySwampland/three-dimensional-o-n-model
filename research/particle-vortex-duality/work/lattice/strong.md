# 不同小盒中的实时间点单极强交换

**研究定理，推导待复核。** 采用[场词平方的提升](core.md#结论)及其所有输入。特别在普通 GG 有隙配平点，使用[中性点词真空等式 (2)](../radial/rotation.md#结论)。本页不要求点单极涂抹本质自伴，也不要求形式伴随在共同域上的闭包等于整个 Hilbert 伴随。

## 结论

取两个相反的楔 $W,W'$，各自内部任意紧支的实时间场词 $B,C$，各具确定净磁荷，可为任意整数。时间 Gevrey 阶 $1<\beta<2$，允许固定空间点。写 $\bar B,\bar C$ 为在[共同实时间域](real.md#共同的实时间测试域)上的闭包。则两者强交换，即它们各自的极部分和模长谱投影生成的两个 von Neumann 代数交换。

因此任意两个严格类空分离的直立双锥内，可同时加入所有实时间涂抹的点单极闭包生成元，所得局部代数仍交换。双锥可以任意小，特别可以包含一列同时间、空间互离的小盒。若换成支撑没有统一相反楔的一般非凸区域，本页不从分片后的强交换直接认同无界和的闭包。

令 $\mathfrak F(D)$ 是双锥中上述有界生成元与热场、磁流实酉群生成的代数。则[局部酉换荷](../bound/unitary.md#结论)也可以在任意两只这样的双锥中同时取，并彼此强交换。对一个局部算子作充分小平移后，只要仍在同侧，就有相同的交换关系。

## 先把一侧变成有界算子

令 $S=(1+\bar B^*\bar B)^{1/2}$，$Z=\bar B S^{-1}$。按[短区间正则化 (8)–(9)](core.md#用短时间区间取得反向包含)，存在 $\widehat R_{n,\epsilon}\in\mathfrak A(W)$，满足
$$
 \begin{aligned}
     &\widehat R_{n,\epsilon}\mathcal E\subset\mathcal E,\qquad
            S\widehat R_{n,\epsilon}\in B(\mathcal H),\\
     &\lim_{n\to\infty}\lim_{\epsilon\downarrow0}
                   S\widehat R_{n,\epsilon}=1\qquad\text{强}.
 \end{aligned}
$$
因此 $Z_{n,\epsilon}=\bar B\widehat R_{n,\epsilon}=Z S\widehat R_{n,\epsilon}$ 有界且在这一次序强趋于 $Z$。无需对两参数的全部选择给同一范数界。

对 $u\in\mathcal E$，有
$$
       \bar C Z_{n,\epsilon}u=
                         Z_{n,\epsilon} C u .
$$
确实 $\widehat R_{n,\epsilon}$ 在 $W$ 的线性场酉代数中，由[类空交换](spacelike.md#结论)与图投影知它保持 $\operatorname{Dom}\bar C$ 并在其上交换。再用 $B,C$ 在共同域上的交换，全部乘积在该域内成立。按上述顺序取强极限，利用 $\bar C$ 的闭性，再从图核心逼近可得
$$
                     Z\bar C\subset \bar C Z .                       \tag{1}
$$
同样可将 $C$ 换成 $C^\natural$，也可将这些场词沿时间平移任意小量至仍严格在 $W'$ 中。

## 在平移后取伴随

要证明的是 $Z^*\bar C\subset\bar C Z^*$。令 $C(s)=U(s)CU(-s)$，$A_s=\overline{C(s)^\natural}$。将 (1) 用于 $C(s)^\natural$ 后取伴随，得到
$$
             Z^* A_s^*\subset A_s^* Z^* .
$$
这是因为 $Z^* A_s^*\subset (A_s Z)^*\subset (Z A_s)^*=A_s^* Z^*$。所以对 $v\in\mathcal E$，向量 $w=Z^*v$ 满足
$$
           w\in\operatorname{Dom}A_s^*,\qquad
                    A_s^*w=Z^* C(s)v
                          \quad (|s|<a).
$$
其中 $a>0$ 仅需保证支撑，右边随 $s$ 连续。至此还不能把左端直接当作 $\bar C(s)w$。

仍取支在 $|s|<\epsilon<a$ 的 Gevrey 近似单位 $\phi_\epsilon$。有
$$
   w_\epsilon=\int\phi_\epsilon(s)U(s)w\,ds\in\mathcal E,\qquad
   C w_\epsilon=\int\phi_\epsilon(s)U(s)Z^* C(-s)v\,ds .            \tag{2}
$$
首式只用时间 Fourier 衰减。为证第二式，与任意 $u\in\mathcal E$ 配对，内积取第二变量线性。左边是
$$
   \int\phi_\epsilon(s)(U(-s) C^\natural u,w)\,ds
            =\int\phi_\epsilon(s)(U(-s)u,A_{-s}^*w)\,ds ,
$$
即右边。故送 $\epsilon\downarrow0$，由 $\bar C$ 的闭性，$Z^*v\in\operatorname{Dom}\bar C$ 且 $\bar C Z^*v=Z^*Cv$。

最后按核心逼近得
$$
                      Z^*\bar C\subset\bar C Z^*.                   \tag{3}
$$
由 (1)、(3)，$\bar C$ 的闭图约化 $Z\oplus Z$。图投影的各分块因而与 $Z,Z^*$ 交换。左上块是 $(1+\bar C^*\bar C)^{-1}$，左下块是 $\bar C(1+\bar C^*\bar C)^{-1}$，后者的极部分就是 $\bar C$ 的极部分。这两个块及其伴随生成了 $\bar C$ 的全部所需有界算子。另一方面，$Z$ 的极部分就是 $\bar B$ 的极部分，而 $1-Z^*Z=(1+\bar B^*\bar B)^{-1}$。所以结论成立。

两只严格类空分离的直立双锥可以放入一对相反楔，取空间中心连线为法向即可，见[对偶网的几何](wedge.md#对偶网)。线性酉群本已与相反侧各闭算子的图投影交换。由此也有两份 $\mathfrak F$ 的交换。

若两个场词最初按不同允许的 $\alpha$ 取闭包，可改在较小的共同测试阶余量上操作。确切地，取小于两个 $1/\beta$ 的同一 $\alpha>1/2$。闭包不依赖允许的域参数，因为全部有限能带向量都属于这些域，且能量截断在各自域拓扑收敛，是同一个图核心。
