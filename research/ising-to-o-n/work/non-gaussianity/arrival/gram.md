# 加一次独立高斯以后，多项式升阶的费用

**研究推导，待复核。** [短段报告的回归](../positive/regression.md)中有两个关于当前多项式空间的上确界。对加过独立噪声的信号，二者都可由未加噪声时各次 Appell 二阶矩的算子范数控制。结论只用到当前条件律，无维数因子，允许次数增长。还需要让所用的范数上界在报告过程中保持成立。

## 有限维估计

设 $U$ 是任意有限维实随机向量，有直到 $2l$ 阶矩，$l\ge1$。写 $\mathcal A_j(U)$ 为
$$
             \frac{\exp(t\cdot U)}{\mathbb E\exp(t\cdot U)}
$$
在零点的 $j$ 次导数，可以只读形式幂级数。用实对称张量的 Hilbert–Schmidt 内积，记
$$
 \Gamma_j(U)=\mathbb E[\mathcal A_j(U)\mathcal A_j(U)^{\mathsf T}],
       \qquad
       L=\max_{1\le j\le l}
                 \left(\|\Gamma_j(U)\|_{\rm op}/j!\right)^{1/j}.
$$
取独立标准高斯 $G$，令 $Z=U+\sigma G$，$\sigma>0$。记 $\Pi_j$ 为到 $Z$ 的次数至多 $j$ 的多项式空间 $\mathcal P_j$ 的二阶正交投影，$Z^\circ=Z-\mathbb E Z$。定义
$$
 \begin{aligned}
   a_j&=\sup_{F\in\mathcal P_{j+1}\ominus\mathcal P_j,\ \|F\|_2=1}
                  \sum_i\|\Pi_j(Z_i^\circ F)\|_2^2,\\
   b_j&=\sup_{P\in\mathcal P_j,\ \|P\|_2=1,\ |w|_2=1}
                    \|(w\cdot Z^\circ)P\|_2^2 .
 \end{aligned}
$$
在 $j=l-1$ 的第一式中可用对偶定义，即与 $\mathcal P_j$ 内的基取内积后平方求和。则有绝对常数 $C$ 使
$$
           \boxed{\qquad
       l L\le\sigma^2 \quad\Longrightarrow\quad
              \max_{0\le j<l} (a_j+b_j)\le C l\sigma^2 .
               \qquad}                                               \tag{1}
$$

## 与独立高斯的比较

在零至 $l$ 阶的对称张量正交和上设
$$
      \mathcal T(T)=\sum_{r=0}^l
         \frac{\langle T_r,\mathcal A_r(Z)\rangle}
                          {\sqrt{r!}\,\sigma^r}.
$$
这个对应是到 $\mathcal P_l$ 的线性双射，由各次最高项可见。在 (1) 的条件下，
$$
           \boxed{\qquad
            \|T\|_{\oplus}\le\|\mathcal T(T)\|_2
                          \le C\|T\|_{\oplus}.
                 \qquad}                                             \tag{2}
$$

确实两份独立量的 Appell 生成函数相乘。给出 $G$ 后的条件期望恰是 $\sum_r\langle T_r,\mathcal A_r(G)\rangle/\sqrt{r!}$，由 Hermite 正交给下界。反向把展开按来自 $U$ 的槽数 $s$ 分组，第 $r$ 项中的这一份是
$$
    \frac{\sqrt{\binom rs}}{\sqrt{s!}\,\sigma^s}
       \left\langle T_r,\ \mathcal A_s(U)\otimes
                \frac{\mathcal A_{r-s}(G)}{\sqrt{(r-s)!}}\right\rangle .
$$
固定 $s$ 后不同 $r$ 的项仍正交。利用 $\Gamma_s(U)$，这一组之和的二阶范数至多为
$$
     \max_{s\le r\le l}\sqrt{\binom rs}\,(L/\sigma^2)^{s/2}\|T\|_\oplus
                         \le \frac{\|T\|_\oplus}{\sqrt{s!}} .
$$
零阶按一处理。对 $s$ 求和即得 (2)。

## 升一阶与一般乘法

按对偶，
$$
  a_j=\sup_{\sum_i\|P_i\|_2^2\le1,\ P_i\in\mathcal P_j}
           \left\|(\Pi_{j+1}-\Pi_j)\sum_i Z_i^\circ P_i\right\|_2^2 .
