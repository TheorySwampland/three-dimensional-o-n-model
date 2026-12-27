# 在普通指数图中整批撤路与独立加路

研究推导，待复核。固定有限无自环连通图，全部边用普通指数权 $e^{J_e s_i\cdot s_j}$，$J_e>0$，$d=N\ge2$。采用[平面荷](current.md)的 $x,y,b,\lambda_n,B_n,z,w,\nu_0$，二维时 $w$ 为零，$B_n=1$。令 $n\ge1$，$D_v=\sum_{e\ni v}J_e,\ D=\max D_v$。在本页每条边的两个定向各列一次，$e:v\to$ 指起点为 $v$ 的有向边。写
$$
        C=\max_v\sum_{\gamma\ni v}\prod_{e\in\gamma}(J_e/2),
$$
其中 $\gamma$ 为有向简单圈，允许同一条边来回各一次的二步圈，在指定点开始。若 $D\le1$ 则 $C\le1$，由所有从该点出发步数至少二的走法求和。

## 两个不等式

设 $q_n=-\log h_n$。下文构造一个随机的非负无圈整数 $n$ 流 $a$，写
$$
 \begin{aligned}
   &a_v=\sum_{e:v\to}a_e,\quad \bar a=E a,\quad L=\sum_v\bar a_v,\\
   &p_{ve}=\bar a_e/\bar a_v,\qquad j_{ve}=J_e/D_v,\\
   &S=\sum_v \left[
        \bar a_v\,\mathrm{KL}(p_v\Vert j_v)
                     + E\big(a_v\log(2a_v/D_v)\big)\right].
 \end{aligned}
$$
零权项按零读。$\mathrm{KL}$ 为相对熵。$L$ 是整批路的平均总步数，至少为 $n$ 乘两端图距离。这里 $\bar a$ 允许带圈。则有
$$
 \boxed{\begin{aligned}
        q_n+\log B_n&\ge S-L,\\
         n(q_{n+1}-q_n)&\le S+c(d,D,C)L .
 \end{aligned}}                                                      \tag{1}
$$
常数对上界有界的 $D,C$ 可统一选，特别 $D\le1$ 时不依赖图、次数、最小耦合及点度数。两式的相同部分保留了出边选择的熵，包括一处有极多条各自很弱的边的情形。

## 有向幂与无圈流

对每条无向边展开平面部分
$\exp[(J_e/2)(z_i\bar z_j+\bar z_i z_j)]$。插入 $B_n\bar z_x^n z_y^n$，角积分要求两种有向幂组成非负整数流 $k$，$\partial k=nb$。记 $m_v=\sum_{e:v\to} k_e+n\mathbf1_{v=y}$。令
$$
   W_n(k)=\prod_e\frac{(J_e/2)^{k_e}}{k_e!}\,I(m),\qquad
   I(m)=\int\exp\!\left(\sum_{\{u,v\}}J_{uv} w_u\cdot w_v\right)
                       \prod_v r_v^{2m_v}\,d\nu_0(w_v).
$$
于是 $\sum W_n=Zh_n/B_n$。将此权归一后记所得随机流为 $k$。依次按固定规则去掉有向简单圈，直至余流 $a$ 无圈，置 $k^0=k-a$。余流 $a$ 由 $n$ 条简单路叠加，每点 $a_v\le n$，终点无出流，起点无入流。

有 $\sum_{e:v\to} E k^0_e\le C$。确实删去的任一指定圈 $\gamma$ 出现至少 $j$ 次，要求所有相应 $k_e\ge j$。将这份概率乘 $j!$ 后仍至多为 $\prod_{e\in\gamma}(J_e/2)^j$，但这里可直接在给定 $k$ 时用
$$
   \#\{\text{删掉的 }\gamma\}\le\prod_{e\in\gamma}k_e .
$$
乘权后各阶乘消去一个因子，把该圈撤一次，$I$ 只增，故上式右边期望至多为 $\prod_{e\in\gamma}(J_e/2)$。逐圈相加即得。后面用的离散熵均有限，例如 $k$ 由带阶乘分母的可和权控制。

## 同时撤下全部路

记 $\mathsf H$ 为熵。对真空配分以 $k^0$ 的分布试算对数下界，再扣去 $k$ 的对数配分等式。由 $I$ 单调及 $k_e!/(k_e-a_e)!\ge a_e!$，
$$
      q_n+\log B_n\ge
       E\sum_e\big(a_e\log(2/J_e)+\log a_e!\big)
                                         -\mathsf H(a\mid k^0).      \tag{2}
$$
为估算末项，用 $p_v$ 作出边概率，依次从 $x$ 开始走 $n$ 次，到达 $y$ 就停下来重新开始。这个办法给出的总步数表恰为一张指定无圈表 $a$ 的概率为
$$
          \prod_v\left[\frac{a_v!}{\prod_{e:v\to}a_e!}
                       \prod_{e:v\to}p_{ve}^{a_e}\right].
