# 用带指数权的端点叠加校准热位移

**研究推导，待复核。** [单带重复法](product.md)对每个传播距离给出一个试探态。直接叠加一批不同起点、终点，能把增益和冻结磁化率放进同一公式。这样比较真实磁荷率与一次**明确的冻结温度移动**，无需预设冻结质量在临界附近的导数或谱底原子的连续性。

## 小剂量和目标指数

沿用 $c_0\le c<c_\chi$、$m=\min\{1,M(c)\}$ 及冻结 $H_j=H_j(c)$ 的记号。给定
$$
       0<s\le a_0 \frac{m^4}{\log(2/m)},\qquad
       \Phi_c(\alpha)=\sum_{j\ge0} e^{\alpha j}H_j,\quad 0\le\alpha<M .
$$
取固定充分大的 $D$，令 $\alpha=\alpha(c,s)$ 由
$$
                 \Phi_c(\alpha)=\frac{D}{m^{5/2}s}                 \tag{1}
$$
唯一确定。$a_0$ 充分小，所有固定常数可依赖 $c_0$。存在 $a_1>0$，使
$$
 \boxed{\qquad
     0<\alpha< M(c+a_1 m^{5/2}s),\qquad
       M(c)-\alpha\ge a_1 m^{5/2}s\,A(c).
       \qquad}                                                     \tag{2}
$$

确实 $\Phi_c(0)\le C/m^2$，$e^{Mj}H_j\in[A(c),C/m]$，故 (1) 可解。记 $\xi=M-\alpha$，则
$$
        D^{-1} A(c) m^{5/2}s\le 1-e^{-\xi}
                       \le C D^{-1} m^{3/2}s .
                                                               \tag{3}
$$
这给第二式。对第一式，在任意有限自由图上记
$$
       U(x)=\max_{u}\sum_v e^{\alpha(v_2-u_2)}G_{c+x}(u,v).
