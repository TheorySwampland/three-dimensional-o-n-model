# 同一类弱叶同时给出无迹和迹的两种响应

**研究推导，待复核。** [带号场树反例](tree.md)中的两类叶可以合成一类，所有有权点的根距离、磁窗权、张量权和单点场都相同。每个点的二荷响应对一荷响应的平方都是小量。仍然用到无界度的一个根点。

保持该文 $p=k+1,\ k\ge2,\ N>k$、小 $J$、$P,a_1,a_2$ 和长度 $d+1$ 的长链。令
$$
          \epsilon_d=(a_2/a_1^2)^d,\qquad
          H=d,\qquad
          n=\lceil H^2 a_2^{-2d}\epsilon_d^{-1/2}\rceil.
$$
在根处用场 $-H$，只接 $n$ 条长链，不接普通叶。记
$$
        b=\frac{2 a_1(1-a_2)}{p(p+2)},\qquad
        \alpha_d=\frac{2a_2}{N b}(a_2/a_1)^d .
$$
在每条链端点用 $\alpha_d$，前一个位置用[消去一阶](tree.md#在一条长链上抵消磁场的一阶项)的 $\beta(\alpha_d)$，其余场为零。仅在各端点取
$$
             f_i=\frac{\sqrt H}{n a_1^{d+1}},\qquad
             h_i=\frac{H}{n a_2^{d+1}}.
$$
则[恢复式 (1)](tree.md)成立，每点 $c_i=\operatorname{Cov}((M^1)^2,x_i)>0$。根点的标量记为 $z$，整个根方向为 $u=(U,z)$。

## 两种传递的定标

由于 $L(s)=e^{\beta s_x}P[e^{\alpha w_x}](s)=1+O(\alpha^2)$，归一后的一阶系数精确为零，故根消息为 $1+O(\alpha_d^2 a_2^d)$。这里及以下使用[算子的分解 (4)](tree.md#边传递的两个不同特征值)。所有消息的乘积一致趋于一，因
$$
              n\alpha_d^2 a_2^d=O(H^2\epsilon_d^{1/2})\to0 .
$$
根的极限仍是 $(\sqrt H U,H(1+z))\to(G,|G|^2/2)$，$G$ 标准 $k$ 维高斯，含一切固定矩。

记 $w$ 为任一末端自旋。没有末两点的场时，$\mathbb E[w_a\mid u]=a_1^{d+1}U_a$，角二次项的响应为 $a_2^{d+1}$。对 $1\le a,b'\le k$，加入该场后有
$$
 \begin{aligned}
      \mathbb E[w_a\mid u]
        &=a_1^{d+1} U_a+O(\alpha_d a_1^d),\\
      \mathbb E[w_a w_{b'}\mid u]
        &=b_{0,d}\delta_{ab'}
             +a_2^{d+1} U_a U_{b'}
             -\frac{2a_2^{d+1}}N z\,\delta_{ab'}
             +O(\alpha_d a_2^d+\alpha_d^2 a_1^d).
 \end{aligned}                                                       \tag{1}
$$
第一式由旋转对称没有常数项。第二式中将 $\alpha=0$ 的完整二次响应先分出来，剩余函数连同每个固定阶的 $\alpha$ 导数一致有界。一阶球谐系数为 $-b\alpha_d+O(\alpha_d^2)$，见所引文 (5) 的导数。去掉常数和一次后，余项的二阶范数为 $O(\alpha_d)$，经过 $d$ 步至多付 $C\alpha_d a_2^d$。分母 $1+O(\alpha_d^2a_2^d)$ 的误差也可吸收。

故给定根，$M,S$ 的均值分别为
$$
             \sqrt H U,\qquad C_d I_k+H U U^{\mathsf T}
                                 -\frac{2H}N(1+z)I_k
$$
加上一致指数小的误差。任一固定有限阶条件中心矩同样指数小，由独立性及
$$
            \sum h_i^2=O(\epsilon_d^{1/2}),\qquad
            \sum f_i^2=O(H/(n a_1^{2d})) .
$$
因此得到所需恢复。对 $c_i$，沿用[协方差的证明 (6)](tree.md#协方差的符号)。长链上第 $j$ 点标量坐标的条件均值导数为 $a_1^j(1+O_J(\alpha_d))$。用两份独立的根标量作差，得
$$
    \operatorname{Cov}\big(\mathbb E[(M^1)^2\mid u],
                                      \mathbb E[x_i\mid u]\big)
                                      \gtrsim a_1^j/H.
$$
给定根后，先将本链的磁端从 $M$ 中扣掉，条件协方差至多 $O(H/(n a_1^d))=o(a_1^{d+1}/H)$，故仍为正。根处直接用 $j=0$ 即得。

## 单点的相对读数

置 $W=M^1+\mathrm iM^2$，$w_+=w_1+\mathrm i w_2$，下标为坐标编号。由末端的对称性和已证的恢复，
$$
       \langle w_+\bar W\rangle\sim \frac{2 a_1^{d+1}}{\sqrt H},
       \qquad
       \langle w_+^2\bar W^2\rangle\sim \frac{8 a_2^{d+1}}H .
$$
两式只须用 $n f_i$、$n h_i$ 分别乘回到极限磁二阶和四阶矩。因此所有端点同时满足
$$
            \frac{\langle w_+^2\bar W^2\rangle}
                      {2\langle w_+\bar W\rangle^2}
                  \sim (a_2/a_1^2)^{d+1}\to0.
$$
这里的二荷损失有指数速度。上述选择下，若 $b_d=a_2^{d+1}/H$，则 $n b_d^2\asymp\epsilon_d^{-1/2}$。若只要求根消息总误差为 $o(H^2)$ 以便再调根场消去斜率，则同样的充分条件也用到了 $n b_d^2\epsilon_d=o(1)$。因此还未由这种独立长链构造匹配二荷相对损失只有次幂速度、而 $n b_d^2$ 按正幂增长的情形。
