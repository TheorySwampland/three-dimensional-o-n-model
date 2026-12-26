# 多个尺度的横向磁窗交矩同时偏小的概率

研究推导，待复核。三维最近邻，固定有限 $N\ge2$，固定有序点 $\beta$。$\nu$ 是磁化 $mT$ 的零场纯态，$Y$ 是单位横轴。记 $Q_r(x)=x+[-r,r]^3\cap\mathbb Z^3$。选定整数 $d\ge1$ 和 $\alpha\in(0,1)$。对每个充分大的 $R$，取 $n$ 个互不相同的二次幂
$$
                   R^\alpha\le l_j\le R,\qquad 1\le j\le n .
$$
各取一对确定格点 $x_j,y_j$，$|x_j-y_j|_\infty\le l_j$，位置可以随 $R$ 变化。令
$$
            X_j=l_j^{-5/2}\sum_{Q_{2^{-d}l_j}(x_j)}Y_i,\qquad
            X'_j=l_j^{-5/2}\sum_{Q_{2^{-d}l_j}(y_j)}Y_i,\qquad
            B=\sum_{j=1}^n X_j X'_j .
$$

## 结论

存在 $t,c>0$，对所有上述选择有
$$
             \boxed{\quad \nu e^{-tB}\le C e^{-cn}.\quad}          \tag{1}
$$
因此对任一子信息 $\mathcal F$，包括依赖于 $R$ 的子信息，
$$
                  \Pr_\nu\left\{\sum_{j=1}^n
                       \nu(X_j X'_j\mid\mathcal F)\le c_1 n\right\}
                          \le C e^{-c_2 n}                         \tag{2}
$$
其中 $c_1,c_2>0$，由条件 Jensen 直接得到。没有要求这些盒互不相交，位置序列也不要求沿单一直线。定性有限窗的高斯收敛本身不能把窗的数目增至 $\log R$。

## 线性窗的估计

记 $\mathbf X=(X_j,X'_j)_{j=1}^n$，$K=\nu(\mathbf X\mathbf X^{\mathsf T})$。一方面由[横向高斯极限](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md#结论)有
$$
                  \nu X_j X'_j\ge c_0>0 .
$$
确实相对位移除以 $l_j$ 后在紧盒内，极限核为 $A/(4\pi |x-y|)$，$A>0$，两个定边长盒间的积分有统一正下界。可任取收敛的相对位移子列。指示函数的平移及逼近误差用[遍历态的高斯支配](../../../ising-to-o-n/work/continuity/ergodic.md)控制。该支配还给出
$$
                \nu e^{w\cdot\mathbf X}\le e^{C|w|^2}
                             \qquad(w\in\mathbb R^{2n}).             \tag{3}
$$
事实上两个不同尺度 $l\le L$ 的窗在格点 Green 型中的绝对交项至多 $C\sqrt{l/L}$。对小窗内的每个点，按 $C/(1+|x-y|)$ 求和到大窗，代价至多 $CL^2$，再用归一化即可。二次幂上各行的绝对和有界。因此 $\|K\|\le C$，且 (3) 的常数不随 $n$ 变化。

## 加入局部小正场

写 $\epsilon=R^{-\alpha/8}$，把 $2n$ 个盒按其各自尺度记为 $(D_a,l_a)$，令
$$
            A_R=\epsilon\sum_{a=1}^{2n} l_a^{-2}
                                     \sum_{i\in D_a}(T_i-m),
               \qquad W=\frac{e^{A_R}}{\nu e^{A_R}} .
$$
由[纵向磁窗的任意阶矩 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#结论)和[纵向正指数矩 (1)](../../../ising-to-o-n/work/continuity/massless-square.md#结论)，有
$$
   \|A_R\|_4\le C n\epsilon,\qquad
           \nu e^{4A_R}\le C,\qquad \|W-1\|_2\le C n\epsilon .        \tag{4}
$$
第二式用 Hölder 分到各窗，因为 $n\epsilon\to0$。第三式用 $|e^x-1|\le |x|(1+e^x)$ 及 $\nu e^{A_R}\ge1$。只需正向指数矩。

考察 $\nu(W e^{z\cdot\mathbf X})$，$z\in\mathbb C^{2n}$。在 $|z|\le B_R=\epsilon R^{\alpha/2}/2$ 内它无零点。每点的横向复场模至多
$$
              \sum_{a:\,i\in D_a} |z_a|\,l_a^{-5/2}
                 \le\tfrac12\epsilon\sum_{a:\,i\in D_a} l_a^{-2},
$$
故可用[实铁磁图的锥管 (1)](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)。取极限时对每个固定的 $R$ 和有限组位置，先在沿 $T$ 另加正齐次场的有限图使用，取体极限再撤场至 $\nu$。沿每条过零复直线，在紧集上一致收敛来自测试支撑有限，Hurwitz 及零点处取值一保留无零点。

取对数在原点为零的支 $C_R(z)$。它为偶函数。沿每一条单位复方向，在上述圆盘由 (3)–(4) 和 Cauchy–Schwarz 有 $\Re C_R(z)\le C(1+|z|^2)$。由实部界控制半径缩半的模，再用 Cauchy，
$$
     \left|C_R(z)-\tfrac12 z^{\mathsf T} K z\right|
        \le C\left(n\epsilon |z|^2+|z|^4/B_R^2\right)
                                  \quad (|z|\le B_R/4).             \tag{5}
$$
二阶系数中换掉 $W$ 时，用 (4) 和 (3) 的方向四阶矩。这给出整个 $|z|\le C'\sqrt{\log R}$ 上的 $o(1)$ 误差，任意固定 $C'$ 都允许。

## 二次型的实虚两部分

置 $\mathbf X_\pm=(X_j\pm X'_j)_{j=1}^n/\sqrt2$，于是 $2B=|\mathbf X_+|^2-|\mathbf X_-|^2$。记 $K_\pm$ 为这两份表的协方差。取独立标准 $n$ 维实高斯 $g,g'$，有
$$
        \nu(W e^{-tB})=
              \mathbb E_{g,g'} \nu\!\left(
                        W e^{\sqrt t\,g\cdot\mathbf X_-
                                   +\mathrm i\sqrt t\,g'\cdot\mathbf X_+}\right).
$$
在 $|g|+|g'|\le C'\sqrt{\log R}$ 内，以 (5) 代入并取模。混合项纯虚，只留下
$$
        e^{o(1)}\exp\left(\tfrac t2 g^\mathsf T K_-g
                              -\tfrac t2(g')^\mathsf T K_+g'\right).
$$
在外面按 (3)–(4) 上界为 $C\exp(Ct|g|^2)$。故 $t>0$ 充分小时，取 $C'$ 充分大可使这部分积分至多 $R^{-2}$，并保证整个交换绝对可积。于是
$$
 \begin{aligned}
       \nu(W e^{-tB})
       &\le e^{o(1)}
          \det(I-t K_-)^{-1/2}\det(I+t K_+)^{-1/2}+R^{-2}\\
       &\le \exp\left(-t\sum_j\nu X_jX'_j+C t^2 n+o(1)\right)
                                                          +R^{-2}.
 \end{aligned}
$$
最后一行用 $\|K_\pm\|\le C$。按 (3) 只做正的那部分高斯积分，有 $\nu e^{-2tB}\le e^{Ctn}$。由 (4)，删去 $W$ 付 $C n\epsilon e^{Ctn}$。因为 $n\le 1+\log_2 R$，可选固定 $t>0$ 充分小，使此项为 $O(R^{-\alpha/16})$，同时 $Ct<c_0/2$。合并即得 (1)。
