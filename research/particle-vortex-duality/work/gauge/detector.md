# 一只固定楔中的磁通观测给出完整荷质量距离

**条件定理，研究推导待复核。** 采用[保留观测的能动量代价](recoil.md)及其全部输入。$\mathfrak J(W)$ 是一只固定右楔中仅由实时间线性磁通场酉群生成的代数。记 $A_b=A|_{\mathcal H_b}$，$H_b=H|_{\mathcal H_b}$。$\tau>0$ 是任意固定的正传播长度。以下不送 $\tau$ 趋于无穷。

## 结论

置
$$
                N_b(A)=\|e^{-\tau H_b}A_b e^{-\tau H_b}\|
                                \qquad(0\le A\le1).
$$
则
$$
            \boxed{\qquad
              \sup_{A\in\mathfrak J(W),\ 0\le A\le1,\ A\ne0}
                     \frac{N_b(A)}{N_c(A)}
                                  =e^{2\tau m_{b-c}} .
                    \qquad}                                       \tag{1}
$$
分母非零由[逐扇区忠实](../lattice/wedgeall.md#忠实性及不用交织酉元的提升)与正时间传播的像稠密。证明下界的 $A$ 可限为楔中一只可变有界双锥内的中性有界场元。该元属于整楔的磁通代数，不要求它已在原双锥的纯磁通代数中。类似地，在所有 $R\in\mathfrak J(W)$ 上用范数 $\|R_b e^{-\tau H_b}\|$，恒等映射从 $c$ 范数到 $b$ 范数的算子范数为 $e^{\tau m_{b-c}}$。任意有限矩阵放大也是这个常数。

因此**零隙** $m_{b-c}=0$ 等价于两份范数对全部检验相同，已可用一个 $\tau$。这弱于[整数荷表示等价](../lattice/invariant.md#结论)所要求的零能本征向量。设 $h_*$ 为[物理恒源宽度](../current/width.md#结论)，则
$$
     \lim_{k\to\infty}\left(\sup_A
                       \frac{N_k(A)}{N_0(A)}\right)^{1/k}
                      =e^{2\tau h_*}.                              \tag{2}
$$
若单位荷有隙而 $h_*=0$，则每次相邻的最优比严格大于一且完全相同，但 $k$ 次合起来增长至多次指数。

## 上界

有变分公式
$$
       N_b(A)=\sup_\psi
         \frac{(\psi,A\psi)}{\int e^{2\tau E}\,d\mu_\psi(E,p)},
$$
$\psi$ 遍历 $\mathcal H_b$ 的全部有界能带单位向量。将这些向量乘 $e^{\tau H_b}$ 及再归一即得。对每个 $\psi$，用[卷积式 (1)](recoil.md#一组只读磁通的观测)及其截止版本在 $\mathcal H_c$ 中模拟，令额外谱点只有一个、能量为 $m_{c-b}$。固定楔可取 $W_1$，其它位置用共同空间平移。模拟向量有共同有限能量截止，故分母趋于原分母乘 $e^{2\tau m_{c-b}}$，分子保持。这就给上界。矩阵情形，对任意有限列向量同时乘[移远的同一局域场](recoil.md#把差荷移远)，有限个交叉观测用极化，分母只读各分量的能量谱之和，故同一上界成立。对 $R^*R$ 开平方给后一个范数，矩阵下界只需一项。

## 能量转移的检验

给定 $\delta>0$。可取有界局域场元 $Y$，荷 $-b$，使 $Y^*\Omega$ 在 $H\le m_b+\delta/2$ 有非零分量。由[中性不可约性](../lattice/invariant.md#表示及平移)及局部换荷酉，局域元作用真空在指定扇区稠密。取 Schwartz 函数 $f$ 使
$$
     L=\int_\mathbb R f(s)\alpha_{(s,0)}(Y)\,ds,\qquad
                  \widehat f(\omega)=\int f(s)e^{is\omega}\,ds
$$
的滤波器 $\widehat f$ 支在 $(-m_b-\delta,-m_b+\delta)$，在闭半宽 $\delta/2$ 内为一。积分先作强积分，截到 $|s|\le r$ 得一份有界双锥内的场，范数误差至多 $\|Y\|\int_{|s|>r}|f|$。故 $L$ 属拟局部场代数，$L^*\Omega\ne0$，支在 $H\le m_b+\delta$。

对任一扇区 $c$，
$$
        L P_c((-\infty,m_b+m_{c-b}-\delta))=0,                    \tag{3}
$$
$P_c$ 表能量投影。事实上 $L$ 把能量区间 $I$ 移入 $I+\operatorname{supp}\widehat f$ 并降荷 $b$。可在输入和输出各用有限能量区间分片，在每一小片把时间演化换为中心频率，或对两个能量区间分离的测试用谱演算。具体在有界时间先作频率网格，误差至多 $2\|Y\|\operatorname{mesh}\int|s f(s)|\,ds$，网格和只取相邻频差落在支持的项，最后扩充谱截断。输出能量至少 $m_{c-b}$，即得 (3)。

置 $A_\eta=L^*L(L^*L+\eta)^{-1}$，$\eta>0$。它保荷，在 $c$ 扇区同样消去 (3) 的低能带，而当 $\eta\downarrow0$ 时在 $v=L^*\Omega/\|L^*\Omega\|$ 上强趋于恒等。故
$$
       N_c(A_\eta)\le e^{-2\tau(m_b+m_{c-b}-\delta)},\qquad
       \liminf_{\eta\downarrow0}N_b(A_\eta)
                       \ge e^{-2\tau(m_b+\delta)}.
$$
固定 $\eta$ 时，以截断 $L$ 代入同一连续函数，正收缩在算子范数中收敛。每枚截断用共同空间平移装入指定的 $W$，不动两个范数。由[楔内中性归属](recoil.md#楔内的中性读数)确为允许测试。故比值的下界只损失 $2\delta$ 的能量，送 $\delta\downarrow0$ 得 (1)。
