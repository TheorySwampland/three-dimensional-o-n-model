# 从多重荷端读第一条路的全过程

研究推导，待复核。取[整块球面削弱](physical.md)的同阶序列，$N=d=3,4$，齐次偶周期图，$M=u^5,\ h\asymp u^{11},\ h(M-hM')\gtrsim u^{16}$。本页从 $i$ 向场端读一条路，所有中途读数都取真实削弱图。三枚同号荷和四枚同号荷的第一条路，必须在一组固定正概率的样本上维持有界的条件 Hellinger 距离平方和。与此同时，$i$ 处真实磁化仍须增大 $u^{-4}$ 阶。

## 逐步的密度比

给定真实削弱表 $p$，普通边为 $J_{ab}p_a p_b$，场为 $h p_a X_a$。以 $\langle\ \rangle_p$ 记角均值，$z=X+\mathrm iY$。将外腿所在点的削弱因子也计入，令
$$
     C_j(p)=p_i^j\langle z_i^j\rangle_p,\qquad
     L_j(a,p)=p_a p_i^j\langle z_a z_i^j\rangle_p,\qquad j\ge0 .
$$
特别 $C_0=1$。写 $p'=p^{a,v}$ 只将 $p_a$ 乘 $\sqrt v$，置
$$
          d\lambda(v)=\frac d2 v^{d/2-1}\,dv,\quad
              R=\frac{Z(p')}{Z(p)},\qquad 0<v<1 .
$$
则
$$
        L_j(a,p)=\frac{p_a^2}{d}
           \int R\left[h C_j(p')+
                         \sum_{b\sim a}J_{ab} L_j(b,p')\right]d\lambda(v).
                                                                    \tag{1}
$$
在 $a$ 处使用球内散度式，方向 $e_X+\mathrm i e_Y$ 作用在已有的 $j$ 枚同号腿上恒为零，故 $a=i$ 时仍成立。

从 $a=i,p=\mathbf1$ 开始，按 (1) 右边除以左边作转移。第一项在 $p'$ 终止，第二项去 $(b,p')$。记该路径律为 $\mathbb P_j$，起点分母是 $c_{j+1}=\langle z_i^{j+1}\rangle_{\mathbf1}$。这是从 $j+1$ 枚同号腿中抽取指定一枚至场的路。每一步只记录位置和所扣平方份额。有限图中路径几乎处处终止，由原式迭代的阶乘尾即得。写 $\mathcal F_n$ 为前 $n$ 步的资料，终止以后状态固定。对每个 $j\ge0$，
$$
       R_j(n)=
       \begin{cases}
             L_j(a,p)/L_2(a,p),&\text{当前尚未终止},\\
             C_j(p)/C_2(p),&\text{已经终止}
       \end{cases}
$$
是 $\mathbb P_2$ 下的正鞅，且
$$
          \left.\frac{d\mathbb P_j}{d\mathbb P_2}\right|_{\mathcal F_n}
                  =\frac{R_j(n)}{R_j(0)},\qquad
                         R_j(0)=c_{j+1}/c_3 .                       \tag{2}
$$
确实一步的增量比是相邻读数的比，沿路相消。终止状态保留所有已读资料，同一密度式在整条路上成立，因此可直接在任意停时使用。

## 必须保留的一组轨迹

设 $p^{\rm end}$ 是终止时的表。有 $c>0$ 和 $\mathbb P_2$ 概率至少为 $c$ 的事件，其上同时有
$$
 \boxed{\begin{aligned}
   &p^{\rm end}_i\gtrsim1,\qquad
       C_1(p^{\rm end})\asymp u,\quad C_2(p^{\rm end})\asymp u^4,
                                      \quad C_3(p^{\rm end})\asymp u^9,\\
   & u^{-4}\lesssim R_0(n)\lesssim u^{-10},\qquad
     u^{-3}\lesssim R_1(n)\lesssim u^{-5},\qquad
                     R_3(n)\asymp u^5\qquad(\text{所有 }n).
 \end{aligned}}                                                       \tag{3}
$$
同一序列上 $c_3\asymp u^{15},\ c_4\asymp u^{20}$。取 $j=0,1,3$ 时令
$$
     D_j=\sum_{n\ge0}
        \mathbb E_2\!\left[
                \left(1-\sqrt{R_j(n+1)/R_j(n)}\right)^2
                                        \,\middle|\,\mathcal F_n\right] .
$$
这是沿路把当前状态下两种下一步分布的平方根密度差平方积分后相加。仍可在 (3) 的正概率事件中同时要求
$$
       \boxed{\quad D_3\le C,\qquad
               D_1\le 2\log(1/u)+C,\qquad
               D_0\le 6\log(1/u)+C .\quad}                           \tag{4}
$$
所以在从三枚改为四枚时，全路径的条件差预算无需付对数。另一方面，[真实放大 (5)](physical.md#同阶序列)的差商和在此处按 $i$ 至场的顺序计算，仍至少为 $8\log(1/u)/(d-2)-C$，因为初末值已经满足同样的比值。

### 两种读路顺序之间的一次终端积分

先说明 (3) 第一行。按[整块前缀 (4)](physical.md#同阶序列)，在 $\mathcal Q_i$ 由 $h$ 端向 $i$ 读取时，可取一批路和衰减表，其 $m_i(p)A_i(p)$ 加权质量至少 $c u^{16}$，在其上三个未乘本点半径的读数分别与 $u,u^4,u^9$ 同阶。故 $A_i(p)$ 加权质量至少 $c' u^{15}$。由[反向前缀的端点费用 (10)](../disorder/charge.md#反向前缀)和有限荷度数的指数矩，还可要求在 $i$ 以前从 $i$ 出发的次数 $v_i$ 不超过固定 $L$。确实 $v_i>L$ 时该页 (10) 右端的多项式代价连同这一事件，在三枚荷的真实图中至多花 $C e^{-c L} c_3$，而 $c_3\le u^{15}$。

固定步列，把反向前缀 $\mathcal Q_i$ 和 $\mathbb P_2$ 的路都写成相同的几何步列，前者少在末点 $i$ 扣一次平方份额。其它点的终值表和步列的公共系数保持不动。在 $\mathcal Q_i$ 在点 $l$ 出发 $v_l$ 次时，令 $t_l=p_l^2$ 表示最终平方。若 $v_l\ge1$，积分掉其它时间变量后，这一坐标的因子是
$$
      \frac{(1-t_l)^{v_l-1}}{2^{v_l}(v_l-1)!}\,
            t_l^{d/2-1+\mathbf1_{l=i}/2}\,dt_l ,
$$
零次时在一取单位质量。确实每次削弱变量在后面出现的两端数为两倍后续出发次数加 $\mathbf1_{l=i}$，转成连续递减的各次剩余平方后只留下单纯形体积。另有最终配分比和 $A_i(p)$，以及共同因子 $h\prod J$。

在 $c_3\mathbb P_2$ 上由 (1) 同样换元，其它点的因子完全相同。$i$ 点的新因子是
$$
               \frac{(1-t_i)^{v_i}}{2^{v_i+1}v_i!}\,
                          t_i^{d/2-1}\,dt_i ,
$$
并把原来的 $A_i(p)$ 换成 $t_i A_i(p)$。这也包括零步路。鉴于 $v_i\le L$，只要两处都在例如 $t_i\in[1/4,1]$ 取量，固定区间 $[1/4,1/2]$ 上的新质量就控制全部旧质量的固定比例。理由是给定其它点，$Z(p)$ 在本点的比值有一致上下界，且对 $j=1,2,3$ 有
$$
                  \langle z_i^j\rangle_p
                      \asymp p_i^j\langle z_i^j\rangle_{p_i=1}.
$$
这是固定荷的本点非负展开至少有 $j$ 枚端头，未削弱时按[度数指数矩](../disorder/charge.md#有限荷下的局部度数)可只留有界度数。为不把很小的旧 $p_i$ 变成常数量级，先去掉旧 $p_i<\eta$ 的部分。这部分的 $A_i$ 加权质量至多为 $C_L\eta^d\mathcal Q_i(A_i)\le C'_L\eta^d u^{15}$，由刚写出的密度与本点比较即可。故可先固定 $\eta>0$，把其余旧 $t_i$ 全部换到 $[1/4,1/2]$，保持三个同阶关系并保留固定比例的质量。由 $c_3\le u^{15}$ 得 (3) 第一行及 $c_3\gtrsim u^{15}$。改用 $c_4\mathbb P_3$，在同一批上多出 $C_3/C_2\asymp u^5$，即得 $c_4\gtrsim u^{20}$，反向界是同号上界。

### 停时和平方根

由 (2) 和 $c_{j+1}\le M^{j+1}$，$R_j(0)\le C u^{5(j-2)}$。正鞅最大不等式给 (3) 第二行的上界，失败概率可任意小。下界用终端事件上的各个 $R_j(\infty)$。若在终端之前下穿其所需下界的 $\delta$ 倍，则由该停时的条件 Markov 不等式，仍满足终值下界的概率至多为 $\delta$。取 $\delta$ 充分小即可。

记 $d_j(n)$ 为 $D_j$ 中第 $n$ 项。由正鞅等式，
$$
       \mathbb E_2[\sqrt{R_j(n+1)/R_j(n)}\mid\mathcal F_n]
                                 =1-d_j(n)/2\le e^{-d_j(n)/2}.
$$
因此 $\sqrt{R_j(n)/R_j(0)}\exp(\tfrac12\sum_{l<n}d_j(l))$ 为非负上鞅，终值均值至多一。在已有的终端事件上，三个平方根的下界分别为 $c u^3,c u,c$。由 Markov 不等式可再舍去任意小概率得到 (4)。

本页没有将 (4) 的 $D_3$ 直接与 (2) 式读数之外的单点磁化作比较。若沿满足 (3) 的路能用 $o(\log(1/u))$ 控制[真实访问差商](physical.md#同阶序列)之和，就会排除此同阶序列。
