# 两份等荷背景上的实重叠与它的正交分量

**研究推导，待复核。** 取有限连通零场铁磁 XY 图。两份独立自旋为 $z_i=e^{\mathrm i\theta_i},z_i'=e^{\mathrm i\theta_i'}$，置
$$
 Q_i=\cos(\theta_i-\theta_i'),\qquad R_i=\sin(\theta_i-\theta_i').
$$
取任意中性整数表 $P$，记
$$
    \mathcal L_P(F)=
       \frac{\langle z^P (z')^P F\rangle}{C(P)^2},\qquad
                 C(P)=\langle z^P\rangle>0.
$$
它在任意复角函数上未必是概率。以下为[实色边的偶约束](../pole/fold.md)的有源版本，保留各点振幅并给出两种符号模型的对偶式。

## 两张符号表

写 $\theta=\alpha+\delta,\ \theta'=\alpha-\delta$。按照[双定向数](../../switch/identity.md#定向数)取公共无向边重数 $m$，权为
$$
     \frac{N_{2P}(m)N_0(m)}{Z^2 C(P)^2}
                   \prod_e\frac{(J_e/2)^{m_e}}{m_e!} .
$$
其中 $Z$ 为单图配分函数。因为 $N_0>0$，每点度数都为偶。给定 $m$，$\delta$ 读数是[单层归一化泛函](../../loop/conditional.md#两个重叠场)
$$
        \mathcal L_m(F)=
          \frac{2^{\sum m_e}}{N_0(m)}
             \int F\prod_{e=ij}\cos(\delta_i-\delta_j)^{m_e}\,d\delta .
$$
写
$$
   a_i=|Q_i|,\quad b_i=\sqrt{1-a_i^2}=|R_i|,\quad
   \tau_i=\operatorname{sgn}Q_i,\quad
   \varepsilon_i=\operatorname{sgn}R_i,\quad
   H(s)=\tfrac14\log\frac{1+s}{1-s}\quad(0<s<1).
$$

$a$ 的边缘是概率，以下可固定 $m,a$。两个符号表各自有真概率律。对 $s$ 取 $a$ 或 $b$，令 $\pi_s$ 是顶点符号 $\eta_i$ 与各有标号边副本上的符号 $\sigma_e$ 的联合律，权正比于
$$
       \prod_i \mathbf1_{\{\prod_{e\ni i}\sigma_e=1\}}
             \exp\!\left(\sum_{i,e\ni i} H(s_i)\eta_i\sigma_e\right).
                                                                    \tag{1}
$$
再记 $\pi_s^B$ 为把 $B$ 上的约束右侧换成 $-1$ 后的**未归一**权，除数保持为 (1) 的配分函数。允许它为零。若 $U$ 是点集，写 $\eta_U=\prod_{i\in U}\eta_i$。有
$$
 \boxed{\qquad
   \mathcal L_m(\tau_U\varepsilon_V\mid a)
              =\pi_a^V(\eta_U)=\pi_b^U(\eta_V).
 \qquad}                                                           \tag{2}
$$
左侧表示对 $a$ 的有界 Borel 权积分所得的密度。特别 $\tau$ 按 $\pi_a$，$\varepsilon$ 按 $\pi_b$，对于 $0\le F=F(a)$，
$$
  0\le\mathcal L_P(F\tau_U)\le\mathcal L_P(F),\qquad
  0\le\mathcal L_P(F\varepsilon_V)\le\mathcal L_P(F).
$$
因此 $Q$ 或 $R$ 任取一张实表都有正概率律。也可由整组 $\delta$ 同转 $\pi/4$ 看出两者同律。

**证明。** 将每条 $\delta$ 边副本展开为余弦色或正弦色，分别记 $+1,-1$。固定 $a$ 后，$\tau_i$ 和 $\cos\delta_i,\sin\delta_i$ 的两个符号在 Haar 先验下独立公平。插入 $\varepsilon_V$ 使正弦色度数在 $V$ 上恰为奇，余弦色同样。边端幅度为 $\sqrt{(1+a_i\tau_i\sigma_e)/2}$，提出只依赖 $a_i$ 的正因子后即 (1)。这给第一等号。

为得第二等号，对每个约束写出 Fourier 和，引入 $d_i\in\{0,1\}$，在 $V$ 上另有因子 $(-1)^{d_i}$。每个入射对 $(i,e)$ 的指数去掉双曲余弦，展开成 $1+\tau_i\sigma_e\tanh H(a_i)$，用 $n_{ie}=0,1$ 指示选项。对 $\sigma_e$ 求和要求对 $e=ij$ 有
$$
               n_{ie}+d_i=n_{je}+d_j=:\omega_e\pmod2.
$$
对 $\tau_i$ 求和后，因每点总度偶，$\sum_{e\ni i}\omega_e=\mathbf1_{\{i\in U\}}$ 模二。剩下的权为
$$
        \prod_{i,e\ni i}(\tanh H(a_i))^{\mathbf1_{\{\omega_e\ne d_i\}}}.
$$
由 $-\tfrac12\log\tanh H(a_i)=H(b_i)$，取符号 $(-1)^{d_i},(-1)^{\omega_e}$ 就是 $\pi_b^U$，与插入无关的常数由空集等式消掉。这证明 (2)。两式中的任一有缺陷表仍是非负测度，但 $\eta_U$ 自身可变号。没有从中得到两张符号表的正联合律。

## 一个不损失体积的二点比较

固定 $m,a$，写 $P_{xy}=\pi_a(\eta_x\eta_y)$、$S_{xy}=\pi_b(\eta_x\eta_y)$。则
$$
 0\le P_{xy},S_{xy}\le1,\qquad
 \left|\mathcal L_m(\tau_U\varepsilon_V\mid a)\right|
             \le\min\{\pi_a(\eta_U),\pi_b(\eta_V)\}.
                                                                    \tag{3}
$$
非负性对单表可由 (2) 取另一表的总质量，上界用 $\pi_a^V,\pi_b^U$ 的非负性。

在 $P=p(x-y)$ 取 $p\ge1$，写 $k_p=C(p(x-y))$，$k_{-j}=k_j$。由共同转动 $\delta$ 的对称性，
$$
 \boxed{\qquad
       \mathbb E[a_xa_y P_{xy}]
             =\mathbb E[b_xb_y S_{xy}]
             =\frac{k_{p+1}k_{p-1}}{2k_p^2}.
 \qquad}                                                           \tag{4}
$$
其中期望取前述 $m,a$ 的概率。两份物理图的相对角加一枚 $\pm1$ 荷即得最后一项。两种关联均在同一组边重数和振幅上计算。

还能只用 $Q$ 两点给出带余项的界。对 $j\ge1$ 置 $c_j=k_{p+j}k_{p-j}/k_p^2$，则 $(Q_x,Q_y)$ 对独立反正弦律的密度为
$$
        1+2\sum_{j\ge1} c_j T_j(Q_x)T_j(Q_y),
                   \qquad T_j(\cos t)=\cos(jt).
$$
由转角平均得到系数，固定图的系数有阶乘尾，故在闭正方形上连续。代入 $(1,-1)$ 并用 $c_j$ 递减，得
$$
                  c_1\le \tfrac12+c_2 .                             \tag{5}
$$
递减性用单荷序列 $k_j$ 的对数凹性。对于 $p=2$，$c_2=k_4/k_2^2\le k_2/k_1^2$，因为 $k_4/k_2^2\le k_3/(k_1 k_2)$ 且 $k_3 k_1\le k_2^2$。因此在三维临界零场全格自由态
$$
            \gamma_2^2\le\tfrac12+O(|x-y|^{-\epsilon})
$$
由[普通臂幂降](../drift/cone.md)，$\gamma_2$ 如[分端比较](third.md)。这只是数值上界。若能利用 (4) 在相隔的壳层之间迭代一个严格小于一的系数，才会得到所需的幂降。
