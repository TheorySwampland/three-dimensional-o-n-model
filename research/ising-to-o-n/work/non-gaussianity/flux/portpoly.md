# 端口多项式换为真自旋的二阶代价

**研究推导，待复核。** 在[次数差分](portgrad.md)的有限图及记号下，$\mathscr C$ 为任意边色表。记 $S_\lambda=J_{ij}s_i^a s_j^a$，$\lambda=(ij,a)$，$M=n|_{\mathscr C}$ 为实际幂级数次数。令 $\mathcal L$ 为多项式上的线性映射
$$
   \mathcal L\left(\prod_\lambda(M_\lambda)_{\downarrow\alpha_\lambda}
                 \right)=\prod_\lambda S_\lambda^{\alpha_\lambda}.
$$
常数映为常数。若 $A$ 只读平方分量表，$F$ 为次数至多 $k$ 的多项式，则
$$
 \boxed{\qquad
    \mathbb E[A F(M)]=\langle A\,\mathcal L F\rangle,\qquad
    \langle|\mathcal L F|^2\rangle\le C_k\mathbb E|F(M)|^2 .
         \qquad}                                                     \tag{1}
$$
第一式左边用[实色次数与平方表的联合取样](../plateau/port.md#局域表示)，右边只用原自旋。$A$ 可取有界函数，$F$ 可取实 Hilbert 空间值。常数与所读边数、割面形状均无关。

第一式由阶乘移位直接得到。对第二式写 $\Delta_\lambda F(M)=F(M+\mathbf1_\lambda)-F(M)$，允许在多项式中取奇偶不合的位置。对实多项式有
$$
        \mathcal L(FG)=
             \sum_{\alpha\ge0}\frac{S^\alpha}{\alpha!}
             \mathcal L(\Delta^\alpha F)\,\mathcal L(\Delta^\alpha G).
                                                                    \tag{2}
$$
只要对两份乘积 $(1+t)^M,(1+u)^M$ 的形式系数检验。左边为 $\exp((t+u+tu)\cdot S)$，右边按 $tu$ 展开后与之一致，乘法按分量。

用 (2) 计算 $\mathcal L(|F|^2)$。正阶项符号不定。设低于 $k$ 的二阶界已得，移项取绝对值给
$$
     \langle|\mathcal L F|^2\rangle\le
          \mathbb E|F(M)|^2+
          C_k\sum_{1\le|\alpha|\le k}\mathbb E|\Delta^\alpha F|^2 .
$$
每次单步差分是 $\sum_{l=1}^k\partial_\lambda^l/l!$。用[多项式能量 (2)](portgrad.md#多项式的二阶能量)逐次估计，得 (1)。

同一证明允许 $F$ 还线性依赖一组确定权。特别取[外圈判据](appell.md)的一座盒，给出 $\mathscr C$ 内所有计数，令 $A$ 为内表的 $l$ 阶 Appell 张量。若所有所读边都能和内表由同一张坐标真面以正比例间隙分开，则 (1) 及[一张面上的平方和](../cascade/appell.md#一张镜面只留下跨面的块)给
$$
       |\mathbb E\langle A,F(M)\rangle|
                        \le C_{k,l} W_j^l\,(\mathbb E|F(M)|^2)^{1/2}.
$$
这里先取原温度的偶周期热力学极限。对整圈也有 (1)，这时保留的是同次数、具有相同单项式支撑的真实自旋测试。特别地，不限单项式支撑的固定次数端口预测可先在这类真实自旋多项式中研究。对遍及整圈而每一项只读一个有界小片的测试，[小片归约](portpatch.md)可以去掉次数限制。