$$
写 $P_i=\mathcal T(T^i)$。投影差只读最高项，故可将内和换为只用下列第 $j+1$ 项的 $\mathcal T$ 像，
$$
                \sigma\sqrt{j+1}\,\operatorname{Sym}
                                  \sum_i e_i\otimes T^i_j .
$$
由对称化收缩及 (2) 两向，此像的二阶范数至多 $C\sigma\sqrt{j+1}$。这控制了 $a_j$。

对 $b_j$，取 $|w|=1$。记 $K_s(w)$ 为 $Z$ 的 $s+1$ 阶累积量在一个槽上与 $w$ 缩并后所得的 $s$ 阶张量。$K_1$ 用协方差定义，故 $\|K_1(w)\|\le L+\sigma^2$。对 $2\le s\le l-1$ 有
$$
        K_s(w)=\mathbb E\left[(w\cdot (U-\mathbb E U))
                                                \mathcal A_s(U)\right],
       \qquad
           \|K_s(w)\|\le\sqrt{s!}\,L^{(s+1)/2}.
$$
等式是对数矩母函数在 $w$ 上求一次导数再展开，独立高斯没有这些高阶累积量。不等式对任意单位张量用 Cauchy。

把 $w\cdot Z^\circ$ 乘到 Appell 生成函数上，相当于沿 $w$ 求导，加上原生成函数乘 $\sum_{s\ge1}\langle K_s(w),t^{\otimes s}\rangle/s!$。所以在 $\mathcal T$ 的系数空间中，对每个 $r\le j$ 有
$$
  \begin{array}{c|l}
    \text{到达的次数} & \text{从 }T_r\text{ 取得的张量}\\ \hline
     r+1 & \sigma\sqrt{r+1}\,\operatorname{Sym}(w\otimes T_r)\\
     r-s,\ 1\le s\le r
        &\displaystyle
           \frac{\sqrt{r!/(r-s)!}}{s!\,\sigma^s}\ T_r:K_s(w) .
  \end{array}
$$
冒号缩并全部 $s$ 个槽。升一阶与降一阶两种操作的算子范数分别至多 $\sqrt l\,\sigma$ 和 $2\sqrt l\,\sigma$。固定 $s\ge2$ 时不同输入次数给出不同的输出次数，故这一操作的算子范数至多
$$
        \sqrt L\,(lL/\sigma^2)^{s/2}/\sqrt{s!}.
$$
求和后再用 (2) 得 $b_j\lesssim l\sigma^2$。

## 对短段的应用

在[补齐报告](../positive/regression.md#同时补齐与正则化)的试验中，令 $\lambda=(Y-\sigma_0^2)^{-1}$。给定初始资料及截至 $s\in[0,1]$ 的报告以后，隐藏的 $q+\sigma_0 G_0$ 的条件律等于
$$
           d_s+\frac{q}{1+\lambda s\sigma_0^2}+
                   \frac{\sigma_0 G}{\sqrt{1+\lambda s\sigma_0^2}},
$$
其中 $d_s$ 是已知向量，$q$ 按当前条件律抽取，$G$ 为新取的独立标准高斯。此式由给定 $q$ 后的高斯条件公式直接得到。对 $q$ 本身，这份观察相当于精度 $\lambda s/(1+\lambda s\sigma_0^2)$ 的逐点报告。

取 $\sigma_0^2=Y n^{-1/2}$，$l=\lceil\lceil n^{0.01}\rceil/2\rceil$。对 $q$ 在当前条件律下分别记 $\Gamma_{r,s}$。若除所允许的低概率外，
$$
       \boxed{\qquad
       \sup_{0\le s\le1}\max_{1\le r\le l}
                  (\|\Gamma_{r,s}\|_{\rm op}/r!)^{1/r}
                          \le Y n^{-0.52},
           \qquad}                                                 \tag{3}
$$
则 (1) 的条件成立。在回归的两种费用中，$Z_i^\circ$ 多乘 $\sqrt\lambda$，故两种费用之和在每个时刻至多 $C l\lambda\sigma_0^2=O(n^{-0.49})$，满足[回归能量 (4)](../positive/regression.md#对稀疏子表的充分条件)第二行。也可以在 (3) 的左侧第一次大于门槛时停止一切回归。

这里没有用 Appell 矩阵的最小特征值。另一方面，[零场高矩](../positive/power.md)用的是固定次数与确定方向，不能直接充作 (3)。特别 (3) 在升高次数和加入初始历史、短段报告以后都仍待证明。
