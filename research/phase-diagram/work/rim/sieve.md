# 逐点精度按幂下降时仍须看见删链

**研究推导，待复核。** 接[球内报告分部](ball.md)和[自适应补读](gate.md)。用原单元[中段弱报告 (1)、(2)、(9)](../../../ising-to-o-n/work/longitudinal-zero/score.md)和[相隔报告的平方预算](../../../ising-to-o-n/work/non-gaussianity/speed/curvature.md#更弱精度的厚壳)。这里既不要求高斯极限，也不使用临界 XY 的加速穿越。一次只读真实有场柱上宽为 $O(n^\delta\log n)$ 的带，逐点实分量精度为 $n^{-\delta}$。少一轴以后的补读位置数可从对数提高到幂次。

## 实验

仍在[同一张有限柱](side.md#实际柱与强场的截断)，$N\ge5$，$m_*(\beta)=0$，假设固定中心有平移异常。保留该页的 $h=w+L+R$、$\Gamma$、$\theta$、$T,Y$。取 $0<\delta<2\theta$，记
$$
         \lambda=n^{-\delta},\qquad
                m=\left\lceil C_0\lambda^{-1}\log n\right\rceil .
$$
在中间三分之一内任一给定的正比例子带，从左至右连续放 $M\asymp n/m$ 个互不重叠、带宽相同为 $m$ 的整层带 $D_j$，留出整数端点的余量。取 $j$ 均匀、$d\log q$ 在 $[\lambda,2\lambda]$ 上均匀、$i$ 在 $D_j$ 中均匀。只在 $D_j$ 给一份真实报告
$$
                          O=\sqrt q\,s_{D_j}+\xi
$$
其中 $\xi$ 为独立标准实高斯。合称普通律 $P$，$j,q,i$ 均为已知资料。

以下先取 $\ell=L$，右端 $F_R=(g_R h)\cdot Y$，$g_R$ 在右端及延伸为一，在靠右四分之一内线性降到零。取
$$
   Q_{j,q}(O)=\mathbb E[F_R\mid O],\qquad g=\partial_{O_i^Y} Q_{j,q}.
$$
用[球内测度 (1)](ball.md#球内的正测度)，将 $\nu_i^\ell$ 的削弱自旋送入同样的白报告，所得未归一律相对于普通报告的密度记作 $B$，这里不含 $\sqrt q$。则对固定充分大的 $C_0$，
$$
 \boxed{\qquad
 \begin{aligned}
       P B &\lesssim n^{-2\theta}\log^{2\theta}(2n),\\
       P g^2 &\lesssim n^{-2},\\
       P (B g_+) &\gtrsim n^{-1-\delta/2}/\log^2(2n),\\
       P B^2 &\gtrsim n^{-\delta}/\log^4(2n).
 \end{aligned}
       \qquad}                                                       \tag{1}
$$
$\ell=R$ 改从右向左数带，用对应 $F_L$，结论一样。末行即使只看 $q=\lambda$ 的两倍这个确定精度也成立，因为降精度时的条件期望不增二阶矩。最后一行是对总质量小的未归一似然的限制。相对于第一行，它要求至少 $n^{2\theta-\delta-o(1)}$ 的增益。

## 整排带的预测预算

在任一带上以 $\lambda$ 至 $2\lambda$ 的精度测量后，对带两侧分别记一切自旋为 $S_-,S_+$，有
$$
                I(S_-;S_+\mid O)\le n^{-20}.                         \tag{2}
$$
这是[带噪开路的互信息界](../../../ising-to-o-n/work/continuity/noisy-path.md#两个点的条件密度)在同轴场的版本。具体地，按两端点逐个加入条件时，实际报告产生的标记核在其余系统中满足[同轴实场下的消元](../../../ising-to-o-n/work/longitudinal-zero/score.md#标记路)。另已给定的真点将相邻作用改成外场。对它们按真值平均时，单路正积分重组为原系统避开这些点的部分，因路上没有削弱这些点，其测度与未削弱实际自旋完全相同。混合导数的逐对比较只改给定两点造成的有界邻场，原同轴场在分子分母都保留，故常数不变。于是每对用 $C n^c e^{-c' m q}$ 足够，所有点对数至多 $O(n^6)$。取 $C_0$ 大即得 (2)。这里的互信息只用于实际后验，没有把未归一的 $B$ 当作衰减的标记核。

对每个 $j$ 写 $I_j(q)=\mathbb E Q_{j,q}^2$。由[截断端场的角速度](../oneaxis/angular.md#固定表的证明)，在中段任一真实分隔层对 $F_R$ 的预测平方均值至多 $C n$，因 $F_R$ 的场权已含该截断内的小场。对任一 $j$ 先给其右侧一张分隔层，再按条件生成 $O$，即得 $I_j(q)\le C n$。又有
$$
       I_{j-1}(2\lambda)\le I_j(\lambda)+O(n^{-6}) \qquad (j>1).
$$
事实上给出 $S_-$ 和第 $j$ 份报告即可再独立生成第 $j-1$ 份。用数据处理和全方差，增加 $S_-$ 相对于第 $j$ 份报告能多出的预测平方均值至多 $2\|F_R\|_\infty^2 n^{-20}$，由条件 Pinsker 即可，$\|F_R\|_\infty=O(n^2)$。因此
$$
  \sum_{j=1}^M\int_\lambda^{2\lambda}
                      \mathbb E|\nabla Q_{j,q}|^2\,\frac{dq}q
        =\sum_{j=1}^M\big(I_j(2\lambda)-I_j(\lambda)\big)
        \le C n.                                                     \tag{3}
$$
等式是[精度微分 (9)](../../../ising-to-o-n/work/longitudinal-zero/score.md#信噪比的变化)，所预测的 $F_R$ 对固定图有界。按 $j$ 和 $i$ 平均便是 (1) 第二行。若只对一条带用 $I_j\le C n$，则少了上式的伸缩求和。

第一行直接用 $\mathbb E B=(K\ell)_i$ 及全柱磁化。每份报告由 (2)，
$$
   \mathbb E[(\ell\cdot Y)Q_{j,q}]
          \ge \mathbb E[(\ell\cdot Y) F_R]-O(n^{-6})
          \ge \Gamma-O(n^{-6}) .
$$
在 (1) 第三行的估计里只用这个正下界。按[削弱报告分部 (4)](ball.md#线性报告)，首式左边是
$\sqrt q\sum_{i\in D_j}\mathbb E[B\,\partial_{O_i^Y}Q_{j,q}]$。除以 $\sqrt q\,|D_j|\lesssim n^{2+\delta/2}\log n$，对整批平均，再把导数改成正部即得。最后一行由 Cauchy。

## 重新给出至多幂次多个位置

取 $0<\eta<2\theta-\delta$。仍按[自适应补读](gate.md#逐个标出的切口)，给定 $j,q,i$ 先选单位轴 $a$，$a\cdot T\ge c_*>0$，读取整带所有报告在 $a^\perp$ 的投影，在其余一轴按任意自适应次序再读互相正交的实单位方向 $v_k$，到
$$
                 \sum_k\|v_k\|_1^2\le c_\eta n^\delta\log n
$$
为止。允许独立随机化。记全部已知为 $\mathcal D$。则当 $c_\eta$ 充分小时，$dR=B g_+\,dP/P(Bg_+)$ 满足
$$
 \boxed{\qquad
   R\left\{\frac{B}{P[B\mid\mathcal D]}>n^\eta\right\}\longrightarrow1,
        \qquad
     E_{R_{\mathcal D}}D(R(\cdot\mid\mathcal D)\Vert
                      P(\cdot\mid\mathcal D))\ge(\eta-o(1))\log n .
        \qquad}                                                      \tag{4}
$$
确实[正交投影后的支配 (5)](ball.md#线性报告)对这里的 $B$ 仍有上界 $c_*^{-1}$，因 $B$ 不含 $\sqrt q$。在[自适应的密度估计 (2)](gate.md#逐个标出的切口)中每次读数的信号均值上界现在是 $\sqrt q\,\|v_k\|_1$，故 $P[(P[B\mid\mathcal D])^2]\le C n^{C c_\eta}P B$。删去 (4) 的事件后的 $R$ 质量至多
$$
       C n^{(\eta+\delta)/2-\theta+C c_\eta}
                                   \log^{2+\theta}(2n)=o(1).
$$
用普通条件律的 Markov 界即证 (4)。特别给出互补投影之后，连同一根垂直于截面的完整细柱上的剩余读数也可以补齐到 $c_\eta n^\delta\log n$ 个位置。这里还不能把补读费用提高到整道分隔层的面积级。
