# 四腿对角项的确定下界和逐点报告的新增质量

**研究推导，待复核。** 用[单点投影抵消](cancel.md)、[角倍荷比较](../anisotropy/clock.md#角度的整数线性形式)和[沿实色路的 Beta 积分](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)。以下在任一有限铁磁图上先固定半径，未钉角图不需要平移或均匀性。

## 只看一次角图

取 $T_i=r_i\cos\theta_i$、$Y_i=r_i\sin\theta_i$，作用为
$\sum_{i<j}J_{ij}r_i r_j\cos(\theta_i-\theta_j)$。假设 $0<r_i\le1$、度数及入射边强之和有界。给任意非负且非零的 $a$，令
$$
 X=\sum_i a_i T_i,\quad Z=\sum_i a_i Y_i,\quad
 B=E X^2,\quad m_i=E[T_i X],\qquad M_{ij}=E[T_i X Y_j Z].
$$
则有
$$
 \boxed{\quad
           M_{ii}\ge c\,\frac{m_i^4}{r_i^2 B},\qquad
           M_{ij}\ge c J_{ij}r_j^2 M_{ii}\quad(i\sim j).
        \quad}                                                      \tag{1}
$$
首式的常数为绝对常数，后式只读局部上界。

在同一角图加上 $h X$，记 $A_i(h)=E_h[T_i^2-Y_i^2]$。有
$$
                   A_i(h)\le h^2 M_{ii}\qquad(h\ge0).
                                                                    \tag{2}
$$
确实以 $T_i^2-Y_i^2$ 插入两枚实腿。若两腿直接相连，横向和纵向贡献相消。剩余项中两枚有编号的 $T_i$ 腿分别接至不同的场腿。抽出两条实路及其终点，固定所给普通步，编号同阶乘消去，留下两端场的 $h^2$ 和终点权。对路上每个位置，若两条路合用 $k$ 道配对，则给其余腿的半径另乘 $\sqrt u$，$u$ 为 $\operatorname{Beta}(1,k)$，未访问点用一。这就是[实路的 Beta 积分](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)按两条指定路一起用。剩余场配分相对无场的增量比，再除以完整图的相同比值，至多一。因为缩短半径只会降低非负场的增压，由场导数和 Ginibre 即得。故 (2) 右端系数恰为 $A_i$ 在零的二次系数。其值为 $E[(T_i^2-Y_i^2)X^2]/2=M_{ii}$，由共同旋转或两份交叉配对即可。

取 $h=1/\sqrt B$，则 Lee–Yang 给 $E e^{h X}\le e^{1/2}$。保留一次项得 $E_h T_i\ge e^{-1/2} h m_i$。角倍荷给
$$
          A_i(h)/r_i^2\ge(E_h T_i/r_i)^4.
$$
与 (2) 合并即得首式。

再给出所有 $|T_i|,|Y_i|$，两套符号为独立铁磁 Ising。第二套由 Griffiths 给
$$
     E_{\rm abs}[Y_j Z]\ge c J_{ij}|Y_j|^2 E_{\rm abs}[Y_i Z].
$$
乘第一套的 $E_{\rm abs}[T_i X]\ge0$。在右边按原角平均时，额外的 $|Y_j|^2$ 可以按 $c r_j^2$ 计。具体固定其余绝对值，在 $j$ 处将入射每条两色边分别写成 $\cosh$ 乘以一加 $\tanh$ 乘符号对。未归一的 $E_{\rm abs}[T_i X]E_{\rm abs}[Y_i Z]$ 乘回两套符号配分后，各项剩余系数是删去 $j$ 后的非负符号矩。本点的显式绝对值至多两枚标签，$\tanh$ 因子数有度数上界。在 $|T_j|,|Y_j|\ge r_j/2$ 的固定正先验区间，每一因子均至少为其全范围上确界的固定倍数，故可先限制在此区间，只损固定倍数。即得 (1) 后式。

## 有真实精度时的投影方差

现取隐平面以外的可见投影 $z_i$，加入可见场 $b_i\cdot z_i-\xi_i|z_i|^2/2$，其中 $b_i$ 任意，$\xi_i\ge0$。可见投影之间的边写 $z_i^{\mathsf T}L_{ij}z_j$，允许 $\|L_{ij}\|_{\rm op}\le J_{ij}$。给定可见表后仍是上述隐平面图，此时 $r_i^2=1-|z_i|^2$。原图平均记 $\lambda$，前节 $B,m,M$ 均逐表计算。对任意确定 $a_i>0$，令
$$
       \eta_i=\xi_i+c\sum_{j\sim i}
                    J_{ij}(J_{ij}-\|L_{ij}\|_{\rm op})r_j^2 .
$$
有
$$
 \boxed{\begin{aligned}
   \operatorname{Var}_{\lambda} F(z)
      &\le C E_\lambda\sum_i
        \min\left\{\frac{m_i}{a_i},
                        \frac{B r_i^2}{\eta_i m_i^2}\right\}
                                            |\nabla_i F|^2\\
      &\le C E_\lambda\left[B^{1/3}\sum_i
               \left(\frac{r_i^2}{\eta_i a_i^2}\right)^{1/3}
                                            |\nabla_i F|^2\right].
 \end{aligned}}                                                     \tag{3}
$$
$\eta_i=0$ 时第一行保留前一项。确实按[投影平方公式](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#三平方恒等式及方差)，用两根隐轴的同一分部，质量项至少为
$$
       \sum_i (a_i m_i+\eta_i M_{ii})|w_i|^2 .
$$
边项先按 $J_{ij}-\|L_{ij}\|_{\rm op}$ 下估，再用 (1) 后式。一次分部的交叉项为 $E_\lambda\sum_i m_i w_i\cdot\nabla_i F$，Cauchy 及 (1) 首式给第一行。再用两项的加权几何平均即得第二行。$a_i$ 可在不读的位置送零。

例如原零场图作每处可见投影的独立高斯观测 $Y_i=\sqrt t z_i+\zeta_i$，$\zeta_i$ 为标准高斯。于是 $\xi_i=t$，按给定记录后取 (3)，再按记录平均。若 $F$ 只读 $S$，取 $a_i=1$ 于 $S$，有
$$
      E\operatorname{Var}(F\mid Y)
                  \le C (V/t)^{1/3}\sup\sum_{i\in S}|\nabla_i F|^2,
      \qquad V=\mu\left(\sum_{i\in S}T_i\right)^2 .
$$
最后一步是 Jensen 和 $E B=V$。该估计只控制给出报告后剩下的方差，不能舍去报告本身能预测的部分。
