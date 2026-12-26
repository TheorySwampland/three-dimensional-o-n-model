# 两根轴上可见的真实响应和冻结温度响应

研究推导，待复核。有限铁磁单位球面图，任意 $N\ge2$，两个零场边强表 $0\le J\le J'$。$J,J'$ 不须均匀，允许新增边和任意度数。取真边 $e=ij$，只要求
$$
          J_{ij}\ge a>0,\qquad
             \sum_k(J'_{ik}+J'_{jk})\le A .
$$
另取自旋的两根正交轴 $X,Y$，读出两张表 $q_i=X_i^2,\ p_i=Y_i^2$。令 $K^J_{ij}(q)$ 为给定 $q$ 后的 $X_iX_j$ 均值，即在强度 $J_{kl}\sqrt{q_k q_l}$ 的零场 Ising 图上用两点函数乘 $\sqrt{q_i q_j}$。$K^J_{ij}(p)$ 同理。也可固定全部坐标的平方表，条件结果相同。写
$$
 \begin{aligned}
 Z^J_e&=\tfrac12(q_i-p_i)(q_j-p_j)-2K^J_{ij}(q)K^J_{ij}(p),\\
 g_e(J)&=\langle s_i\cdot s_j\rangle_J,\qquad
     D_e(q)=K^{J'}_{ij}(q)-K^J_{ij}(q).
 \end{aligned}
$$
这里 $Z$ 是平方表上的读数。沿用[两块转动](../resample/rotation.md#二阶式)，此次只在两根轴内转动，余下维数可以任意大。

## 结论

有
$$
 \boxed{\quad
   \langle Z^J_e\rangle_J=0,\qquad
   c\langle D_e(q)\rangle_{J'}
        \le \langle Z^J_e\rangle_{J'}
        \le4\langle D_e(q)\rangle_{J'} ,
   \quad}                                                           \tag{1}
$$
其中 $c>0$ 只依赖 $N,a,A$。特别，给定任意边强速度 $W\ge0$，写 $U_W=\sum_{kl}W_{kl}s_k\cdot s_l$，无向边只计一次。点号表示 $J+tW$ 在 $t=0$ 的导数，$K$ 求导时固定表。则
$$
 \boxed{\quad
  c\langle\dot K_{ij}(q)\rangle_J
      \le\operatorname{Cov}_J(Z^J_e,U_W)
      \le4\langle\dot K_{ij}(q)\rangle_J .
   \quad}                                                           \tag{2}
$$
若只知 $J$ 满足两端强度上界，微分式中可用 $A+1$。这项协方差对全部真实增键方向都非负。这里不要求 $q,p$ 的联合律有格条件，也不需要对剩余分量使用两键正关联。

实际能量差还满足
$$
 \frac{g_e(J')-g_e(J)}N=
    \langle D_e(q)\rangle_{J'}+
             (\langle\cdot\rangle_{J'}-\langle\cdot\rangle_J)K^J_{ij}(q).
                                                                    \tag{3}
$$
所以 (1) 可以把第一项换成只读旧条件核的量，误差为两侧的常数倍。第二项仍需防止抵消。引入一个共同自由鬼点并把各同向场接到它时，(1)–(3) 保留。因为先给定鬼点方向就得到有场图，任一整体转动不变读数的期望不变。用 (1) 本身时仍在未给定鬼点方向的扩充图上计算 $p,q$，也可以再作共同 Haar 转动。

## 两份符号

给定两张平方表后，$X$ 和 $Y$ 的符号图彼此独立。把 $X_i Y_i X_jY_j$ 按此条件化，再用绕这两轴的共同旋转得
$$
         \langle(q_i-p_i)(q_j-p_j)\rangle_J
                     =4\langle K^J_{ij}(q)K^J_{ij}(p)\rangle_J .
$$
因此第一式成立。分别在两张底图上用它，再按坐标交换对称，
$$
          \langle Z^J_e\rangle_{J'}
             =2\left\langle D_e(q)
                    \big(K^{J'}_{ij}(p)+K^J_{ij}(p)\big)
                                    \right\rangle_{J'}.              \tag{4}
$$
由 Ising 的 Griffiths 不等式，$D_e(q)\ge0$，两核至多一，且
$$
 K^{J'}_{ij}(p)\ge K^J_{ij}(p)
       \ge \sqrt{p_i p_j}\tanh(a\sqrt{p_i p_j})\ge(\tanh a)p_i p_j .
$$
故只须在 (4) 中去掉权 $p_i p_j$。直接去掉没有逐表下界。

## 压低两个端点

把 $q_i,q_j$ 各乘 $1/2$，其余不变，得 $\widetilde q$。有
$$
               D_e(\widetilde q)\ge c_A D_e(q).                     \tag{5}
$$
沿 $J+t(J'-J),\ 0\le t\le1$ 积分，只须对每条被改变的边 $uv$ 证明偏导版本。记当前符号为 $\sigma$。该偏导为
$$
     \sqrt{q_iq_jq_uq_v}\operatorname{Cov}(\sigma_i\sigma_j,
                                                     \sigma_u\sigma_v).
$$
取两份独立符号，按[多腿比较](../contraction/removal.md#二腿对多腿)的同号区和异号区分解。给定两个区域，第一份在两区是独立的加倍强度零场 Ising。协方差等于两倍的如下非负期望。要求 $i,j$ 分属两区且 $u,v$ 也分属两区，再在每个区内把相应的两枚标签用该区的二点函数相连，两个二点相乘。重复点在同区给一。这直接来自两份符号的两个测试差乘积除二。

改为 $\widetilde q$ 时，两份符号联合律的密度比上下有界，因作用的变化仅涉及 $i,j$ 的星，故区划的律也如此。每区只有一个压低的点，且总是测试端点。为比较区内二点，取一般零场 Ising 的一点 $b$，入射强度 $d_l\ge0$ 且 $\sum d_l\le2A$，把这些强度同乘 $t\in[1/\sqrt2,1]$。对 $x\ne b$，二点等于
$$
      \frac{\mathbb E_*[\sigma_x\sinh(t\sum_l d_l\sigma_l)]}
           {\mathbb E_*\cosh(t\sum_l d_l\sigma_l)}
               \asymp_A\sum_l d_l\,\mathbb E_*\sigma_x\sigma_l ,
$$
其中星号为删去 $b$ 的图。下界只留一次幂，上界对每个奇数次幂 $r$ 用
$\mathbb E_*\sigma_x\prod_{k=1}^r\sigma_{l_k}
\le\sum_k\mathbb E_*\sigma_x\sigma_{l_k}$，见同一多腿比较。分母夹在一和 $\cosh(2A)$ 之间。$x=b$ 无须比较。偏导的平方根前因子也只变固定倍数，故得 (5)。

## 去掉权

在 $J'$ 的全图上固定 $i,j$ 以外的所有自旋。两处自旋的联合条件律相对于两份独立 Haar 的密度上下有界，常数只依赖 $A$。对这两份独立先验，$q_i,q_j$ 各服从 $\operatorname{Beta}(1/2,(N-1)/2)$，给定这两个数后 $p_i,p_j$ 独立，均值分别为 $(1-q_i)/(N-1),(1-q_j)/(N-1)$。将两个 $q$ 一起限在 $[0,1/2]$，则条件乘积均值有正常数下界。

$N\ge3$ 时，先验在这个半区间的限制支配 $q_i/2$ 的律乘一个正常数，由密度直接比较。于是 (5) 即给
$\langle p_i p_j D_e(q)\rangle_{J'}\gtrsim\langle D_e(q)\rangle_{J'}$。为同时包含 $N=2$，也可在上一节将两个压缩倍数分别任取 $[1/4,1/2]$，二点估计中相应减小 $t$ 的下限至 $1/2$，结论仍成立。对独立均匀倍数取平均后，压缩律在 $0<x<1/2$ 的密度至多为
$$
           4\int_{2x}^{\min(4x,1)} d\omega_N(q)/q
                             \le C_N x^{-1/2},
$$
$\omega_N$ 为上述 Beta 律。确实 $x\le1/8$ 时只积 $q\le1/2$，否则直接以全概率作界。故仍被原先验限制的常数倍支配。再由 (4) 得 (1)。取 $J'=J+tW$，有限图中直接求右导即得 (2)。
