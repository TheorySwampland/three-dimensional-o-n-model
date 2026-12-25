# 由一阶与更高次数的分离推进有序半直线

研究推导，待复核。三维最近邻单位球面，$N\ge2$，写 $G_0$ 为单位正 Laplace 的原点格林核。令
$$
           c_2=0.103,\qquad c_N=0.112\quad (N\ge3).
$$
本页证明
$$
      \boxed{\qquad
                 \beta\ge (N-c_N)G_0\quad\Longrightarrow\quad
                       m_*(\beta)>0 .
               \qquad}                                                \tag{1}
$$
特别是 XY 时右端起点小于 $0.47976$，三分量时小于 $0.73038$。所有有限小数都是有理数。式 (1) 仍没有排除更低逆温度上的重入。

使用原单元的[球谐反射代价](../../../ising-to-o-n/work/embedding/association/port-rp.md#计算边代价)、[点积与次数的联立](../../../ising-to-o-n/work/embedding/association/port-onset.md#两个读数用同一个次数分布)及该文[格林核区间](../../../ising-to-o-n/work/embedding/association/port-onset.md#格林核区间) $0.2527<G_0<0.2529$。额外用[删边角核的球谐次序 (2)](../../../ising-to-o-n/work/longitudinal-zero/terminal.md#任意两端图的角核与球谐次序)控制次数尾部，这使得给定近邻点积后，所需的非零次数不能由过高次数来承担。

## 三分量及圆周

取无场偶周期立方图。记 $u$ 为近邻点积均值，$b$ 为全部分量相加后的精确边反射代价，$D=N-\beta b$。则
$$
                u\ge1-\frac{N-D}{6\beta},\qquad D\ge0 .             \tag{2}
$$
反设在 (1) 左侧的某个参数仍有 $m_*=0$。普通红外界给 $\beta\le N G_0$。沿偶环面取子列使 $b,u,D$ 收敛。由 $b$ 对非零模的红外上界及零模消失，极限有 $b\ge1/G_0$。因此只须在
$$
           v=0.2527(N-c_N)\le\beta\le0.2529 N=w                     \tag{3}
$$
内排除极限 $D\le c_N$。

令 $a_j=I_{N/2+j-1}(\beta)/I_{N/2+j-2}(\beta)$，$j\ge1$，这是 $N+2j-2$ 维的单边点积均值。写 $r_0=1$，$r_n=a_1\cdots a_n$。删掉该边后两端核的 $n$ 次球谐本征值除以零次者记作 $h_n$，故 $0\le h_n\le h_1^n$。取随机次数 $Z$，令
$$
          p_n=\Pr(Z=n)=\frac{d_n h_n r_n}{\sum_j d_j h_j r_j},
              \quad d_0=1,\quad
          d_n=\begin{cases}2&N=2,\\2n+1&N=3\end{cases}
                 \quad(n\ge1).
$$
据上述点积与反射代价的公式，置 $D_0=\beta(a_1-a_2)$，则
$$
 \begin{aligned}
       D_n&=\frac{2n+\beta[(n+N-2)(a_{n+1}-a_{n+2})-n(a_n-a_{n+1})]}
                         {2n+N-2} \qquad(n\ge1),\\
       D&=\mathbb E D_Z,\qquad
                         \beta u=\mathbb E[Z+\beta a_{Z+1}].
 \end{aligned}                                                        \tag{4}
$$
这里 $D_n$ 已经是从 $N$ 扣下的量，和原单元中用以计算 $b$ 的中间量记号不同。

在 (3) 使用以下常数。

| $N$ | $d$ | $e$ | $r$ | $R$ |
|---:|---:|---:|---:|---:|
| 2 | 0.0547 | 0.978 | 0.2331 | 0.0171 |
| 3 | 0.0665 | 0.661 | 0.2351 | 0.0352 |

其含义是
$$
        D_0\ge d,\quad D_n\ge e\ (n\ge1),\quad
                a_1(\beta)\ge0.23,\quad a_1(v)\le r .
                                                                    \tag{5}
$$
给出有理数核对。用 $a_j=\beta/(N+2j-2+\beta a_{j+1})$ 两侧截断，得到
$$
 \frac{v}{N+v^2/(N+2)}\le a_1(v)
             \le \frac{v}{N+v^2/(N+2+v^2/(N+4))}.
$$
$a_1$ 不减，因为其导数为方差。又令 $z=\beta^2$，则
$$
      D_0\ge\frac{z}{N+z/(N+2)}
                     -\frac{z}{N+2+z/(N+4+z/(N+6))}.
$$
在所需区间右侧随 $z$ 递增。事实上第一项导数至少 $N/(N+w^2/(N+2))^2$，第二项导数至多 $1/(N+2)$。代入 $z=v^2$ 即大于 $d$。对于 $D_1$，将 (4) 中的 $a_1,a_3$ 分别上估为 $\beta/N,\beta/(N+4)$，将 $a_2$ 下估为 $\beta/(N+2+w^2/(N+4))$，给出
$$
    D_1\ge\frac2N-\frac{w^2}N
             \left[\frac1N+\frac{N-1}{N+4}
                         -\frac N{N+2+w^2/(N+4)}\right]>e .
$$
当 $n\ge2$，三分量只留 $2n$ 和 $-n\beta a_n$ 两项，得 $D_n\ge4/5-2w^2/25$。两分量用
$$
      D_n\ge 1-\frac{w^2}2\left(\frac14-\frac1{6+w^2/8}\right),
$$
因为 $1/(2n)-1/(2n+2+w^2/(2n+4))$ 随 $n$ 不增。这样得到 (5)。

令 $p=\Pr(Z\ge1)$，则 $D\ge d+(e-d)p$。若 $h_1\ge0.13$，由 $p_1/p_0=N h_1 a_1$ 得
$$
               D\ge d+(e-d)\frac{0.13\cdot0.23 N}{1+0.13\cdot0.23 N}
                                  >c_N .
$$
故可只看 $h_1<0.13$ 的子列。对 $n\ge2$，用 $d_n/d_1\le(d_2/d_1)^{n-1}$，有
$$
       p_n\le p_1 y^{n-1},\qquad
       y=\frac{d_2} {d_1}\frac{0.13 w}{N+2},\qquad
                \sum_{n\ge2}(n-1)p_n\le p\frac{y}{(1-y)^2}\le p R .
$$
(4) 中 $n\ge1$ 时 $\beta(a_1-a_{n+1})\ge D_0$，所以
$$
      p(1-d+R)\ge\beta(u-a_1)
           \ge v(1-r)-(N-D)/6 .                                     \tag{6}
$$
末步使用 (2) 及 $\beta(1-a_1(\beta))$ 在 (3) 不减。事实上由球面分部及递推，
$a_1'=1-a_1^2-(N-1)a_1/\beta\le a_1/\beta\le1/N$，
其中中间一步等价于 $a_2\le a_1$。

于是有限图上和极限中均有
$$
       D\ge d+(e-d)\frac{v(1-r)-(N-D)/6}{1-d+R}.
$$
右侧关于 $D$ 的斜率小于一，在 $D=c_N$ 时两行分别大于 $0.1040,0.1136$。故不可能有 $D\le c_N$。

## 至少四个分量

这一段只需[原单元的法向导数 (5)](../../../ising-to-o-n/work/phase-diagram/normal.md#五有序半直线)。仍假设 $\beta\ge(N-c_N)G_0$ 但 $m_*=0$，则以 $u$ 表示近邻点积极限，$t$ 表示近邻点积平方均值，
$$
 \begin{aligned}
       \eta&=\frac{2\beta u^2}{Nu+2\beta t}\le c_N,\qquad
            u\ge1-\frac{N-\eta}{6\beta},\\
       t&\le u^2+(1-u^2)/N.
 \end{aligned}
$$
置 $a=0.2527(1-0.112/4)$，$u_*=1-1/(6\cdot0.2527)$。有
$$
       \eta\ge f(u)=\frac{2a u^2}{u+2a[u^2+(1-u^2)/4]},\qquad
                        u\ge u_*-\frac{c_N-\eta}{24 a}.
$$
在 $[0,1]$ 上 $0\le f'\le4a$，直接微分可见。而 $f(u_*)>0.1125$，故 $\eta>c_N-(c_N-\eta)/6$，矛盾。这证明 (1)。
