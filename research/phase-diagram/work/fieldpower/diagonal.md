# 加入自环后把全部前缀恢复到同一张次数表

研究推导，待复核。三维齐次偶周期图，$N\ge3$，每条普通边权 $\beta$，$0<h\le1$，场沿 $X$。写 $d=N-2$，$Z$ 表示正交补的一根轴，$z=X+\mathrm iY$，$a_i=|z_i|^2$。下文不使用[弱记录](binary.md)中的二值测量，改成 Poisson 计数。自环的指数只给原配分乘一个常数。

## 同一张表的两个读数

令 $t>3\beta$，$J$ 是无自环的原耦合矩阵，
$$
        C=J+2t I,\qquad c=6\beta+2t.
$$
原作用改为 $\tfrac12\sum_{ij} C_{ij}s_i\cdot s_j+h\sum_i X_i$。在正交补按普通边及自环展开，各点的半度数合记为 $n=(n_i)$，自环每份计一次。取 $d$ 份独立协方差 $C$ 的中心高斯表合成 $g_i\in\mathbb R^d$，写
$$
 B_n(g)=\prod_i\frac{|g_i|^{2n_i}}{4^{n_i} n_i! (d/2)_{n_i}},
 \qquad b_n=\mathbb E_G B_n(g),\qquad
 \mathbb E_{G,n} F=\frac{\mathbb E_G[B_n F]}{b_n}.
$$
给定 $n$，活动 $XY$ 平面的软先验为
$$
       w_{i,n}(a)=(1-a)^{k_i-1},\qquad k_i=d/2+n_i ,
$$
角度均匀，配分写作 $Z_n$，以 $da$ 取上述未归一化密度。活动耦合含 $t\sum_i a_i$。写 $m_i,A_i,D_i$ 为此表的前三个 $z_i$ 谐波，$B=\sum_i m_i$。则
$$
     \Pr_t(n)=\frac{b_n Z_n}{\sum_m b_m Z_m},\qquad
       s_i(n)=\frac{h}{d c}\mathbb E_{G,n}
                                   \left[g_i\cdot\sum_x g_x\right].
                                                                    \tag{1}
$$
确实，先用 $g$ 把正交补的二次作用线性化。给定 $a$，在正交补做球面积分，单点 $2n_i$ 次项给 $B_n$ 的相应因子乘 $(1-a_i)^{n_i}$，加回原分割密度即得次数律。高斯配对把每个指数项的普通度数和自环次数还原到上述定义。以下 $\mathbb E_t$ 表示对 $\Pr_t$ 平均。为免和单位自旋向量混淆，此处及下文的标量 $s_i(n)$ 只指 (1) 的高斯读数。

用 $e_i$ 记次数表的单位向量，$\Delta_i F(n)=F(n)-F(n+e_i)$。定义
$$
          R_i(n)=\frac{Z_{n+e_i}}{2k_i Z_n},\qquad
          \kappa_i=h\Delta_i B .
