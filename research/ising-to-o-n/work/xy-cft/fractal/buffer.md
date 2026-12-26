# 有真壁时一批弱磁窗的联合读数

**原格推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设[全格距磁极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。记 $a_s^2=G(0,se_1)$，$G$ 为全格零场复二点，$a_s=s^{-\Delta+o(1)}$。对一批已经留下的磁报告，下一步需要允许一张新的整壁从中间穿过。这里估计给壁后的联合似然，只要求小的**非对角**平方和。

## 条件与结论

给定任意若干张真角壁 $\mathcal Z$，可含完整外部，未给区域用原格 Gibbs 核。设 $f_i$ 是有限支撑概率窗，全部避开壁，窗未必相互不交。亦允许 $f_i$ 有号，若 $\sum_x|f_i(x)|=1$，后面定义 $B$ 时换成 $|f_i|,|f_j|$，因为逐腿上界先对各点系数取绝对值。令 $\delta_i\ge1$ 为第 $i$ 窗支撑到最近壁的最大模距离，空壁时取 $\infty$。选系数 $\lambda_i\ge0$，定义
$$
 U_i=\lambda_i\sum_x f_i(x)s_x,\quad
 m_i=C_0\lambda_i a_{\delta_i},\quad
 B_{ij}=\lambda_i\lambda_j G(f_i,f_j),\qquad a_\infty=0 .
$$
$s_x$ 是单位自旋，$C_0$ 只取决于模型。以下 $R$ 是趋于无穷的大参数，窗数至多为 $R$ 的固定次幂，$\lambda_i$ 无需上界。记 $B^\circ$ 为去掉对角的矩阵。对固定的 $0<b^\prime\le b$ 假定
$$
   \boxed{\qquad
       |m|_2+\|B^\circ\|_{\rm HS}\le R^{-b},\qquad \max_i B_{ii}\le R^{-b^\prime}.
      \qquad}                                                     \tag{1}
$$
逐窗独立读出二位 $y_i\in\{-1,1\}^2$，相对两枚公平符号的条件密度为
$$
      1+y_i\cdot [U_i],\qquad
      [u]=u\min\{1,(4|u|)^{-1}\},\qquad [0]=0 .
$$
此处 $|\cdot|$ 用欧氏范数。每一密度在 $[1/2,3/2]$ 内。记全部公平位的乘积律为 $\omega$，令
$$
       L_{\mathcal Z}(y)
           =E\left[\prod_i (1+y_i\cdot[U_i])\ \middle|\ \mathcal Z\right].
$$
则有分解
$$
 \boxed{\qquad
    L_{\mathcal Z}-1=F_{\mathcal Z}+D_{\mathcal Z},\qquad
    \|F_{\mathcal Z}\|_{L^p(\omega)}\le C_p R^{-b},\qquad
    \|D_{\mathcal Z}\|_{L^1(\omega)}\le C e^{-c R^{b^\prime/2}} .
       \qquad}                                                     \tag{2}
$$
允许任意固定 $1\le p<\infty$。常数对**所有指定壁角**一致。若边界在无穷远，以自由穷竭的极限读。特别 $\omega$ 下似然偏离一超过 $R^{-b/2}$ 的概率比任意固定负幂小，在实际报告律下亦然。这里没有使用 $\sum_i B_{ii}$ 小，它可以随格距发散。

## 真壁下的逐腿估计

给一列带标签的分量 $U_{i_a}^{j_a}$，$1\le j_a\le2$，允许重复使用同一窗。对所有指定壁有
$$
 \left|E\left[\prod_a U_{i_a}^{j_a}\ \middle|\ \mathcal Z\right]\right|
   \le \sum_{\mathcal M}
          \prod_{\{a\}\in\mathcal M}m_{i_a}
          \prod_{\{a,a'\}\in\mathcal M} B_{i_a i_{a'}} ,             \tag{3}
$$
求和遍历拆成单点和二元组的分割。确实，写实分量为 $z,\bar z$ 的线性组合，系数绝对值和为一。对每个词用[任意角度与全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)。在全正边界下，按[实际配偶逐条抽取](../arm/vacuum.md#记号与抽路)。复腿互配时必须异号，权二，乘以单色横路核不超过零场全格 $G$。接到正场时权一，横路对场端求和是余图的真实磁化。补回振幅，先将距该腿小于 $\delta_i$ 的完好邻域以外全钉，由[全正单臂](../crown.md)上界 $C_0a_{\delta_i}$。对某个外部未给定而图在远方为自由边界时，先补边也只增大这个上界。每次抽取的配分比与余表相接，故可以相乘，得到 (3)。

## 未截断的平方和

先将 $[U_i]$ 换成 $U_i$，把所得有号多项式减一作为 $F_{\mathcal Z}$。它对每枚 $y_i$ 至多有一腿。在公平位下按字符正交，及 (3)，有
$$
 \|F_{\mathcal Z}\|_p^2
       \le\sum_{\varnothing\ne I}
                   (2(p-1))^{|I|} w_I^2,\qquad p\ge2
                            \text{ 为偶整数},
$$
其中 $w_I$ 是 (3) 的分割和，每个 $i\in I$ 只出现一次。二的因子选择分量。其余因子用符号上的幂范数界，对 $a+y b$ 的 $p$ 次平均取 $2/p$ 次幂不超过 $a^2+(p-1)b^2$，由 $\binom p{2k}\le\binom{p/2}k(p-1)^k$。依次取出每一位后用 $L^{p/2}$ 三角不等式即可。

令 $t=\sqrt{2(p-1)}$，$v=t m$，$A=t^2 B^\circ$。则 $t^{|I|}w_I$ 为
$$
                 \exp(v\cdot z+z^{\mathsf T}Az/2)
$$
中 $\prod_{i\in I}z_i$ 的系数。取独立复高斯 $Z_i$，每个实、虚部方差均为 $1/2$。单项式在二阶下正交，平方范数为各阶乘的积。因 $\|A\|_{\rm op}\le\|A\|_{\rm HS}\le1/2$ 对充分大 $R$ 成立，连同常数项在内的和至多为
$$
  E|\exp(v\cdot Z+Z^{\mathsf T}AZ/2)|^2
      =\det(1-A^2)^{-1/2}
         \exp\big(v^{\mathsf T}(1-A)^{-1}v\big)
        \le 1+C_p R^{-2b}.
$$
等号由实虚部各自配方，正交展开可先给定各半径，按独立相位作 Parseval 后再积分。去掉常数项即证 (2) 的第一项。

## 保留非负输出

令 $I$ 为任意一批不同指标，$n=|I|$。由 (3)，对每个指标任选坐标及正负号后所得的 $V_i=\pm U_i^{j_i}$ 都满足
$$
   E\!\left[\exp\!\left(t\sum_{i\in I} V_i\right)
                     \ \middle|\ \mathcal Z\right]
      \le \exp\!\left(t\sum_{i\in I}m_i
                          +\frac{t^2}2\sum_{i,j\in I}B_{ij}\right),
                          \qquad t\ge0 .
$$
两和至多 $nR^{-b}$ 和 $2nR^{-b^\prime}$。取 $t=R^{b^\prime/2}$，并掉 $4^n$ 组选择得
$$
     \Pr\{|U_i|>1/4\ (i\in I)\mid\mathcal Z\}
                                 \le e^{-c n R^{b^\prime/2}} .
$$
给定真场，所有未越界的因子仍为正密度，积分为一。对恰有 $I$ 越界的情形，两组乘积之差的一阶范数至多为 $2\prod_{i\in I}(1+C|U_i|)$。由单窗的 (3)，每个 $U_i$ 在所给壁下的 $2n$ 阶范数至多 $C\sqrt n$。故用 Cauchy 和 Hölder，即知这一项的条件均值至多
$$
              2 (1+C\sqrt n)^n \exp(-c n R^{b^\prime/2}/2).
$$
按 $n\ge1$ 和指标集求和，得第二项。这里没有把截断后的高次词当作一次磁腿，也不必用 $U_i$ 在所有自旋输入上的最坏值。

## 新壁可以在观测后使用

假定一张旧的外壁 $Z$ 与一道内壁 $X$ 之间、以及 $X$ 内部，都有这类旧报告，且每个窗完整落在其中一侧。对给定 $Z,X$ 后的全部旧报告，设 (1) 成立。记 $Y$ 为这些报告，$L(X,Z,y)$ 为其密度，再令
$$
       e(Z,y)=E[|L(X,Z,y)-1|\mid Z]
$$
右边对未给报告时的 $X$ 积分。由 (2) 和 Jensen，对每个 $A>0$，在真联合律下
$$
                    \Pr\{e(Z,Y)>R^{-b/2}\}\le C_A R^{-A}.           \tag{4}
$$
先按 $Z$ 边缘乘 $\omega$ 积分，用 (2) 取得任意负幂，转回真律的密度至多为 $1+e(Z,y)$，再用 (2) 的二阶及小的一阶余量即可。由 Bayes，在余下记录下
$$
 \left\|\mathcal L(X\mid Z,Y)-\mathcal L(X\mid Z)\right\|_1
                                                    \le 4R^{-b/2}.  \tag{5}
$$
因此在进一步读任意有界的 $X$ 函数以前，包括函数本身由旧报告 $Y$ 选定的情形，均可使用 (5)。在 $X$ 内部新加的任意有界通道，可先给定 $X$ 与内部的旧回答求其真实条件密度，所得函数仍有原来的上下界。此时 (5) 只替换对 $X$ 的积分。不能把内部的旧回答与内部真角直接当作独立。

## 同时试读一枚较大的磁窗

另取一枚候选窗 $*$，用相同截断，要求
$$
       m_*\le 1/16,\quad B_{**}\le R^{-b^\prime},\qquad
                        \sum_i B_{i*}^2\le R^{-2b}.                  \tag{6}
$$
在真联合律下，除去比任意负幂小的概率，仍有
$$
    \left|E[[U_*]\mid\mathcal Z,Y]-E[[U_*]\mid\mathcal Z]\right|
                                                    \le C R^{-b/2}. \tag{7}
$$
第一项仍指给定旧回答，不把试读结果放入条件。这里允许 $m_*$ 大于旧窗合计的响应上界。

确实，考察
$$
     E\left[U_*^j\prod_i(1+y_i\cdot U_i)\ \middle|\ \mathcal Z\right]
                       -E[U_*^j\mid\mathcal Z].
$$
照未截断计算，用 (3) 留一枚固定的 $*$ 腿，只对旧位作公平字符展开。生成函数换成
$$
            (m_*+t\textstyle\sum_i B_{*i}z_i)
                          \exp(v\cdot z+z^{\mathsf T}Az/2).
$$
常数项不计。第一项按 (2) 估计，第二项在复高斯下用 Cauchy，线性函数四次矩开四次方至多 $C_p R^{-b}$，指数因子的四次矩通过配方仍有界。故旧公平位下每一固定阶范数至多 $C_pR^{-b}$。截断所有窗的误差仍为一阶伸缩指数小量，在 Cauchy 中把 $1+C|U_*|$ 同其余因子一起用 $2(n+1)$ 阶矩计费即可。具体地，旧窗同时越界的概率照旧，若还要求 $*$ 越界，联合概率至多为各事件概率的几何平均，故旧窗及新增窗的指数常数再减半。对 $*$ 单独的越界概率只需在 (3) 中用一枚窗，由 $m_*\le1/16$，上述指数 Markov 以阈值 $1/(4\sqrt2)$ 即可。最后按 (2) 除以旧输出密度，在坏集上仍按实际概率计，得到 (7)。
