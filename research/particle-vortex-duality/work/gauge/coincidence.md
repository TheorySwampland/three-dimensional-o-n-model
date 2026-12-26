# 同一只中性探针远隔复制的能量阈值

**条件定理，研究推导待复核。** 使用[楔内的完整荷质量距离](detector.md)的 GG 物理单位、齐次单侧律和条件。这里将所有 $k$ 荷阈值放入一只**固定**的探针中。探针由带荷场的能量降低部分取模平方得到。读出时只需中性观测。$\alpha_x$ 是实时间零的空间平移，$P_c(I)$ 是 $c$ 扇区能量在 $I$ 中的投影。

## 单一探针

固定 $b\ne0$，给任意 $\delta>0$ 和 $0<\eta<1$。存在中性正收缩 $A$，可以在算子范数中由有界双锥内的中性正收缩逼近。对 $k\ge1$ 和平移中心 $x_1,\ldots,x_k\in\mathbb R^2$，记
$$
      C_{\mathbf x}= \alpha_{x_k}(\sqrt A)\cdots
                                  \alpha_{x_1}(\sqrt A),\quad
      R=\min_{i\ne j}|x_i-x_j|,\quad
      L_{c,k}=k m_b+m_{c-kb}.
$$
$k=1$ 时忽略 $R$ 的极限。对**每个** $k$ 和每个总荷 $c$，
$$
 \boxed{\begin{aligned}
       \lim_{R\to\infty}
          \left\|C_{\mathbf x}\,
                    P_c((-\infty,L_{c,k}-k\delta))\right\|^2&=0,\\
       \liminf_{R\to\infty}
          \left\|C_{\mathbf x}\,
                    P_c([0,L_{c,k}+k\delta])\right\|^2&\ge (1-\eta)^k .
 \end{aligned}}                                                     \tag{1}
