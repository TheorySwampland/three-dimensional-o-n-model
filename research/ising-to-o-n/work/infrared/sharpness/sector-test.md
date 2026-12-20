# 闭合球谐矩阵的单调检验和两条支路的障碍

以下考察[单环热缝](discrete-loop.md)的矩阵方法。$N=d+1\ge3$。先说明其中的谱假设可以减弱，再给出在一般图上直接递推这些矩阵时的障碍。

## 只须半正定单调

在[预解式记号](discrete-loop.md#闭合与无穷小时间)下，若 (2)–(4) 的恒等式成立，则对式 (8) 的证明可以把式 (5) 的共同预解式假设改为
$$
                    P_l\succeq P_{l+1}\succeq0 .
$$
确实写 $B_j=P_j-P_{j+1}$ 和 $B_\infty=\lim_lP_l$。有
$$
           P_l=\sum_{j\in\mathbb N\cup\{\infty\}}
                           \mathbf1_{\{l\le j\}}B_j .
$$
在谱行和证明中取 $r_l(j)=\mathbf1_{\{l\le j\}}$ 以及原子矩阵测度 $M(j)=B_j$ 即可。质量有限，标量函数关于 $l$ 不增，所以同样有 $W(j,k)\ge0$，行和余项仍然非负。这里不保证严格性，常数核对应的无穷远项也可以有质量。

## 直接递推

给任意两个相连端点 $p,q$ 的零场图。写 $\Pi_l$ 为在一取值一的带状球谐，定义
$$
   h_l=\langle\Pi_l(C_{pq})\rangle,\quad
   a_l=h_{l+1}/h_l,\quad
   M_l(i,j)=\frac{\langle C_{ij}\Pi_l(C_{pq})\rangle}{h_l}.
$$
令 $\gamma_l=(l+N-2)/(2l+N-2)$，$\mu_l=1-\gamma_l$。自然的尝试是从 $K_0=M_0$ 逐级定义
$$
 \gamma_l K_l
       =M_l+\mu_l\left(K_{l-1}-
            \frac{u_{l-1}v_{l-1}^{\mathsf T}+v_{l-1}u_{l-1}^{\mathsf T}}
                 {a_{l-1}}\right),\quad
 u_l=K_l e_p,\quad v_l=K_l e_q.                                     \tag{1}
$$
端点两行组成的主块恒为对角一、非对角 $a_l$，由 $\Pi_l$ 的三项递推即可验证。对路径，$K_l$ 正好是沿路相邻特征值比的乘积核，见[单环端点分解](../../dimer-hit/cubic/cycle-matrix.md#余下的端点矩阵)的同弧计算。进一步仿照路径作闭合
$$
                  P_l=\frac1{2l+d}
                     \left[K_l+\frac{u_l v_l^\mathsf T+v_l u_l^\mathsf T}
                                                {1-a_l}\right].      \tag{2}
$$
这使 $P_l$ 的两个端点行相同。下例说明即使只有两条并联支路，$P_2$ 也可能不定。

## 四点例

取四个点 $p,q,i,j$，路径 $p,i,q$ 的强度为 $s,\epsilon$，路径 $p,j,q$ 的强度为 $\epsilon,s$。固定 $s>0$，送 $\epsilon\downarrow0$。记 $a,b$ 为强度 $s$ 的单边一次、二次球谐特征值，均已用零次归一化。由[球谐次序](../../longitudinal-zero/terminal.md#任意两端图的角核与球谐次序)，$0<b<a^2$。

给定端点方向 $P,Q$ 和 $x=P\cdot Q$，先用两条 $s$ 边的已归一化条件律。$i$ 点的条件均值为 $aP$，条件二阶矩为 $(1-b)I/N+b PP^\mathsf T$，$j$ 点交换两端。写 $\tau=(1+d b)/N$。加上两条弱边后的条件总质量为
$$
      1+2a\epsilon x+\epsilon^2[(1-b)/N+(a^2+b)x^2]+O(\epsilon^3).
$$
从而 $h_1\sim 2a\epsilon/N$，
$h_2\sim 2(a^2+b)\epsilon^2/[N(N+2)]$，
$a_1\sim(a^2+b)\epsilon/[a(N+2)]$，并且 $a_2=O(\epsilon)$。最后一步用 $h_3\le h_1^3$。

对三种插入写出同一未归一化条件积分的一阶项：
$$
 \begin{array}{c|cc}
     &\epsilon^0&\epsilon^1\\ \hline
 C_{pi}&a&(\tau+a^2)x\\
 C_{qi}&a x&(1-b)/N+(a^2+b)x^2\\
 C_{ij}&a^2 x&2a[(1-b)/N+b x^2] .
 \end{array}
$$
对 $x$ 用 $\Pi_1,\Pi_2$ 积分后，(1) 逐行给
$$
 u_1(i)=v_1(j)=\frac{a^2+b}{2a}+O(\epsilon),
 \quad v_1(i)=u_1(j)=O(\epsilon),\quad K_1(i,j)=O(1).
$$
例如第一项由
$\gamma_1 u_1(i)=M_1(p,i)-\mu_1 M_0(q,i)/h_1$
及 $M_1(p,i)\to(\tau+a^2)/(2a)$ 得到。又 $M_1(i,j)$ 的 $1/\epsilon$ 系数是 $a/2$，与 (1) 中扣掉的秩二项首项相消。$K_1(i,i),K_1(j,j)$ 同样有界。

$M_2(p,i)=O(1)$，而 $M_2(q,i)=1/\epsilon+O(1)$。递推第二次时
$\mu_2 u_1(i)/a_1$ 恰好抵消后者的首项，故 $u_2(i),v_2(i)$ 及交换两点后的各项都有界。内点两个对角元 $K_2(i,i),K_2(j,j)$ 也有界。可是
$$
 \begin{aligned}
   \gamma_2 K_2(i,j)
      &=\frac1\epsilon\left[\frac{2a b}{a^2+b}
                       -\frac{a^2+b}{2a}\right]+O(1)\\
      &=-\frac{(a^2-b)^2}{2a(a^2+b)\epsilon}+O(1).
 \end{aligned}
$$
因此 (2) 的 $P_2$ 在这两点上已经不定。这里仅排除将路径公式直接逐次数延拓到两支路的证明，没有说明真实的热缝矩阵或两键协方差为负。
