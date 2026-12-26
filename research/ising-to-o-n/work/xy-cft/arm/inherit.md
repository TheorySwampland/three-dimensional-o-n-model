# 同一枚弱腿在相邻两级的传递

**研究推导，待复核。** 沿用[带标记根的局部占据](palm.md)的有限图、三维临界全格自由态及记号。各个格距上都允许任意删边、逐点平方振幅 $q$。普通复二点及所有外腿均含半径。$f\ge0$ 是任意端窗，写
$$
        A_i=G(i,f),\qquad W_i(u)=C(2i-u-f),\qquad H_i=C(2i-2f).
$$

## 一个混合的裂腿估计

令 $s$ 为[联合纪录](../virial/slope.md#两项同时的单向比较)，$g_s,b_s,d_s=b_s/g_s$ 如[局部占据](palm.md#记号)。$i$ 是给定点，$z$ 与 $i$ 相距 $\asymp r$，$r\ge100s$ 也是纪录。假设 $G(i,z)\gtrsim g_r$，且有集合 $E$，其点与 $i$ 距离均为 $\asymp s$，满足
$$
 \begin{gathered}
   |E|\gtrsim s^3,\qquad q_w\gtrsim1,\qquad
   G(w,z)\gtrsim g_r,\qquad C(2i-w-z)\gtrsim b_s g_r\quad(w\in E).
 \end{gathered}
$$
则
$$
   \boxed{\quad
     \operatorname{av}_{w\in E} C(i+w-z-f)
                     \lesssim W_i(z)/d_s,\qquad
     A_i\lesssim \operatorname{av}_{w\in E} A_w+
                                   W_i(z)/(d_s g_r).
   \quad}                                                           \tag{1}
$$
整个常数不依赖 $r/s$。这里 $z$ 与 $f$ 不必是同一端，也不要求 $f$ 与 $z$ 的响应可比。

证明用[背景一访、二访](../../switch/background.md#定理)，取 $P=z-i$，从 $f$ 到 $i$，先固定 $f$ 的每枚标签。以 $W'_w=C(2i-w-z)$ 的倒数作 $w$ 处访问权。记 $M'_w=C(i+w-z-f)$，$F_{wu}=C(z+w-i-u)$。
总质量的分子、一次访问的两分子、二次访问的中间分子依次为
$W_i(z),M'_w,W'_w,F_{wu}$，分母均为 $G(i,z)$。对 $f$ 求和后 Cauchy 给
$$
          \left(\sum_{w\in E}M'_w\right)^2
                  \lesssim W_i(z)\sum_{w,u\in E}M'_w F_{wu}/W'_w.
$$
这里背景公式本来用单位外腿，只须对 $f$ 的权先乘端点半径。$i,z$ 的半径有正下界，由 $G(i,z)\gtrsim g_r$ 与 $G_\infty(i,z)\lesssim g_r$，所有换算损失有界。由普通 Wick，
$$
        F_{wu}\lesssim g_r[G_\infty(w,u)+g_s],
        \qquad \sum_{u\in E}F_{wu}\lesssim g_r g_s s^3.
$$
这给第一式。再对[四腿换位](root.md#两个有限图不等式)
$$
           A_i G(w,z)\le A_w G(i,z)+C(i+w-z-f)
$$
平均，即得第二式。

## 传递上界

对实半径 $l\ge1$ 写
$$
     \mathcal B_l=\max_{2^j\le l}(2^j/l)^\rho b_{2^j},
       \qquad \mathcal A_l=\max_{2^j\le l}(2^j/l)^\rho g_{2^j}
$$
其中 $\rho$ 取联合纪录使用的指数。固定 $D\ge 32$，定义
$$
           P_i(s;q)
                =\max\left\{ A_i,\
                   \sup_{1\vee|u-i|\le Ds}
                         \frac{W_i(u)}{\mathcal B_{1\vee |u-i|}}
                           \right\}.                               \tag{2}
$$
这是在半径变小或图进一步削弱时均不增的量。令 $s,r,S$ 为三个纪录，$S\ge 2r$，$r\ge 100Ds$。$q$ 为当前图，$q_0$ 为先前图，$q\le q_0$。在以下结论中取 $r\le |z-i|\le 2r$。

若 $G(i,z)\ge c g_r$，有
$$
             P_i(s;q)\lesssim A_i+\frac{d_r}{d_s}P_i(S;q_0).        \tag{3}
$$
事实上对 $l=1\vee|u-i|\le Ds$ 用[同号三角](../../large-charge/collisionlimit.md#两条格点比较)，
$$
  W_i(u)G(i,z)
     \le A_i C(2i-u-z) + W_i(z)G(i,u)
     \le C A_i g_r \mathcal B_l +
                     C P_i(S;q_0)b_r \mathcal A_l .
$$
此处用[一枚远腿的全格上界 (2)](../drift/occupation.md#本地数据)，及增边增振幅。$l=1$ 还可直接用普通 Wick。由[历史比的单向界 (1)](../virial/ratio.md#真实荷比下两侧同号腿的统一尺度代价)，$\mathcal A_l/\mathcal B_l\lesssim 1/d_s$，故有 (3)。

取 $B$ 是含 $i$ 的边长 $s$ 格块，$P$ 是同心半径 $5s$ 盒。令 $m$ 为 $A_w,\ w\in P$ 的 $99.99999\%$ 分位数。给定下述误差
$$
 \begin{aligned}
   E_i={}&\operatorname{av}_{z\in D_r(i)}
       \frac{(G_\infty-G)(i,z)
                 +\operatorname{av}_{w\in P}(G_\infty-G)(w,z)}{g_r}\\
      &+\operatorname{av}_{w\in P}
               \frac{(G_\infty-G)(i,w)}{g_s}
       +\operatorname{av}_{u\in V_1,v\in V_2}
               \frac{(C_\infty-C)(2i-u-v)}{b_s g_s} ,
 \end{aligned}                                                       \tag{4}
$$
其中 $D_r(i)=\{z:r\le|z-i|\le 2r\}$，$V_1,V_2$ 取在 $P$ 中如[局部占据的结论](palm.md#结论)。
若 $E_i$ 充分小，则
$$
      \boxed{\quad
           c m\le A_i\le P_i(s;q)
                  \le C m+C\,\frac{d_r}{d_s} P_i(S;q_0).
      \quad}                                                        \tag{5}
$$
左侧 $cm$ 另要求[局部占据](palm.md#结论)中 $E(q)$ 充分小。确实由该文 (2)，好行集合的补占比可取低于分位尾部的一半，而好行平均至少为分位尾部固定倍数乘 $m$。

为证右侧，先由 (4) 的首项选 $z$，使 $G(i,z)\gtrsim g_r$ 且除 $P$ 的任意小固定比例外，$G(w,z)\gtrsim g_r$。末两项给出固定正比例的 $u\in V_1,v\in V_2$ 满足
$$
       G(i,u),G(i,v)\gtrsim g_s,\qquad C(2i-u-v)\gtrsim b_s g_s.
$$
还可要求 $G(u,z),G(v,z)\gtrsim g_r$ 且 $A_u,A_v\le m$，因为每个 $V_j$ 至少占 $P$ 的 $10^{-6}$。由
$$
       C(2i-u-v)G(i,z)
             \le C(2i-u-z)G(i,v)+C(2i-v-z)G(i,u)
$$
每对给出一个可用于 (1) 的点。所得集合的 $A$ 平均至多为 $m$。将 (1) 与 (3) 合用得到 (5)。两式都允许 $f$ 有支撑经过本盒的部分，不要求 $A_i$ 可与起图的值比较。
