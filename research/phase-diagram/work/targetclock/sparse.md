# 同一组稀疏星的真实正向响应

研究推导，待复核。用[三访中点](middle.md)的有限图，允许 $N=3,4$；在格上用[观测盒](window.md)的 $D,x,y,s,t,R$。令 $H_i=\int T_i\,d\mu_{xy}$，$M=\sum_{i\in D}H_i$，初态 $q=1$。对 $i\in D$ 取独立参数 $p$ 的 Bernoulli 数 $\eta_i$，$D$ 外取零。令 $q_i(a)=1+a\eta_i$，因而所有实际键只会增大。按下标 $a$ 在新图上读
$$
                 Y_\eta(a)=\sum_{i\in D}\eta_i H_i(a)/q_i(a).
$$
这里须注意除以平方半径后一访是命中率乘桥质量及固定数。下文采用**未除平方半径**的时间量
$$
                 Z_\eta(a)=\sum_{i\in D}\eta_i H_i(a).
$$
若 $p\le c/(1+m_t)$，则对所有充分大周期，
$$
  \boxed{\qquad
         \mathbb E_\eta Z_\eta'(0)\ge c' p M,\qquad
         \mathbb E_\eta |Z_\eta'(0)|\lesssim p M.
       \qquad}                                                     \tag{1}
$$
特别可找出一组 $\eta$，其 $Z_\eta(0)>0$ 且 $Z_\eta'(0)\gtrsim Z_\eta(0)$。

核对对角项。因两外腿不在根点 $i$，根处实际二荷含一份显式的 $q_i$，其余为根点钉住后两枚同号外腿的期望乘固定正常数。由[指定外腿位置的星伸缩 (7)](../doubling/upper.md#指定外腿的位置)，$\partial_{q_i} H_i\ge(1+c') H_i$，上界为 $2 H_i$，常数统一。非对角项由[一访的导数 (2)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/slope.md#普通两点和一枚标记)给
$$
             \sum_{i,j\in D}|\partial_{q_j} H_i|
                  \lesssim \int T_D^2\,d\mu_{xy}
                  \lesssim m_t M ,
$$
末步用[远处小盒的无条件矩 (1)](../../../ising-to-o-n/work/non-gaussianity/onset/visit.md#远处小盒)。非对角项乘 $p^2$，对角乘 $p$ 即证。事实上 (1) 的正下界也对 $Y_\eta'(0)$ 成立，因为显式 $q_i$ 的贡献扣除后仍剩固定正余量。

进一步选 $p=c/(1+m_t)$。每个 $H_i$ 在 $D$ 上可比于 $M/|D|$，由上述小盒的一访逐点式。故 $\mathbb E_\eta Z_\eta(0)^2\lesssim p^2 M^2$，因为 $p|D|$ 有正下界。由 Paley–Zygmund 及独立点数的期望，可让 $Z_\eta(0)\asymp p M$ 且所选点数 $\asymp p|D|$。要使这个选择还保留正导数，注意在充分大 $t$ 上 $b_t\to0$，所以对固定 $c$ 有 $p|D|\to\infty$，$Z_\eta(0)/(p M)$ 及所选点数除以 $p|D|$ 的方差都趋零。先取 $c$ 足够小，以 Markov 使非对角绝对和不超过 $c'pM/4$ 的概率至少 $3/4$，再取 $t$ 充分大，三项要求可同时满足。这里的下界只针对实际改动点的过点部分，不涉及完整普通桥的绕行权。