$$
[逐边导数上界](slope.md#一条边的上下导数)乘该指数求和，权在两腿和插入边间分解，得 $U(x)\le U(0)+C\int_0^x U(y)^2dy$，其中 $C$ 吸收一步 $e^\alpha\le e^{1/(2c_0)}$。又 $U(0)\le 2\Phi_c(\alpha)$。故 $x=a_1m^{5/2}s$、$a_1$ 足够小时，所有有限图的 $U(x)$ 都至多 $4\Phi_c(\alpha)$。送自由耗尽，由反射和整层下界 $H_j(c+x)\ge e^{-M(c+x)j}$ 即得 $M(c+x)>\alpha$。严格说，先由可和性知 $c+x<c_\chi$ 再用整层下界。此论证只需单个冻结温度的谱函数。

## 两个传播距离可以独立

令 $\mathscr L=\log(2/(sm))$，取
$$
      h=\lceil A\mathscr L/m\rceil,\quad k=4h,\quad
      r_0=\lceil 4h+C_0 m^{-2}\rceil,\quad
      N=\lceil (sm)^{-5}\rceil,\quad W=\lceil(sm)^{-10}\rceil .
                                                               \tag{4}
$$
$A,C_0$ 固定且充分大，最后取 $a_0$ 小，保证 $hs\le a m^3$。为看出一致性，$s\log(2/(sm))$ 在所给范围递增，代入上端得到至多 $C a_0(1+\log(1/a_0))m^4$。

取横向带形状及方圈矩阵 $B$ 同[单带定理](slab.md#定理)。若两层时间为 $-i,j$ 且 $r_0\le i,j\le N+k$，用 $F_s(i,j)$ 表分别在两层 $Q_W^\perp$ 上的 $z_{cI+s B}$ 和除以 $V_W$。则有
$$
       F_s(i,j)-F_0(i,j)\ge a_2 m^{5/2} s h H_i H_j .              \tag{5}
$$
说明[离散热核证明](heat.md)对不等时距的用法。在 $P$ 的支撑层改取 $\mathcal H_t=H_{i+t}H_{j-t}$。两次带内层和 (2)、(4) 分别支付这两个时差。过点流仍在 $x,y$ 之间，两个差均按各自时差用 $H_{l-1}-H_{l+1}\ge 2\sinh(M)H_l$。横截面截断只需 $W\ge20\max(i,j)$。时移比较用 $i,j\ge C_0m^{-2}$，故[热核估计 (2)–(7)](heat.md#高斯平均和净流)的全部常数一致。于是直接得到
$$
      \partial_s F_s(i,j)
            \ge a_3m^{5/2}\sum_{|t|\le h/4} H_{i+t}H_{j-t}.
$$
右端和式至少为 $a_4 h H_i H_j$，因为 $t\mapsto H_{i+t}H_{j-t}$ 对数凸，将 $t,-t$ 合并。积分即为 (5)。$F_0(i,j)=H_{i+j}^{W}$ 只依赖总时差，并且 $0\le H_l^W\le H_l$。

## 一份试探态的收益

记 $S_t$ 为[横向磁窗](product.md#带荷的倍增)，$P_j$ 是放在 $(j-\tfrac12)k$ 的正角乘子，$p_0$ 为其冻结真空均值。定义
$$
     \Psi=\sum_{i=r_0}^N e^{\alpha i} S_i,\qquad
     A_b=\left\langle\sum_{i=r_0}^N e^{\alpha i}\overline{S_{-i}}
                  \left(\prod_{l=1}^b P_l/p_0\right)
                    \sum_{j=r_0}^N e^{\alpha j} S_{bk+j}\right\rangle .
$$
此处 $b$ 为带数。记 $\Phi=\Phi_c(\alpha)$。有
$$
       A_0\le (N+1)\Phi,\qquad e^{\alpha k}A_1\ge A_0+k\Phi .
                                                               \tag{6}
$$
第一式对每个固定 $i$ 按 $i+j$ 求和。对第二式，$A_1$ 的各项对应 $F_s(i+k/2,j+k/2)$，因只有一条带，恰已用 $p_0$ 归一。先取其中的 $F_0$，乘 $e^{\alpha k}$ 后将 $j$ 移为 $j+k$。这样与 $A_0$ 相比，至多丢掉开头 $k$ 个 $j$，每一项对 $i$ 求和至多 $\Phi$。用 (5) 估计增益部分，得到
$$
      e^{\alpha k}A_1-A_0
         \ge -k\Phi
            +a_2m^{5/2}s h
                  \left(\sum_{l=r_0+k/2}^{N+k/2}
                                e^{\alpha l}H_l\right)^2.
$$
括号至少为 $\Phi/2$。确实开头尾项至多 $C(r_0+k)/m$，由 (1)、(4) 及 $a_0$ 小可使其少于 $\Phi/4$。另一端按 (3) 得上界 $(C/m)e^{-\xi N}/(1-e^{-\xi})$，同样足够小。$D$ 取大使 $a_2D/4\ge8$，由 $k=4h$ 得 (6)。这里 $D$ 可先固定，因为 (5) 下界常数与 $D,A$ 无关。

## 重复与真实荷比的下界

令 $J_b$ 为 $b$ 个相同时间带的全部方圈，$C_b=cI+sT_{J_b}T_{J_b}^\mathsf T$。写
$$
     \mathcal F_b=V_W^{-1}\!\!
       \sum_{i,j=r_0}^N e^{\alpha(i+j)}
       \sum_{x_\perp,y_\perp\in Q_W^\perp}
         z_{C_b}\big((x_\perp,-i)-(y_\perp,bk+j)\big).
$$
由[过点反射倍增及真空分离 (3)、(5)](product.md#真空代价逐带分离)，同样取 $\Psi$ 代替单层磁窗，有
$$
   \mathcal F_b\ge A_0 e^{-2b\epsilon}(A_1/A_0)^b,\qquad
         \epsilon\le C(1+W)^2(1+h)^3 e^{-a m h}
$$
对 $b$ 为二的幂成立。注意这里只用该页局部带间距 $k=4h$ 的证明，其余参数均改用 (4)。$A$ 充分大则 $2\epsilon\le k/(8(N+1))$。按 (6) 和 $k/(N+1)<1$ 得
$$
        \boxed{\qquad
           \mathcal F_b\ge A_0
              \exp\left\{bk\left(-\alpha+\frac1{4(N+1)}\right)\right\}.
           \qquad}                                                \tag{7}
$$
正余量专为真实跳跃的[坏链损失](random.md)所留。端点权 $e^{\alpha i}$ 可很大，但在本层及所选 $N$ 上先固定，再令带数趋于无穷。
