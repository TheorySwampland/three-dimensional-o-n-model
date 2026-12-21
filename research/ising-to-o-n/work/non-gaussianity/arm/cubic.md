# 非负实稳定三次式的圆周极化

**研究推导，待复核。** 取任意有限零场铁磁 XY 图，$Y_i=e^{\mathrm i\theta_i}$ 为给定点集 $S$ 上的自旋，记 $H_{ij}=\mathbb E Y_i\bar Y_j$。图内其余自旋都允许保留，$H$ 是全图二点的限制。实稳定指全部变量取开上半平面值时多项式不为零。

令
$$
     P(t)=\sum_{i,j,k\in S} p_{ijk} t_i t_j t_k
$$
为非零、非负系数的实稳定齐次三次式，$p$ 取对称表，每个有序三元组计一次。若 $|a_{ijk}|\le D p_{ijk}$，则
$$
 \boxed{\qquad
    \left\|\sum_{ijk}a_{ijk}Y_iY_j\bar Y_k\right\|_2
                        \le D\sqrt6\,e^3\,\|P(Y)\|_2 .
       \qquad}                                                     \tag{1}
$$
把共轭位置统一改到另一个指标，或者所有单项式都不取共轭，同样成立。常数与图、点集大小、系数及温度无关。这里的平均很重要，未主张复平面逐角比较。

## 两次配对

对实非负向量 $\alpha$，记 $\operatorname{cap}_\alpha(Q)=\inf_{t>0} Q(t)/t^\alpha$，简称 $\operatorname{cap}(Q)$。用 [Anari–Oveis Gharan 的内积下界，见 Gurvits–Leake 定理 4.8](https://arxiv.org/pdf/1804.04351#page=22)。对非负系数的两个实稳定多项式，若 $\sum_i\alpha_i=3$，则
$$
            P(\partial) Q(0)
         :=\sum_\nu \nu!\,[t^\nu]P\,[t^\nu]Q
          \ \ge\ e^{-3}\alpha^\alpha
                  \operatorname{cap}(P)\operatorname{cap}(Q).
                                                                    \tag{2}
$$

定义
$$
  Q(u)=\mathbb E (u^{\mathsf T}Y)^3\overline{P(Y)},\qquad
  F(u,t)=\mathbb E (u^{\mathsf T}Y)^3(t^{\mathsf T}\bar Y)^3 .
$$
$Q(u)$ 实稳定，$F(u,t)$ 固定 $u>0$ 时作为 $t$ 的多项式也实稳定。两者的系数非负，来自铁磁 Fourier 展开。为证第一种稳定性，把 $(u^{\mathsf T}Y)^3$ 换成 $3!\exp(u^{\mathsf T}Y)$，总荷筛选后不变。与[两出口铅笔的实稳定逼近](../../embedding/association/port-circle.md#一个两变量行列式)一样，边的两个指数分别用线性因子的幂逼近，每个源指数用 $(1+u_i Y_i/m)^m$ 逼近。把全部自旋变量取在开下半平面，$u$ 取在开上半平面。各边上的两个自旋之比和 $u_iY_i$ 都不能是负实数，$P(1/Y)$ 也不为零。清分母后对自旋变量抽取积分指定的次数，保持稳定或得零。送 $m\to\infty$，有限图上系数收敛，且 $Q$ 不恒为零。对第二种稳定性先把 $P$ 取为一个非负线性式的立方，再用共轭对称交换 $u,t$。这里不需要 $F$ 联合实稳定。

先对 $P,Q$ 用 (2)，再对 $P,F(u,\cdot)$ 用 (2)，得
$$
 \begin{aligned}
  (3!)^2\,\mathbb E|P(Y)|^2
  &\ge e^{-6}\alpha^{2\alpha}\operatorname{cap}(P)^2
                    \inf_{u,t>0}\frac{F(u,t)}{u^\alpha t^\alpha}\\
  &\ge e^{-6}\alpha^{2\alpha}\operatorname{cap}(P)^2
                    \inf_{v>0}\frac{(v^{\mathsf T}H v)^3}{v^{2\alpha}} .
 \end{aligned}                                                       \tag{3}
$$
确实，$P(\partial)Q(0)=3!\,\mathbb E|P(Y)|^2$，第二次配对得到 $3!\,Q(u)$。由于 $F$ 系数非负且对称，在对数坐标取中点，
$F(u,t)\ge F(\sqrt{ut},\sqrt{ut})$，平方根逐点取。最后对 $|v^{\mathsf T}Y|^2$ 用 Jensen。

## 选择指数

先假设 $P$ 每个三次单项式的系数均正。一般情形可用 $P(t+\epsilon(\sum_i t_i)\mathbf1)$ 逼近，仍实稳定，且逐项系数上界保留。存在 $b>0$，记 $m=H b$，使
$$
 b^{\mathsf T}H b=1,\qquad
                    \nabla P(m)=3P(m)b .                            \tag{4}
$$
在概率单纯形将 $b$ 送至 $\nabla P(H b)$ 的一范数归一化。由于 $H$ 非负且对角为一，映射连续、值严格正。取 Brouwer 不动点，再按二次型归一，Euler 恒等式确定倍数。

取 $\alpha_i=3b_i m_i$。则 $\sum\alpha_i=3$，且 (3) 中 $\operatorname{cap}(P)$ 在 $m$ 取到，末项下确界在 $b$ 取到。两式都由对数坐标下的凸性和 (4) 的驻点条件得到。故
$$
             P(m)\le \frac{3!e^3}{3^3}\,\|P(Y)\|_2 .               \tag{5}
$$

对 $t\ge0$，由实稳定性 $P(m+s t)/P(m)$ 在变量 $s$ 上只有非正实根，常数项为一。先取 $t>0$，再取极限即可。用一次项 $3b^{\mathsf T}t$ 控制三个线性因子的最高次项，得
$P(t)\le P(m)(b^{\mathsf T}t)^3$。将 $t$ 取为 $e_i/b_i+e_j/b_j+e_k/b_k$，给定有序读数的六个排列都可保留，重合指标按位置计数。于是
$$
            p_{ijk}\le \frac{3^3}{3!}P(m)b_i b_j b_k
                     \le e^3\|P(Y)\|_2\,b_i b_j b_k .             \tag{6}
$$
展开 (1) 中的平方范数，按 Fourier 期望非负代入 (6)。每项有三枚正腿、三枚负腿，使用[复 Wick 上界](../../large-charge/feedback.md#一个指定端头的配对)后至多得到 $3!(b^{\mathsf T}H b)^3=6$ 乘公共平方系数。这证明 (1)。若逐项选择不同符号排列，亦可把实高斯的全部配对作为上界，将常数中的 $\sqrt6$ 换成 $\sqrt{15}$。