$$
按[软先验的一步积分](binary.md#真实的软前缀损失)，$T w_{i,n}=w_{i,n+e_i}/(2k_i)$。从一条场腿沿一段未终止的游走 $\gamma:x\to i$，在每次出发时付 $T$，记出发次数为 $v$，自环步 $l\to l$ 的键强为 $2t$。令
$$
      P_i^n(F)=\sum_{\gamma:x\to i} h\prod_{ab\in\gamma} C_{ab}
         \frac{Z_{n+v}}{Z_n}\prod_l\frac{1}{2^{v_l}(k_l)_{v_l}} F(n+v),
$$
起点求和，允许零步。则对任意非负函数 $F$ 有精确式
$$
     \boxed{\qquad
           \mathbb E_t P_i^n(F)=\mathbb E_t[s_i(n)F(n)] .
            \qquad}                                                \tag{2}
$$
没有在 $i$ 再移一格，也没有局部次数误差。特别
$$
        h\big[V(M-hM')+h\operatorname{Var}_t B\big]
                 =\mathbb E_t\sum_i s_i m_i\kappa_i.                \tag{3}
$$
这里 $M$ 是原始正场均值。下式对任意固定整数 $r\ge0$ 成立，常数允许依赖 $t$ 的正紧区间，
$$
        \mathbb E_t[s_i\langle z_i^r\rangle_n]
                           \asymp_r \langle z_i^{r+1}\rangle
                           \le M^{r+1}
              \quad\text{（末个上界仅用于原图读数）}.               \tag{4}
$$

## 配对分母由高斯分部给出

取第一根坐标，用 $\partial_l$ 表示对 $g_l^1$ 微分。记
$$
        u_i(n)= b_n+\sum_x\mathbb E_G[g_i^1\partial_x B_n].
$$
因 $C\mathbf1=c\mathbf1$，分部给 $s_i=h u_i/b_n$。另一方面
$$
                  \partial_l B_n=
            \frac{g_l^1}{d+2n_l-2} B_{n-e_l}\qquad(n_l\ge1).
$$
故对 $g_i^1$ 再作分部，
$$
       u_i(n)=b_n+\sum_{l:n_l\ge1}
                         \frac{C_{il}}{d+2n_l-2}u_l(n-e_l).
$$
逐次代回，所得正项正是把 $\gamma$ 从 $i$ 反向读取。总次数从 $n$ 退到 $n-v$ 时，分母的乘积等于 $\prod_l2^{v_l}(d/2+n_l-v_l)_{v_l}$。乘回 $Z_n$ 再对 $n$ 求和即得 (2)。特别 $s_i\ge h$。

活动图中从一枚标签出发时，一步递推为
$$
     m_i(n)=R_i(n)\left[h+\sum_l C_{il}m_l(n+e_i)\right].
$$
自环可选两个方向，正给 $2t$，也可直接从 $t a_i$ 的导数读出。对这条递推用[软前缀求导](binary.md#真实的软前缀损失)，和 (2)、全方差公式一起给出 (3)。同一处反向接回一枚同号荷，得到 (4)。其中自环带来的次数矩仍一致有界，因为自环指数 $t a_i$ 的各次可给定半径单独求和；$n_i$ 的矩由[正交补边放大](binary.md#真实的软前缀损失)控制，加上自环时也只付常数。

## 逐点的 Poisson 记录

先给定原图在正交补的普通边次数，再给定各平方半径。在每个 $i$ 独立开速率 $1-a_i$ 的 Poisson 钟，设 $n_i(t)$ 是初始半度数加截至 $t$ 的响铃数。给定历史，活动图的条件律只读 $n(t)$ 和时间 $t$。这是因为每处未响的似然 $e^{-t(1-a_i)}$ 给出活动自环和一份常数。故在该过滤下，$h B$、$m_i,A_i,D_i$ 都是有界鞅，其更新发生率
$$
       r_l=\langle 1-a_l\rangle_n=2k_l R_l\in[c_0,1].
$$
在任一固定时间紧区间上，$c_0>0$ 统一，由单点有限能量及 $k_l\ge1/2$。响铃后立即把下标 $n$ 改为 $n+e_l$。这给出
$$
  \boxed{\quad
       0\le\kappa_i\le C A_i,\qquad
       \int_{t_0}^{t_1}\mathbb E_t\sum_i\kappa_i^2\,dt\le C V hM
             \quad(3\beta<t_0<t_1<\infty).
                   \quad}                                          \tag{5}
$$
确实 $\kappa_i=h\operatorname{Cov}_n(S,a_i)/r_i$，$S=\sum X_i$。按[单点比较](binary.md#单点比较)，自环不改变长度的格条件或两块符号的单点随机序，后者在 $k_i=1/2$ 可直接用正幂级数 $G(vt)$，自环只添一个正指数。两荷源的单点稳定逼近在自环上施加 $\exp(t\partial_+\partial_-)$ 即可，见[单点谱表示](../../../ising-to-o-n/work/lee/response.md#单点谱表示)。所以协方差介于零和 $2A_i/h$。再用 $h B$ 鞅的二次变差，全部期望不超过 $h^2\operatorname{Var}S\le VhM$。

未带 $s_i$ 的行和直接满足
$$
       \int_{t_0}^{t_1}\mathbb E_t
           \left[m_i\sum_l(\Delta_l A_i)^2+
                         m_i^7\sum_l(\Delta_l m_i)^2\right]dt
                            \le C M^3 .                            \tag{6}
$$
事实上 $m A^2$ 和 $m^9$ 的一阶项按鞅抵消，高阶余项按[同向鞅](gradient.md#同向的两份鞅)的计算，至少付 (6) 的被积式乘固定常数。终值都至多为 $D_i$。在连续时间可按两次响铃间隔内的普通导数和响铃跳量求和，或用带补偿的 Poisson 鞅公式；只需有界读数和有限图上的有界速率。

## 带被动行和的同一份估计

还可以在同一张表上保留被动高斯读数。写
$$
            F_i=m_i\sum_l(\Delta_l A_i)^2+
                         m_i^7\sum_l(\Delta_l m_i)^2 .
$$
有
$$
      \boxed{\quad
       \int_{t_0}^{t_1}\mathbb E_t[s_i F_i]\,dt\le C M^4 .
       \quad}                                                       \tag{7}
$$
这里可以避开前缀中的重访。令 $p_t(n)=\Pr_t(n)$，$q_t(n)=p_t(n)s_i(n)$。由 $C=J+2tI$，高斯平均的时间导数在被积式上施加所有实坐标的 Laplace 算子。它把 $B_n$ 换成 $\sum_{l:n_l\ge1} B_{n-e_l}$。作用在 $g_i^1\partial_x B_n$ 时还有交叉项 $2\partial_i\partial_x B_n$。因此
$$
     \partial_t u_i(n)
       =\sum_{l:n_l\ge1}u_i(n-e_l)
           +\mathbf1_{n_i\ge1}\frac{2u_i(n-e_i)}{d+2n_i-2}.
$$
分母 $\sum_m b_m Z_m$ 正比于 $e^{tV}$，而 $\partial_t\log Z_n=\sum_l(1-r_l)$。故
$$
 \begin{aligned}
     \partial_t q_t(n)
       ={}&\sum_l \left[r_l(n-e_l)q_t(n-e_l)-r_l(n)q_t(n)\right]\\
          &+\mathbf1_{n_i\ge1}
            \frac{2r_i(n-e_i)q_t(n-e_i)}{d+2n_i-2}.                 \tag{8}
 \end{aligned}
$$
负下标的项读零。第一行恰是 (6) 所用的 Poisson 前向方程，第二行是非负的补充项。取非负函数 $W=m_i A_i^2+m_i^9$。对 $\sum_n q_t(n) W(n,t)$ 微分，第一行连同 $W$ 的显式导数给至少 $c\sum_n q_t(n)F_i$，第二行也非负。积分后由 $W\le2D_i$ 和 (4) 得到 (7)。在任一紧时间区间，有限图上各速率及补充项系数有界，测试及其时间导数有界；也可在原指数展开中以稍大的 $t$ 控制全部次数尾。

(2)、(5)–(7) 把未削弱表和前缀的全部测试放在同一种次数表上。这里仍有权重 $s_i(n)$，不能用其均值代替本身。
