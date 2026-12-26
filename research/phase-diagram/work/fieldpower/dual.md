# 非零被动场与归一化传输系数的平方下界

研究推导，待复核。在[按轴记数](wick.md)的模型中把实场改为 $f X+f Z$，其中 $Z$ 是所选被动轴，$f=h/\sqrt2$。$M=M(h)$ 仍沿原模型真实场方向读取。取固定 $3\beta<t_0<t_1$，$\mathcal E$ 仍为这段时间的均匀平均。$C_k(i)$ 是给定细表后的活动 $XY$ 模型的 $k$ 次谐波，$L_k(i,j)=\langle \Im(z_i^k) Y_j\rangle_n/k$，$Y_j$ 在此定义中指自旋第二坐标。

## 给所选高斯轴加均值

在[细表律 (1)](wick.md#分开的次数)中将所选轴的高斯均值改为 $f\mathbf1$。其余轴仍取中心高斯。保持 $P_b,Z(b),T_{ij},K_{ij}$ 的定义，改用
$$
    s_i=\frac{\mathbb E_G[g_i P_b]}{Z(b)},\qquad
    y_i=\frac{\mathbb E_G[\partial_i P_b]}{Z(b)},\qquad
    W_i=f+\sum_l C_{il}(t_0)y_l .
$$
于是 $f\le W_i\le s_i\le(t_1/t_0)W_i$，由高斯分部还有
$$
         s_j=f\sum_i T_{ij}=f+\sum_l C_{jl}(t)y_l,\qquad
         \mathbb E_t[y_i F]=\mathbb E_t[s_i R_i F_{+i}] .
$$
$+i$ 仍只给所选被动轴的第 $i$ 个次数加一。[两个传输式 (3)](wick.md#反向的两种次序)都成立。事实上用 $\partial_i P_b$ 先降一次后，对剩余 $g_i$ 作分部，未被配出的项直接贡献场 $f$，正是原来把一根横轴路径在任意末端补上场强的总和。

同样 $s_i$ 恰为当前细表上回收[活动前缀](diagonal.md#同一张表的两个读数)的权，前缀起点场取 $f$。在固定活动模型时，正交补的实场不参与所有软圆周比较。带 $k$ 枚活动同号荷时，接回后的完整 $k+1$ 阶矩是沿真实场方向谐波乘 $2^{-(k+1)/2}$，因 $z=X+\mathrm iY$ 与自身的双线性内积为零，和场轴的内积为 $1/\sqrt2$。因此
$$
                   \mathcal E[s_i C_k(i)]\lesssim_k M^{k+1}.         \tag{1}
$$
在左边乘有界个位置的总次数的固定次幂仍成立。次数界可先在 $XY$ 块和剩余块分别作，后者现在带固定方向的实场，放大局部作用的费用仍有界。还有 $s_i^2\le K_{ii}\le C_0(1+\sum_{l:C_{il}>0} b_l)$。后一个界在[被动单点估计 (5)](wick.md#单个被动位置的变动)的分部中只多出 $f s_i$，仍解同一个二次不等式即可。并且 $s_{i,+i}\ge6t s_i/K_{ii}$，来自三枚 $i$ 腿中先配两枚。

## 原幂同阶时的强制读数

令 $U_i=f\operatorname{Cov}_n(S_X,a_i)$，此处 $S_X$ 是全体 $X$ 之和。以 $f_1$ 记第一块场强，在固定第二块的场强为 $f$ 时，真实第一坐标均值是 $f_1 M(\sqrt{f_1^2+f^2})/\sqrt{f_1^2+f^2}$。在 $f_1=f$ 处，
$$
 f_1(1-f_1\partial_{f_1})\langle X_i\rangle
                                  =h(M-hM')/4 .
$$
故在[原幂同阶序列](pressure.md#在同一张表上)，按[同表响应](pressure.md)首行相同的前缀和 Poisson 鞅论证，
$$
          \mathcal E[s_i m_i U_i]\asymp u^{16}.
$$
在这份权下可以固定一组常数，限制到 $m_i\asymp u$，$A_i\asymp U_i\asymp u^4$，$D_i\asymp u^9$，$s_i\gtrsim u^3$，$i$ 和邻点总次数有界，所留质量至少是原来一半。此处也可直接用 (1) 截断次数。未加权的平方和 $\mathcal E U_i^2\le C u^{16}$ 来自观测 $1-a_i$ 的独立 Poisson 过程，只读正交补总自环次数即可。虽然后面还用到所选轴的分别次数，$m_i,A_i,U_i$ 都只读总数。

## 逆向熵和两种检验

对 $k=3,4$，用 $A=C_{k-1}(i)$ 作活动改权。令 $p_t$ 为细表的原概率。则 $p_t A$ 和 $p_t A W_i$ 都按相同的无源前向方程演化。每次跳只给一个点 $l$ 和一根被动轴 $a$ 增一，速率为
$$
      r_l\frac{n_l^a+1/2}{n_l+d/2}\frac{A_{+l}}{A},
      \qquad r_l=\langle 1-a_l\rangle_n.
$$
$A_{+l}$ 对各轴的选择一样。事实上固定高斯均值时，$\partial_t Z(b)=\sum_l Z(b-e_l)$，每项只在 $b_l\ge1$ 时出现。相同公式对 $\mathbb E_G \partial_i P_b$ 成立，因为导数对易。在 (1) 的[细表因子](wick.md#分开的次数)中，退一步正产生上式的比例，活动改权再给[逆向鞅的速率](reverse.md#两端分别向前和向后)。特别在所选被动轴的 $+j$，速率至少 $c/(1+n_j)$。这里 $r_j A_{+j}/A$ 是活动带荷律下 $1-a_j$ 的平均，因带荷角图在一点的普通次数有统一矩、$k_j\ge1/2$，用 Beta 积分即得统一正下界。

令 $L=\log(1/u)$，$v=c_0 u^3$，$c_0>0$ 固定充分小，$F_i=\min(1,W_i/v)$。有
$$
          \sum_j \mathcal E\left[
             \frac{C_{k-1}(i)}{1+n_j}\, (F_{i,+j}-F_i)_+^2\right]
                        \lesssim \frac{M^k L}{v}.                  \tag{2}
$$
确实，对 $x,y>0$，$\Psi(x,y)=x\log(x/y)-x+y$ 有
$$
        v\big[\min(1,y/v)-\min(1,x/v)\big]_+^2\le 2\Psi(x,y).
$$
若 $x<v$ 且 $y\ge v$ 可先降到 $v$，其余直接用二阶导数。在[相对熵耗散式](reverse.md#熵和时钟的方向)中以 $W_i$ 为未归一化比值。两份质量之比至少是 $f$。在初始时刻的相对熵乘以总质量，至多为
$\mathbb E_{t_0}[C_{k-1}(i)W_i\log(W_i/f)]\lesssim M^k L$，用 (1) 的次数版和 $s_i^2\le K_{ii}$ 即可。这就证明 (2)。

对这两种 $k$，由第二节的保留部分及首节移位公式，选 $c_0$ 充分小就有
$$
       \mathcal E[y_i C_{k-1}(i) F_i]\gtrsim M^k,\qquad
       \mathcal E[C_k(i)F_i]\lesssim M^{k+1}/v=o(M^k).
$$
分别在[两个传输方向](wick.md#反向的两种次序)仅保留 $F$ 的正增量，用 (2) 和 Cauchy，得到
$$
 \boxed{\begin{aligned}
     \sum_j\mathcal E\left[
         (1+n_j)\frac{s_j^2 L_k(i,j)^2}{C_{k-1}(i)}\right]
                   &\gtrsim \frac{M^k u^3}{L},\\
     \sum_j\mathcal E\left[
         (1+n_j)\frac{T_{ij}^2 H_{k-1}(i,j)^2}{C_{k-1}(i)}\right]
                   &\gtrsim \frac{M^k u^3}{L}.
 \end{aligned}}                                                       \tag{3}
$$
两行都可只计 $W_i<v$ 且 $W_{i,+j}>W_i$ 的部分。对 $k=4$，右边是 $u^{23}/L$ 的常数倍。这里必须保留被动点的权，单用活动角矩的逐点比较还没有给出足够的上界。
