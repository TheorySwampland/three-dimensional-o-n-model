# 用离散热核在时间带内直接读取旋度

**研究推导，待复核。** [单带的截断法](slab.md)要支付第二个局部温度参数。改用懒随机游走作时空三维平均，平均的亏损在带内恰是旋度的一次插入。这样可将所需厚度从 $m^{-7/4}$ 降到 $m^{-1}$，还可保留[整层原子](slope.md#整层原子)的质量 $A(c)$。

## 加强的单带命题

使用[单带定理](slab.md#定理)中 $E,J,B,F,n,W,h$ 的记号，$m=\min\{1,M(c)\}$，$A_*=A(c)$。若
$$
         h\ge C_0/m,\qquad hs\le a_0 m^3,\qquad
                n\ge\max(4h,C_0m^{-2}),\qquad W\ge20n ,
$$
则
$$
      \boxed{\quad
         F(c,s)\ge F(c,0)\exp\left(a_1 m^{5/2} A_* h s\right).
         \quad}                                                    \tag{1}
$$
以下取任一 $0\le\sigma\le s$，矩阵为 $cI+\sigma B$，端点表 $\Xi_{n,W}$，所有 $x,y$ 的求和按一份 $V_W$ 归一。对各中间时刻记
$$
     \mathcal H_t=H_{n+t}H_{n-t},\qquad
      \mathcal S=\sum_{|t|\le h/4}\mathcal H_t .
$$
有 $\mathcal S\ge a h A_* H_{2n}$。确实 $a_j=e^{Mj}H_j$ 不增，$a_{n+t}\ge a_{2n}$，$a_{n-t}\ge A_*$。另有
$$
      H_{j+d}/H_j\asymp 1
           \qquad (j\ge n/2,\ |d|\le C_1/m),
                                                               \tag{2}
$$
常数可依赖固定 $C_1$。由 $1\le a_j\le C/m$ 及对数凸，连续两项的对数差绝对值至多 $j^{-1}\log(C/m)$ 对 $j\ge1$ 成立，$n\ge C_0m^{-2}$ 即可。

## 高斯平均和净流

以 $\mathcal J_e^{xy}=(x-y,(\mathbf1_e,\cdot))$ 表[和差正核](bracket.md#冻结矩阵的序)的边向量场。将其两条相邻向上边相加，置
$$
    J_u^{xy}=\mathcal J_{u,2}^{xy}+\mathcal J_{u-e_2,2}^{xy},\qquad
    P_u^{xy}=\mathbf1_{\{|u_2|\le h/4,\ u_\perp\in Q_{2W}^\perp\}}
                                               (2u-x-y,1).
$$
内积和范数按全部 $u,x,y$ 取直和，记得除 $V_W$。只有距 $P$ 支撑有限步的 $\mathcal J,J$ 会进入计算。由[同点正流配对](spread.md#把同点和移点配对分开)，
$$
                              (J,P)\ge a_2 m\mathcal S.
$$
取 $\mathscr P=I-(-\Delta)/12$，即每步停留概率 $1/2$，各个邻点各 $1/12$。它在 $\ell^2(\mathbb Z^3)$ 上是正自伴收缩，作用在 $u$ 坐标；对边用每个起点和方向分别作用。其 $j$ 步核满足
$$
      p_j(z)\le C(1+j)^{-3/2}
                           \exp(-a |z|^2/(1+j)).
                                                               \tag{3}
$$
确实 Fourier 乘子 $1-\sum_i\sin^2(p_i/2)/3\in[0,1]$ 的 $j$ 次幂积分至多 $C(1+j)^{-3/2}$。各坐标的指数矩给尾概率 $C e^{-a |z|^2/(1+j)}$。把行程平分，前后两段至少一段位移模不小于 $|z|/2$，合用即得 (3)。另有 $p_j(z)=0$ 若 $|z|_1>j$。

取 $N=\lceil K/m\rceil$，$K$ 为充分大的固定数，$C_0$ 取得比 $K$ 足够大，使 $N+5\le h/2$。则
$$
              |(\mathscr P^N J,P)|
                       \le \left(C/N+C_K\sqrt{hs/m}\right)\mathcal S .
                                                               \tag{4}
$$
先证冻结参考律。固定 $P$ 的位置 $w$ 和端点，$\mathscr P^N J$ 在 $u$ 处与之配对的两项恰为[移点配对 (3)](spread.md#把同点和移点配对分开)。固定 $u_2$ 对 $u_\perp$ 求绝对和，由[逐面绝对流量](ward.md#冻结整数流的端口与两个流)至多 $4G_c(x-w)G_c(w-y)$。每层乘上 $\sup_{u_\perp}p_N(u-w)$，这些上界的层和至多 $C/N$，由 (3)。再求 $w,x,y$ 得 (4) 的第一项，常数不依赖 $K$。对于 $cI+\sigma B$，每个固定 $u,w$ 先按 $x,y$ 两层用[一次流比较](strip.md#长程一次流的稳定性)。读流的边允许任意位置，故与冻结参考律的差在 $x,y$ 求和后至多 $C\sqrt{hs/m}\,\mathcal H_{w_2}$。再用 $p_N$ 的总质量为一及 $w_\perp$ 的个数上界即可。取 $K$ 足够大，再取 $a_0$ 足够小，得
$$
             |((I-\mathscr P^N)J,P)|\ge a_3 m\mathcal S .          \tag{5}
$$

## 负一阶能量的上界

对 $0\le j\le N$，有
$$
           0\le(P,\mathscr P^j P)
                        \le C_K(1+j)^{-1/2}\mathcal S .            \tag{6}
$$
由[移位常数向量的内积](spread.md#二进平均的范数)，对每对 $u,w$，先求 $x,y$ 但暂不除 $V_W$，内积至多
$$
     C\big(H_{n+u_2}H_{n-w_2}
            +H_{n+w_2}H_{n-u_2}\big)G_+(u,w),
$$
其中 $G_+$ 为带内全升 $12s$ 的二点。若 $p_j(u-w)\ne0$，由 (2) 可将括号换成 $C_K\mathcal H_{u_2}$。对于每个 $u$，由 $G_c(u,w)\le C/(1+|u-w|)$ 和 (3) 得
$$
       \sum_w p_j(u-w)G_c(u,w)\le C(1+j)^{-1/2}.
$$
将 $G_c$ 换成 $G_+$，每层的二点绝对和误差至多 $C (hs/m)H_{u_2-w_2}\le C m$，用[带内比较 (2)](strip.md#层和的积分不等式)。再乘各层的核最大值，总代价至多 $C m/(1+j)$。这就证明 (6)。

令 $\mathscr Q_N=\sum_{j=0}^{N-1}\mathscr P^j$。定义 $D P$ 为时间向边表，在从 $u$ 出发的向上边取 $P_u+P_{u+e_2}$，其余方向置零；于是 $(J,P)=(\mathcal J,DP)$。$D$ 与游走交换，范数至多二。离散 Hodge 恒等式给
$$
 \begin{aligned}
       \|T^\mathsf T\mathscr Q_N D P\|^2
           &\le 12 (D P,(I-\mathscr P)\mathscr Q_N^2 D P)\\
           &\le 48(P,\mathscr Q_N P)
            \le C_K\sqrt N \,\mathcal S .
 \end{aligned}                                                     \tag{7}
$$
第二步用 $(1-x)(1+\cdots+x^{N-1})^2\le1+\cdots+x^{N-1}$，$0\le x\le1$。

## 只用旋度，不用第二个温度

在 $\mathscr Q_N D P$ 的支撑及相邻边，$\partial\mathcal J=0$。事实上散度恰为确定的 $x-y$ 乘同一常数向量，两个端点离带足够远。并且 $T^\mathsf T\mathscr Q_N D P$ 只用 $J$ 指标集内的方圈，这里 $J$ 指集合，与时间向量 $J_u$ 区分。于是
$$
     ((I-\mathscr P^N)J,P)
           =\tfrac1{12}\left(T_J^\mathsf T\mathcal J,
                                     T_J^\mathsf T\mathscr Q_N D P\right).
$$
这是局部恒等式，恒用游走有严格有限步支撑。由 (5)、(7)，
$$
      \operatorname{tr}(B\mathcal A)
                =\|T_J^\mathsf T\mathcal J\|^2
                      \ge a_4 m^2\mathcal S/\sqrt N
                      \ge a_5 m^{5/2}\mathcal S ,
$$
$\mathcal A$ 是[单带 (3)](slab.md#两个局部参数)的带荷二次差之和。用同一处的矩阵导数及 $F(c,\sigma)\le C H_{2n}$，得
$$
                \partial_\sigma\log F(c,\sigma)
                                  \ge a_6 m^{5/2} A_* h .
$$
直接从零积到 $s$ 即为 (1)。没有对旋度矩阵假设全空间谱隙。
