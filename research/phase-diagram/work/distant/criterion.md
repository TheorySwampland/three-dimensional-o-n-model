# 从保留点间的横向行和到平方和小量

研究推导，待复核。用[单表远标记](record.md)及[正场磁词](../enhancement/pier.md#结论)，三、四分量，仍取其中好减量。$s=s(m)$，$\lambda=h m,\ \tau=\lambda s^3$，$m\asymp a_s,\ U\asymp b_s$。在整格抽真实场表，$\Lambda$ 取边长 $\lceil h^{-10}\rceil$ 的格盒，$V=|\Lambda|$，只把角图截到盒内取自由边界，仍取场 $h$。写 $L_{ij}$ 为给定表后盒内 $\langle\Im P_i^2\,\Im P_j^2\rangle$，$E$ 为表平均。以下均沿 $h\downarrow0,\ \tau\to0$ 的列。

## 只需要一次和

若对任意 $\varepsilon>0$ 有可依表选取的点集 $B\subset\Lambda$，使
$$
      E|\Lambda\setminus B|\le\varepsilon V,\qquad
                  \frac{\lambda}{V U^2}E\sum_{i,j\in B}L_{ij}
                                        \le C_\varepsilon ,         \tag{1}
$$
则可选 $A\subset B$ 使
$$
    E|\Lambda\setminus A|\le2\varepsilon V,\qquad
       \boxed{\qquad
       \frac{\lambda}{V U^4}
         E\sum_{\substack{i,j\in A\\|i-j|_\infty>s}} L_{ij}^2=o(1).
       \qquad}                                                      \tag{2}
$$
因此达到[二荷场斜率的截断检验 (R)](../enhancement/keel.md#只在截断角图上验证的充分条件)。本页不在固定表上用反射。

## 中等距离

先在未截断的真实图上记 $\mathscr L(x)=E_h[\Im P_0^2\Im P_x^2]$。有
$$
                 0\le\mathscr L(x)\lesssim U^2 s/|x|_\infty
                                          \qquad (|x|_\infty\ge s). \tag{3}
$$
用[有场六面反射证明](../../../ising-to-o-n/work/xy-cft/antibubble/remote.md#两个远端)，说明输入。奇数轴 $Y$ 保持反号对称；给定表，先抽一条 $Y$ 真路，所余两枚 $X$ 的期望非负至多一，由[按步指数尾 (1)](../passage/local.md)在每个固定 $h$ 的全格极限轴值趋零，足以消去常数原子。坐标及面对角的反射正性来自真实模型，可在反射对称的自由盒中取极限。确实[真实期望的存在](../passage/slope.md#真实期望的存在)在共同满测集先给正有理场的自由、周期极限一致，其他场按解析性给出同样的磁词极限。距原点固定倍 $s$ 的反射平方范数由[同场二荷二点](../enhancement/spar.md#结论)至多 $C b_s^2$，故[预测的尺度比较](../../../ising-to-o-n/work/continuity/prediction.md#结论)及中面 Cauchy 给 (3)。

在格盒中先舍弃距外部不到 $3 h^{-2}$ 的点，另要求 $U_i/U\le C_\varepsilon$，$U_i=\langle P_i^2\rangle$ 为条件图均值。此项可只损 $\varepsilon V/3$ 的平均体积，按单表正矩和 Markov。用[共同端点 (1)](../enhancement/pier.md#结论)同时估计
$$
          2L_{ij}=C_a(2i-2j)-C_a(2i+2j) .
$$
此处 $C_a$ 保留全部半径。两式中同一对端系数可换成 $U_iU_j/U^2$，由单端版本及 Hölder，且[截断](../passage/local.md)只损任意幂小的误差。于是对 $s\le l=|i-j|_\infty\le s^{1+\alpha}$，
$$
          \left\| \frac{L_{ij}}{U^2}
                  -\frac{\mathscr L(j-i)}{U^2}
                        \frac{U_i U_j}{U^2}\right\|_2
                        \lesssim s^{-c_0} .
$$
$c_0$ 可先固定再取 $\alpha>0$ 充分小，因为只需直径至多 $s^2$。因此 $A_{ij}=L_{ij}/U^2$ 在留下的点对上至多 $C_\varepsilon s/l$ 加一份有上述二阶误差的绝对值。对 $s\le l\le C_* s$ 直接用单表正矩，归一平方和至多 $C C_*^3\tau$。更远直到 $s^{1+\alpha}$，若 $x\le a+b$ 且三者非负，则 $x^2\le 2ax+b^2$。按 (1) 及 $3\alpha<2c_0$，归一平方和至多 $C'_\varepsilon/C_*+O(\tau s^{3\alpha-2c_0})$。最后令 $C_*\to\infty$。

## 其余距离

再限于[可用点 $D'$](core.md#可用点)，在所用共同好表以外取 $A$ 为空集。全部新增损失为 $o(V)$。按[异常点的四次幂](exception.md)以 $0<\theta\ll\alpha$ 取参数。对非异常点，
$$
            A_{ij}^2\le 2 s^{-\theta}A_{ij}
                              +2s^{2\theta}(d_{ij}+p_{ji})^2 .
$$
首项按 (1) 消失，次项按[软窗的行均方 (4)](record.md#从单枚时间到行的均方)在 $2\theta<c(\alpha)$ 时消失。参数次序是先选择 $\alpha$ 和该式中固定的大矩阶，(4) 的可用幂可取为 $\alpha$ 的固定小比例，然后选择 $\theta$，再选 $\gamma,\zeta$ 和其余误差幂。

对异常点只用 $A_{ij}\le s^\theta$，由分离上盖及 $r\ge s$。固定 $i$，在距 $r$ 的二进壳至多 $C(r/s)^3$ 座 $s$ 盒。按[四次幂 (1)](exception.md#结论)得
$$
      \lambda\!\!\sum_{\substack{j\in A\ \text{异常}\\|i-j|_\infty>s^{1+\alpha}}}
             A_{ij}^2
            \lesssim s^{10\theta}\tau\!
                  \sum_{r/s\gtrsim s^\alpha\ \mathrm{二进}}
                    (r/s)^3 (b_r/b_s)^4
            \lesssim s^{10\theta-\alpha}\tau .
$$
末步只需 $b_r/b_s\lesssim s/r$，由 $d$ 的相对下降及普通相对幂。令 $10\theta<\alpha$。三部分合并即为 (2)。
