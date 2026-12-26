# 连续恒磁源的精确二次项

**研究定理，推导待复核。** 按[物理恒源与三种极限](physical.md)的约定，使用原齐次 GG、共同校准、先逐层取热力学极限。$t\in\mathbb R$ 是任意物理质量平方平移，$G$ 是三向实恒源的每物理体积对数增量，$A$ 为密度代价。$w_{t+}$ 是[右侧真空的零质量原子](../current/coulomb.md#结论)，按动能单位。这一路线在大盒中用一份外部实改权，保留每个格距上真实的整数周期。

## 结论

在热折点也成立，
$$
 \boxed{\qquad
       G(t,H)=\tfrac12 c_e^2 w_{t+}|H|^2+o_t(|H|^2),\qquad
               c_e=e/(2\pi).
 \qquad}                                                            \tag{1}
$$
换言之，[三种极限 (2)](physical.md#结论)的 $W(t)=w_{t+}$。于是
$$
 \begin{aligned}
    w_{t+}
       &=\inf_{H\ne0}\frac{2G(t,H)}{c_e^2|H|^2},\\
    \lim_{B\to0,\ B\ne0}\frac{2A(t,B)}{|B|^2}
       &=(c_e^2 w_{t+})^{-1},
 \end{aligned}                                                      \tag{2}
$$
包括正无穷的约定。$c_e^2w_{t+}$ 是全体偏置下的最佳强凸常数。$t_{\rm quad}=t_{\rm C}$。若 $t_{\rm M}<t_{\rm C}$，整个中间开区间有 $0<G(t,H)=o_t(|H|^2)$ 于非零源趋零，又 $A(t,B)=o_t(|B|)$ 但 (2) 第二式发散。

## 用固定物理盒作上界

先设热压强 $P$ 在 $t$ 可微。只需控制沿一轴的上极限。以 $r$ 表该轴上物理源，$|r|\le1$，以下 $H$ 暂用作停止高度。取[物理反射调制](folding.md#结论)的随机表 $a$，参数 $K,\lambda$ 先固定，
$$
      G_N(t,r e_1)\le
              \liminf_n \mathbb E_a\mathcal M_{N,2n}(r,a).
                                                                    \tag{3}
$$
采用[开盒平均 (1)](wall.md#结论)的立方 $Q\subset D$，边长分别为 $L=d5^{AH}$ 和 $R=L+40d$，$A\ge21$ 固定。取物理边长为 $R$ 的大胞铺满环面，可要求 $2n\epsilon$ 取所需公倍数。为用开盒，移去各胞最外一层站，内部仍含 $Q$ 及所需全部余地。各大胞只在中间的 $Q$ 放测试。

选 $0\le\psi\le1$ 为 $[0,d]^3$ 严格内部光滑窗，关于三张中面对称，满足 $d^{-3/2}\|1-\psi\|_2\le\delta$。$Q$ 内每个 $d$ 胞取平移 $\psi_i$。在每个这样的胞中心取最近的一枚第 $j$ 向对偶边的 $a$ 值 $b_{ij}$，并列时按固定方向选择。用表
$$
              B(x)=\sum_{i,j}b_{ij} e_j\psi_i(x)
$$
及其在其它大胞中的相应定义代替 $a$。格上取各分量面心值，$B$ 的系数仍有 $|b_{ij}|\le1$。以下以 $\langle\cdot\rangle$ 表对表格的平均。

此替换在 (3) 右边除以 $r^2$ 后至多损失
$$
       C\big(\delta+\gamma(K,\lambda)+\sqrt{d/R}\big)+o_N(1),
       \qquad
       \lim_{K\to\infty}\limsup_{\lambda\downarrow0}
                                \gamma(K,\lambda)=0 .               \tag{4}
$$
这里 $o_N(1)$ 在送周期后读取。确实，按[物理二点 (3)](folding.md#固定参数下的极限)，同一分量在胞中心与胞内任一位置的均方差上极限至多
$$
         \gamma(K,\lambda)^2
             =\max_{j=1,2}\ \sup_{|x|\le3d}
                                      2(C_j(0)-C_j(x)).
$$
在各胞边缘用 $\psi$ 的均方误差，外围舍弃的总体积分数是 $O(d/R)$。无偏实源对数矩母函数在计数范数半径 $s$ 的球上有 $Cs$ 的 Lipschitz 界，因其凸、非负且有 Maxwell 二次上界。用在两份源 $r c_e\epsilon^{3/2} a,r c_e\epsilon^{3/2} B$ 上，再用 Cauchy 得 (4)。

对 $B$ 用[独立开盒上界 (2)](open.md#开盒)。各大胞有相同的表边缘，故只需考虑一个大胞的
$$
           R^{-3}\left\langle\log\mathbb E_{N,D}
                         \exp\{r c_e Y_N(B)\}\right\rangle .
$$
其中 $B$ 限在这个大胞。对每个**固定** $R$，由同一页的次高斯上界，
$$
     \frac{2}{c_e^2 r^2 R^3}
       \left\langle\log\mathbb E_{N,D}\exp\{r c_e Y_N(B)\}\right\rangle
       =R^{-3}\left\langle\mathbb E_{N,D} Y_N(B)^2\right\rangle
                          +O_R(r^2) .                               \tag{5}
$$
余项关于表格和细度一致，因 $Y_N(B)$ 的次高斯参数至多 $C R^{3/2}$，且均值和三阶矩为零。只在送 $R$ 以前送 $r\to0$，所以此处的体积幂不产生限制。

## 开盒增量只用三个对角谱

把 (5) 的方差拆为无偏周期热力学聚点的方差和非负差项 $b^\mathsf T\Delta_{N,H} b$，其中 $\Delta_{N,H}$ 用[开盒迹界 (2)](wall.md#结论)。可任选一份这类周期律，不需与 (3) 所取的环面相同。按半正定性，
$$
          b^\mathsf T\Delta_{N,H} b
                      \le 3\sum_{j=1}^3 b_j^\mathsf T
                                 (\Delta_{N,H})_{jj}b_j .
$$
对每个方向用[网格上的谱分解](folding.md#固定物理网格上的谱)。先固定 $H$，只有有限个位置。送热力学和 $N$ 后，矩阵 $\langle b_jb_j^\mathsf T\rangle$ 为密度至多 $C_{K,\lambda,d}$ 的平稳谱压缩，加一份迹至多 $C(\lambda K)^2 (L/d)^3$ 的半正定矩阵。第一份矩阵的算子范数至多 $C_{K,\lambda,d}$，由对格点系数作 Parseval 即得。故先后送周期、$N$ 再送 $H$，
$$
         \limsup_H\limsup_N\limsup_n
           R^{-3}\left\langle b^\mathsf T\Delta_{N,H} b\right\rangle
                              \le C_d(\lambda K)^2 .                 \tag{6}
$$
这里可对固定 $H$ 的 $\Delta_{N,H}$ 再抽有限维极限，或在乘积中用其共同范数界消去谱矩阵的误差。关键是有界谱密度先固定，乘的是趋零的**每物理体积迹**。没有控制整套最细面逐面的迹。

## 真空项

固定 $H$ 时，无偏周期方差矩阵由[物理联合唯一性](../gauge/unique.md#结论)收敛到连续真空的矩阵。对任何有限个系数都一致，因为列数固定且系数有界。对任意 $\eta>0$，取足够小的 $p_0>0$。按[旋转谱表示](../current/coulomb.md#结论)，连续真空中有
$$
      \mathbb E Y(B)^2\le (w_{t+}+\eta)\|B\|_2^2
         +\int_{|p|\ge p_0}|\widehat B(p)|^2\frac{d^3p}{(2\pi)^3}.
                                                                    \tag{7}
$$
$R^{-3}\langle\|B\|_2^2\rangle\le1$，因为每个胞上三分量的中心二阶矩之和为一。这个估计不需要不同分量在同一面心定义。

写 $\bar B$ 为 $\psi_i$ 换成整胞指标的表，胞外仍为零，故
$R^{-3}\langle\|B-\bar B\|_2^2\rangle\le\delta^2$。取方差 $p_0^{-2}$ 的三维中心高斯概率密度 $u$。由 Parseval，
$$
    \int_{|p|\ge p_0}|\widehat{\bar B}(p)|^2\frac{d^3p}{(2\pi)^3}
        \le C\int u(z)\|\tau_z\bar B-\bar B\|_2^2\,dz .
$$
对每个固定 $z$，大胞中只有 $O_z(R^2)$ 的体积会跨出 $Q$。余下位置比较两枚中心，位移至多 $|z|+4d$。先送周期和 $N$，用二点极限，再送 $H$，右边除以 $R^3$ 的上极限至多为
$$
           C \int u(z)
                 \sum_{j=1,2}\ \sup_{|x|\le |z|+4d}
                                  (C_j(0)-C_j(x))\,dz .
$$
因为固定 $z$ 的可能胞偏移有限，且归一化后有共同常数上界。随后送 $\lambda\downarrow0,K\to\infty$，此积分趋零。式 (7) 中高频项因此至多留下 $2\delta^2$。

## 极限与折点

合并 (3)–(7)。先固定 $\eta,\delta,K,\lambda,H$，依次送周期、格距和 $r\to0$，用[恒源物理极限](../convex/constant.md#结论)及 (5)。再送 $H\to\infty$，用 (6) 和 (7)，最后 $\lambda\downarrow0,K\to\infty$，得
$$
        W(t)\le w_{t+}+\eta+C\delta+2\delta^2 .
$$
令 $\delta,\eta\downarrow0$，另一方向已由[长波二点下界](physical.md#任意趋零的长波实源)给出。一般 $t$ 用可微点 $s\downarrow t$，有 $W(t)\le W(s)=w_{s+}$。对固定 $p\ne0$，用[正频率的单侧连续性](../current/response.md#结论)得
$$
      \limsup_{s\downarrow t}w_{s+}\le f_{t+}(|p|^2),
$$
再送 $p\to0$ 即可。此法没有把物理零点二次项认定为逐层留数的极限。

## 全空间的任意小振幅

连续右侧真空中，对任意实光滑紧支窗 $F$ 和 $s_L\ne0$，$s_L\to0$，
$$
     \lim_{L\to\infty}\frac{1}{s_L^2 L^3}
                  \log\mathbb E_{t+}\exp\{s_L J(F(\cdot/L))\}
                     =\tfrac12 c_e^2 w_{t+}\|\Pi_TF\|_2^2.
                                                                    \tag{8}
$$
由[任意振幅上界 (4)](physical.md#任意趋零的长波实源)和长波方差下界夹住。$s_L^2 L^3\to\infty$ 时任意有限组窗有[同一高斯型中偏差](moderate.md#证明和中偏差)，将系数换为 $c_e^2 w_{t+}$。若两端零原子相同，(8) 对所有连续周期聚点成立。若两端不同，左侧真空的下界用 $w_{t-}$，而上界仍是 $w_{t+}$。由[全空间大偏差 (1)](../current/large.md#结论)，在左侧真空中也能通过足够缓慢趋零的 $s_L$ 达到 $w_{t+}$，先固定 $s$ 取长波再用对角列。具体地，固定 $s$ 的变分中取任意光滑紧支势给上界，送零后对梯度取下确界，由 $G(t,H)\ge c_e^2w_{t+}|H|^2/2$ 给相应横向下界，同样送 $s\to0$ 即得。相反 $s_L=L^{-3/2}$ 给 $w_{t-}$，由[连续长波全律](../current/boost.md#结论)。这是对可能出现折点时两种次序的区分。