$$
确实在每点把指定的出边多重集任选一个排列，行走时按次序取用，因流守恒不可能中途无边可用。完成 $n$ 次后剩下的只能是无圈环流，故必全部用完。反过来可以从行走过程恢复各排列。未用到的 $p_v$ 可任取，甚至只用上述概率和不超过一即可。

故 $\mathsf H(a\mid k^0)\le\mathsf H(a)$ 不超过所给负对数的平均。代回 (2) 各边阶乘恰好消失，所得为
$$
         \sum_{v,e:v\to}\bar a_e\log(2p_{ve}/J_e)+\sum_v E\log a_v!
                                              \ \ge\ S-L .
$$
这给出 (1) 第一式。

## 独立追加一条路

从 $\bar a$ 中逐圈去流量，至余流 $b'$ 无圈。写 $b'_v,p'_v$ 为它的出流量和比例。按 $p'$ 从 $x$ 出发至 $y$，得随机简单路 $P$，与 $k$ 独立。按无圈次序归纳，经过每条边的概率为 $b'_e/n$。由熵链式，
$$
       \mathsf H(k+P)-\mathsf H(k)=\mathsf H(P)-\mathsf H(P\mid k+P).
$$
路径按其有向边计数识别。$-\mathsf H(P)=\sum_{v,e:v\to} b'_e\log p'_{ve}/n$。给定 $k'=k+P$，用其出边比例猜测 $P$，到 $y$ 停，则
$$
          \mathsf H(P\mid k')\le E\sum_{e\in P:v\to}
                                      \log\frac{m_v+1}{k_e+1}.      \tag{3}
$$
这里以及下式沿路每条边取其自身起点 $v$。每个路点恰增加一份 $m$，包括 $y$。任意一次增加 $I(m+\delta_v)/I(m)\ge 2 e^{-2D}/d$，由固定别处后略去局部指数得下界，再用 $r_v^{2m_v}$ 的偏向只增加 $r_v^2$ 的平均。故
$$
  \log\frac{W_{n+1}(k')}{W_n(k)}
       \ge\sum_{e\in P}\log\frac{J_e}{2(k_e+1)}
                   -(2D+\log(d/2))(|P|+1).
$$
将 $k'$ 作下一份配分的熵下界，结合 (3) 并用 $B_{n+1}\ge B_n$。于是阶乘的一次改动与猜测概率中的 $k_e+1$ 抵消，得到
$$
 n(q_{n+1}-q_n)
     \le\sum_v \left[b'_v\,\mathrm{KL}(p'_v\Vert j_v)
          + b'_v E\log\frac{2(m_v+1)}{D_v}\right]
                  +2(2D+\log(d/2))L .                               \tag{4}
$$

## 去圈和顶点误差

在每点按保留与撤掉的出流量把 $p_v$ 分成两份。相对熵的加权和比混合后的值至多多出 $\bar a_v\log 2$，由先读这枚二值标记的熵链式即得。舍去撤掉的一份，因此 (4) 的相对熵部分至多多出 $L\log 2$。

只须在 $\bar a_v>0$ 处估第二部分，此时 $v\ne y$。由前面的余圈界，$E(m_v+1)\le\bar a_v+C+1$。于是
$$
 \begin{aligned}
     b'_v E\log\frac{2(m_v+1)}{D_v}
        &\le \bar a_v
               \left(\log\frac{2\max(1,\bar a_v)}{D_v}
                           +\log(C+2)+\log^+(D/2)\right),\\
     \bar a_v\log\max(1,\bar a_v)&\le E(a_v\log a_v).
 \end{aligned}
$$
第一式用 $b'_v\le\bar a_v$，第二式分别用凸性和 $a_v$ 取整数。合并即得 (1)，可取
$c=4D+2\log(d/2)+\log 2+\log(C+2)+\log^+(D/2)$。

## 只依赖荷数的余圈界

还可把 (1) 中 $C$ 换成 $\min(C,n+D/2)$。固定所有 $w$，当前的角流是耦合 $J_e r_i r_j$ 的圆周有向流。以[简单路耦合](../fieldpower/oriented.md#耦合)逐次从零移荷，共 $n$ 次，每步使任一点的出流量至多增加一。真空时每条有向边的期望至多为 $J_e/2$，由降阶乘和普通角相关不超过一即得。故 $v\ne y$ 时 $E m_v\le n+D_v/2$，对条件律平均后仍成立。用到 (4) 后即可。这一改进允许在任意有界的星强度下以 $O_d(1+D+\log(n+1))L$ 作为整批公共代价估计中的误差。
