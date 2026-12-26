# 平方和可任意发散时的相反势

**研究推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。使用[一层替换](replacement.md)的磁单位、相对亏损 $D=D_R$、当前单色协方差 $G_R$，取
$$
      D_R\to0,\qquad
            X_s/X_R\lesssim(s/R)^{29/20}\qquad (1\le s\le R).
                                                                    \tag{1}
$$
允许局部 $G_R^2$ 质量无界。取子列有普通二点极限 $G$ 和按 $D_R$ 除的正交色四阶亏损极限 $\mathcal A$。后者只须作局部有限测度弱收敛，因[大窗比较](../virial/four.md#不同方向可以各自付费)和单腿平移，质量局部有界，且各个单位置边缘在紧区上有有界密度。

## 结论

有绝对常数 $c>0$。固定非负连续紧支势 $w$，$|t|\|\sqrt w G\sqrt w\|<c$，非负光滑紧支磁窗 $f,g,a,b$。写
$$
 Q_R(w)=\int w(i)X_i X'_i\,di,\qquad
       O=\psi_1(f)\psi_2(g)\psi_3(a)\psi_4(b)
$$
用两副本[折叠坐标](cross.md#两个重叠可单独读取)。则
$$
 \boxed{\quad
   \lim_R \frac{2\mathbb E[O e^{t Q_R(w)}]}{D_R\mathbb E e^{t Q_R(w)}}
      =\mathcal A\big((1-twG)^{-1}f,(1+twG)^{-1}g;a,b\big)
      \ge0 .
             \quad}                                                 \tag{2}
$$
换言之，不计阶数和两层共有的真空短对，替换一份真实场为高斯造成的两个非负误差均为 $o(D_R)$，见下节 (3)。仅要求相反势时，用同符号 $w$ 和小的统一算子半径即可。这里尚未得到一个不受限的共用正质量。

由[小窗的一根腿](opposite.md#小窗的一根腿)的原证明，直接取得该文 (2)–(4)，特别对球或立方体内的概率窗 $p_r$，密度至多 $C r^{-3}$，
$$
    \mathcal A(p_r,p_r;p_r,p_r)\lesssim
         \left(\frac1{|B_r|}\int_{B_r}G\right)^3 .
$$
说明这一应用不需要平方可积。先取连续窗，由 $G$ 局部一范数可用几何级数在 $w=c'p/\sup_{\operatorname{supp}p}Gp$ 的支撑上作同样的一致范数比较，$c'$ 取小于 (2) 的半径。再用单位置边缘的有界密度作逼近。该文的其余步骤只用正性、平移与两对 Cauchy。每一森林合并边的费用至多为 $C r^{29/20}$。这是极限亏损的界，对 $D_R$ 取极限后才令 $r\to0$。

## 两份误差

以下估计在格点进行，简记 $G=G_R$，$k=t^2 w G w$，$Z_k=\det(1-G k)^{-1/2}$。暂取 $t\ge0$。由[一层替换](replacement.md#两组非负级数)，只须证明
$$
             B_++B_-\lesssim D^{1+\epsilon} Z_k
                           \quad\text{有某个 }\epsilon>0.           \tag{3}
$$
因为混合与真实配分均为 $(1+o(1))Z_k$，见[单轴重叠](matching.md#结论)，而混合读数已由[换层后的精确值](replacement.md#换层后的精确一阶值)求出。负的 $t$ 将第二层水平自旋变号，交换 $f,g$ 即可。最后 (2) 的符号由真实折叠正性给出。若需对一般连续窗使用 (2) 的非负性，可先在 $L^\infty$ 上逼近磁窗；逆算子保持连续窗，因 $G$ 局部可积，卷积在有界连续窗上紧，非零核方向由二范数算子半径排除。

取[有序簇](ordered.md)的 $\xi=\xi^+$ 和 $A_{ij}$，$H=G(a,b)$，则 $0\le A_{ij}\le H C_\xi(i,j)$。记
$$
        A(v)=\iint v(i,j) A_{ij}\,di\,dj,
               \qquad m(i,j)=\mathbb E A_{ij}=L_{ab}(i,j).
$$
有
$$
 \begin{aligned}
   &\mathbb E A(1)\lesssim D,\qquad
     \mathbb E A(G)\lesssim D^{2/3},\qquad
               \|m\|_{L^{5/2}(di\,dj)}\lesssim D^{0.66},\\
   &\|A(1)\|_2+\|A(G)\|_2\lesssim1.                                  \tag{4}
 \end{aligned}
$$
第一项只用大窗比较。后两项一阶界用[小格胞平均及插值 (5)](replacement.md#二次项)；确实在半径 $r=|i-j|+1/R$ 上，平均付 $D^{2/3}r^{-2\rho/3}$，乘 $G$ 后仍可和。插值参数取 $1/100$，逐点付 $C D^{0.66}r^{-1.05}$，$\rho=31/20$。最后一行由[有序增量的中心化 (3)–(4)](ordered.md#另一种二次探针)，因为 $\mathbb E[Y_aY_b\mid r]$ 的二范数由宽窗 Wick 一致上控。

固定 $p=4096$。所有用到的高斯范数和[近腿截断](trim.md)只要求有限个预定阶数，故 (2) 的 $c$ 可取得与所选窗和 (1) 的常数无关。设 $P(X)$ 为至多两枚宽窗乘积，允许空积。取任一至多两枚宽窗的标号表 $F$，置
$$
       T_F=Z_k^{-1}\mathbb E_s[P(X)\Phi_{\Delta_F}(twX)]
$$
其中 $\mathbb E_s$ 条件于 $\xi$ 只平均水平簇符号。有
$$
                            \|T_F\|_p\lesssim D^{17/50}.              \tag{5}
$$
确实对符号 Jensen 后所得 $p$ 次幂有非负系数，按水平 Wick 把 $X$ 换为协方差 $G$ 的高斯，再用 Hölder 及[高斯输入 (2)](chaos.md#结论)即可。

每个 $B_\pm$ 项是 $[L_{ab;F_1},\Delta_{F_2}]_t$，其中 $F_1,F_2$ 分配两枚宽窗 $f,g$。按[标记两枚标号 (1)、(5)](ordered.md#按重叠次数求和)，被标记的两枚位置 $i,j$ 可以是两枚外腿、一内一外或两枚内腿。留下的第一层外腿组成 $P(X)$。除以 $Z_k$，将 $t,w$ 和外位置的密度放大到常数。

* 标记两枚外腿时，费用至多 $C\mathbb E[A(1)T_{F_2}]$。
* 标记两枚内腿时，写 $\Delta_{ij,F_2}=G_{ij}\Delta_{F_2}+(U_{ij})_{F_2}$。首项费用至多 $C\mathbb E[A(G)T_{F_2}]$。
* 一内一外时，第二层表为 $\Delta_{i,F_2}$，$F_2$ 至多一枚。

前两种列出的 $T_{F_2}$ 项由 (4) 在 $L^1,L^2$ 间插值再用 (5)，付
$$
      C D^{(2/3)(1-2/p)+17/50}=O(D^{1+\epsilon}).
$$
因此所有余项均只需证明
$$
                 \mathbb E\iint A_{ij}\Psi_{ij}\,di\,dj
                            \lesssim D^{1+\epsilon},                 \tag{6}
$$
其中 $\Psi$ 恰为[标记簇内的近腿](trim.md)的两类读数。该页及上述所有簇不等式可先在充分大的有限自由盒中使用，每个固定 $R$ 取自由极限。等价地，可在有限读数的共同支撑上取振幅和簇划分及有序耦合的极限，保留所需的条件符号矩和禁配界。

## 例外体积与簇截断

令 $E$ 为 $N_{4p}(V_{ij})>D^{1/250}$ 的位置对集。由[高斯输入 (3)](chaos.md#结论)，
$$
          |E|\lesssim D^{0.692},\qquad
          \mathbb E A(\mathbf1_E)
                      \lesssim D^{0.66+(3/5)0.692}.
$$
第二项用 (4) 的 $5/2$ 范数，指数超过 $1.07$。$A(\mathbf1_E)$ 的二范数一致有界。用 $\sup\Psi$ 的 $p$ 范数和插值可见，该区域对 (6) 已经足够小。

取 $\delta=D^{1/10}$。它最终至少一格，因同窗负四阶累积量只保留四个标号全同的项即给 $D\gtrsim R^{-9}$。在 (6) 的余下区域把 $\Psi$ 换成 $\Psi^-$。由[删腿之差 (1)](trim.md#结论)及 (4)，误差至多为
$C D^{1-2/p}\delta^{1/2}$。最后对 $A_{ij}\,di\,dj$ 连同环境概率用 Hölder，按[近区禁配 (2)](trim.md#结论)有
$$
 \begin{aligned}
    \mathbb E\iint_{E^c} A_{ij}\Psi^-_{ij}\,di\,dj
       &\lesssim D^{1-1/p}
         \left(\iint_{E^c}\mathbb E[C_\xi(i,j)(\Psi^-_{ij})^p]
                                                      \,di\,dj\right)^{1/p}\\
       &\lesssim D^{1-1/p}
                     \left(\delta^{-2\rho}D^{(p-2)/250}\right)^{1/p}.
 \end{aligned}
$$
指数严格超过一。合用全部估计得 (6)、(3)，可统一取 $\epsilon=1/1000$。因此在 $G_R$ 的平方和无界时，线性同符号重叠仍给出真实的四阶一阶式 (2)。