$$
两项对 $c$ 一致，不要求中心在一条直线上。对固定 $k$，用任意顺序将 $k$ 枚 $A$ 相乘，与正读数 $C_{\mathbf x}^* C_{\mathbf x}$ 只有趋零的算子范数差。每次做完有限个中心的有界区域逼近，可以将整组平移到[同一只楔的磁通代数](recoil.md#楔内的中性读数)内读两个范数。若只用固定的有限支撑近似，零上界会有相应的绝对误差。本页先固定 $k$ 作所需逼近和大距离极限。

## 归一能量窗

先找有界局域 $Y$，荷 $-b$，$\|Y\|\le1$，使 $Y^*\Omega$ 任意接近一枚在 $[m_b,m_b+\epsilon]$ 中的单位向量。确实用一枚[局部换荷酉](../lattice/shifter.md#结论)将所需荷量还原到真空空间，在该空间中局域中性代数不可约，由双交换子定理与 Kaplansky 稠密性可用中性局域收缩将真空送到任意给定单位向量的邻域。这里可直接取[对偶网](../lattice/chargefield.md#中性部分)的内置双锥代数，其在直和的提升保持范数，并在[完成场网](../lattice/chargefield.md#完成带荷的局部代数)中局域。若改用整局部场网的中性部分也有同样的不可约性，因为它包含原全局线性网。所需双锥大小不限。

取 $\delta_0=\delta/3$。用[能量转移滤波](detector.md#能量转移的检验)
$$
      L=\int f(s)\alpha_{(s,0)}(Y)\,ds,\qquad
      \operatorname{supp}\widehat f
            \subset(-m_b-\delta_0,-m_b+\delta_0),\qquad
      \widehat f(-m_b)=1,\qquad\|f\|_1=1 .
$$
可取 $f$ 为 $e^{im_b s}$ 乘非负的 Schwartz 概率密度，以一枚 Fourier 支在 $(-\delta_0/3,\delta_0/3)$ 的 Schwartz 函数的绝对值平方作该概率密度。先选 $\epsilon$ 足够小，再逼近上述单位向量，得到 $\|L\|\le1$ 且 $r=\|L^*\Omega\|^2>1-\eta$。令 $A=L^*L$。截时间积分到有限区间给所称的局域近似。若 $m_b=0$ 仍可作此选择，此时允许滤波器含两种能量转移符号。

## 复制和反荷

写 $L_i=\alpha_{x_i}(L)$，$D_{\mathbf x}=L_k\cdots L_1$。相距 $R$ 的两份中不同中心的 $L,L^*,\sqrt A$ 对易子的范数趋零，因可先用各自的有界双锥近似。故
$$
                  C_{\mathbf x}^*C_{\mathbf x}
                      =D_{\mathbf x}^*D_{\mathbf x}+o_R(1)
                                                                    \tag{2}
$$
在算子范数下成立。$D_{\mathbf x}$ 将总荷减去 $kb$，能量降低至少 $k(m_b-\delta_0)$，所以 (1) 的第一投影被它严格消去。

另一方面，
$$
 \begin{aligned}
      \|D_{\mathbf x}^*\Omega\|^2&\longrightarrow r^k,\\
      D_{\mathbf x}^*\Omega
          &\in P_{kb}([0,k(m_b+\delta_0)])\mathcal H_{kb}.
 \end{aligned}                                                       \tag{3}
$$
第二行由能量转移的上界。第一行先将 $L_i,L_i^*$ 配成每处的 $L_i L_i^*$，再用真空中性聚类。对任意配置可先将第一处移到原点。其余有界局域积的任一弱聚点与每一固定有界区域内的中性观测对易，故在真空扇区是标量。由对 $k-1$ 的归纳，用真空期望确定标量。每处的拟局域逼近误差可最后送零。这就无需对各对距离规定彼此比例。

用 (3) 第一向量归一化为 $\psi$，则 $\|D_{\mathbf x}\psi\|\ge\|D_{\mathbf x}^*\Omega\|$。对每个固定配置，在 $\mathcal H_c$ 上[保留其局域观测并付差荷能量](recoil.md#能量下界与逼近)，只须多付 $m_{c-kb}$ 和任意正余量。所读 $D_{\mathbf x}^*D_{\mathbf x}$ 可以先在范数下逼近为单一双锥内的中性元。因此对每个 $c$ 都有
$$
      \big\|D_{\mathbf x}P_c([0,L_{c,k}+k\delta])\big\|^2
                                  \ge \|D_{\mathbf x}^*\Omega\|^2 .
$$
右侧与 $c$ 无关，结合 (2)–(3) 即证 (1)。

## 恒源宽度的低能读法

对一枚这样的 $A$ 取
$$
   d_k(A)=\inf\left\{E:\liminf_{R\to\infty}
                 \|C_{\mathbf x}P_0([0,E])\|^2
                                   \ge(1-\eta)^k\right\}.
$$
由 (1)，
$$
    \left|\frac{d_k(A)}k-\left(m_b+\frac{m_{kb}}k\right)\right|
                                                        \le\delta .
$$
特别 $b=1$，记 $A=A_\delta$，$\eta$ 可固定，则
$$
 \boxed{\qquad
    \lim_{\delta\downarrow0}d_1(A_\delta)=2m_1,\qquad
    \lim_{\delta\downarrow0}\liminf_{k\to\infty}\frac{d_k(A_\delta)}k
        =\lim_{\delta\downarrow0}\limsup_{k\to\infty}
                    \frac{d_k(A_\delta)}k=m_1+h_* .
       \qquad}                                                       \tag{4}
$$
用的是[全荷平台公式](../current/width.md#结论)。可以不先知道 $m_1$ 的数值而定位第一枚滤波器。用固定荷的有界局域元作用真空时可见的最低能量即 $m_1$，见上面的稠密性论证。

若 $m_1>0$，平台半宽严格正等价于在这批探针上多处同时读出所需的每处能量严格大于单处的一半。若 $m_1>0=h_*$，任何 $\delta>0$ 下都能把 $k$ 处的总需求压到 $k(m_1+2\delta)$ 内，对所有足够大的 $k$ 有效，同时任何单处仍需 $2m_1-\delta$。不能将远隔的多处范数按单处范数相乘，因为测试中只给一次总能量截止，补偿荷可以共用。尚未证明原 GG 对这种共用有严格正的每处代价。
