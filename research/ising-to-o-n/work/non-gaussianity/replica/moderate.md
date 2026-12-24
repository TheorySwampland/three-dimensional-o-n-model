# 两个实色在根号对数范围内的磁源比较

**研究推导，待复核。** 三维最近邻零场球面模型，任意固定有限 $N\ge3$，取偶周期磁化率端点 $\beta_*$。令 $n=R^3$，$g=g_R$，$x,y$ 为带 $\sqrt2$ 的两根实轴各除以 $\sqrt{ng}$。假定 $R g_R\ge c_0>0$。以 $D'$ 表一个边长 $O(R)$ 的固定大盒，$A=\mathbb E y_{D'}y_{D'}^{\mathsf T}$。记
$$
     d_R=\sup\big|\operatorname{cum}
          (X^1_{u_1},X^2_{u_2},X^3_{u_3},X^4_{u_4})\big| ,
$$
这里 $X^j$ 可分别为 $x,y$，各 $u_j$ 在 $D'$ 支撑且 $|u_j|\le 1/\sqrt n$。本页沿满足
$$
                          d_R\log R\to 0                             \tag{1}
$$
的尺度工作。由[体积四阶绝对可和](../summable/window.md#结论)，未满足 $d_{2^j}j<\delta$ 的有下界尺度在每个固定 $\delta>0$ 下只占有限的调和权 $\sum 1/j$。因而在任何已具这些下界且调和权无穷的候选集合中可再取列达到 (1)。这里不要求所有二荷纪录都满足 (1)。

## 一个横色允许任意符号

设 $a,b$ 分别在一份固定有限分割的每个单元上为常数，单元可依赖 $R$。取 $a\ge0$，$b$ 允许带号，且 $\max(|a_i|,|b_i|)\le C/\sqrt n$。任意固定 $\delta>0,\ M<\infty$，有
$$
    \left|\log\mathbb E e^{r(a\cdot x+b\cdot y)}
           -\frac{r^2}{2}(a^{\mathsf T}Aa+b^{\mathsf T}Ab)\right|
                   \le C_{\delta,M}+\delta r^2,\qquad
                           0\le r\le M\sqrt{\log R}.                \tag{2}
$$
这里常数也可依赖 $C$ 和单元数。非负条件只给第一根轴，另一根可以有任意多处反号。

取 $z=x+\mathrm i y$，给分割中每个单元两枚参数，即取分片常数的 $p,q$，各已除 $\sqrt n$。先使所有参数严格正实。按[两个独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)，
$$
            F(s)=\mathbb E e^{s(p\cdot z+q\cdot\bar z)}
$$
在 $\Re s>0$ 无零。有限图上无场位置先加趋零的锥内源，取极限后用 Hurwitz；固定 $R$ 的全格态也如此。$F$ 实偶且为指数型整函数，$F(0)=1$，故有[同一实根乘积](../../large-charge/uniformtilt.md#保留两侧的交错) $F(s)=\prod_j(1+\lambda_j s^2)$，$\lambda_j\ge0$。于是
$$
      0\le 2r^2p^{\mathsf T}Aq-\log F(r)
           \le \tfrac12 r^4\sum_j\lambda_j^2\le C r^4 d_R .
$$
末步用四阶系数，复源按两个实色多线性展开。此处允许两份正参数不成比例。

沿任意 $r\to\infty$ 且 $r\le M\sqrt{\log R}$ 的列，把
$$
      r^{-2}\log\mathbb E e^{r(p\cdot z+q\cdot\bar z)}
                                      -2p^{\mathsf T}A q
$$
看成各单元参数的全纯函数，定义域为各参数实部正的乘积，对数在正实处取实值。实部在任意紧集上一致有上界，因取模后可用[有号源高斯支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)，大盒上归一格林矩阵的算子范数一致有界。在一枚正实基点上有界，故由实部上界和沿有限圆盘链的 Borel–Carathéodory 估计得局部正规性。由 (1) 在正实开集上趋零，逐变量唯一性给出复域内局部一致趋零。

现取 $p=(a-\mathrm i b)/2,\ q=(a+\mathrm i b)/2$，先把 $a$ 各单元提高 $\epsilon/\sqrt n$ 后使用此结论。真实场的对数矩母函数除以 $r^2$，对有界的单元参数一致局部 Lipschitz，因其凸、非负且由高斯支配一致有界。故可令 $\epsilon\downarrow0$，得归一误差趋零。对有界 $r$ 仍用高斯支配即可，证明 (2)。

## 完成低频的平方

记 $P$ 为报告盒一份有限块平均投影，$v=P y$，$A_P=P A P$，按需限制到 $\operatorname{ran}P$。以下每块均占正比例体积，比例可很小，先固定再送 $R$。给 $0\le t\le T$ 和低报告 $u=P u$，置
$$
 \begin{gathered}
           h=(I+t A_P)^{-1}u,\qquad d=A_P h,\\
           \psi=\tfrac12 u^{\mathsf T}A_P(I+t A_P)^{-1}u,\qquad
           W_u=\exp(u\cdot v-t\|v\|^2/2).
 \end{gathered}
$$
当 $\|u\|\le M\sqrt{\log R}$ 时，对任意固定 $\delta>0$，
$$
 \boxed{\begin{aligned}
       \mathbb E W_u &\ge C_\delta^{-1} e^{\psi-\delta\|u\|^2},\\
       (\mathbb E[W_u^{1+\sigma} F^{1+\sigma}])^{1/(1+\sigma)}
                    &\le C_\delta
                 \exp\big(\psi+(C_0\sigma+\delta)\|u\|^2\big),
                         \qquad 0\le\sigma\le1 .
 \end{aligned}}                                                     \tag{3}
$$
第一行及第二行都可用 $F=1$。第二行还允许 $F=\exp(c(a\cdot x)^2)$。这里 $a$ 为非负分片常数，单元数及 $\sqrt n\|a\|_\infty$ 有固定上界，且 $a$ 在归一红外格林矩阵下的二次型至多常数 $K$。$c>0$ 只须依赖 $K$ 和原模型，$C_0$ 只依赖大盒及 $c_0$，都**不依赖块数及 $\delta$**。$C_\delta$ 允许依赖全部固定参数，包括分割和 $M$。

确实
$$
             \log W_u=h\cdot v+t\|d\|^2/2-t\|v-d\|^2/2 .
$$
在 $h\cdot v$ 实源下，$\mathbb E_h\|v-d\|^2\le C_\delta+\delta\|u\|^2$。对每个固定块方向 $e$，用 (2) 比较 $h\pm r e$ 和 $h$ 的矩母函数，得中心化以 $e\cdot d$ 后的对数至多
$C r^2+\delta'\|u\|^2+C_{\delta'}$，$0\le r\le M'\sqrt{\log R}$。对更大的 $r$，取 $M'$ 充分大，直接用红外上界、$\mathbb E e^{h\cdot v}\ge1$ 及 $\|d\|\le C\|u\|$，可将其放大到 $C' r^2$。故尾概率至多
$\min(1,2e^{C_{\delta'}+\delta'\|u\|^2-c' s^2})$，其中 $s$ 为偏差阈值。积分后按块数缩小 $\delta'$ 得到所需二阶界。再用 Jensen 与 (2) 即得 (3) 首行。

对第二行，舍去 $-t\|v-d\|^2/2$。用独立标准正态 $Z$ 把 $F^{1+\sigma}$ 换成实源 $\sqrt{2c(1+\sigma)} Z a$，由 $x$ 的反号对称可用 $|Z|$。在 $|Z|\le M''\sqrt{\log R}$ 内，(2) 对两个实色同时适用，误差可取 $\delta'(\|u\|^2+Z^2)+C_{\delta'}$。$a$ 的额外二次项至多 $2cK Z^2$，取 $c,\delta'$ 充分小即可积分。另一部分用红外上界，其指数至多 $C\|u\|^2+2cK Z^2$，取 $M''$ 充分大后可吸收。最后
$$
        (1+\sigma)h^{\mathsf T}A_P h/2+t\|d\|^2/2
                        \le \psi+C_0\sigma\|u\|^2 .
$$
这就得证。
