# 给定角时间以后，任意非负磁窗的负阶矩

研究推导，待复核。沿用[角时间的条件矩](clockpower.md)。以下每点仍是 XY，无场。有限图 $V$，普通键强 $\beta$，角时间表写为 $u_e=e^{-\tau_e/2}$，由普通自由真空得到的律为 $P_\beta$。给定 $u$ 的角点积矩阵为 $G_u$，普通点积矩阵为 $G_\beta$。对逐点非负的非零实表 $a$ 令
$$
                 X(u)=a^{\mathsf T}G_u a.
$$

## 结论

固定正紧温度区间，存在 $c>0$，使对区间中任意 $\beta<\beta'$，置 $\eta=\min(1,c(\beta'-\beta))$，有
$$
 \boxed{\qquad
         \left[\mathbb E_{P_{\beta'}} X^{-\eta}\right]^{-1/\eta}
                      \ge c_\eta\,a^{\mathsf T} G_\beta a .
      \qquad}                                                       \tag{1}
$$
常数与图、窗口、权重和点数无关。特别，$P_{\beta'}$ 下 $X\le r\,a^{\mathsf T}G_\beta a$ 的概率至多 $C_\eta r^\eta$。这里没有在每条边另外保留普通键强。

实际上有以下允许跨越零阶的比较。写
$$
              M_{\beta,q}(F)=\big(\mathbb E_{P_\beta}F^q\big)^{1/q},
       \qquad M_{\beta,0}(F)=\exp(\mathbb E_{P_\beta}\log F).
$$
若 $F>0$ 逐坐标不减且
$$
          0\le \log F(v)-\log F(u)
                            \le L\sum_e (v_e-u_e)
                                  \qquad(0<u\le v<1),              \tag{2}
$$
则对任意有限实数 $q\ge q'$ 有
$$
       \boxed{\quad
           M_{\beta,q}(F)\le M_{\beta',q'}(F)
              \quad\text{只要}\quad L(q-q')\le c_0(\beta'-\beta).
                   \quad}                                           \tag{3}
$$
$c_0>0$ 只依赖正紧温度区间。上式甚至不要求 $F$ 是角读数。除单个 $X$ 外，满足同一 $L$ 的正函数的有限上、下确界也满足 (2)，在不空的情况下可由连续性推广到无限族。

## 磁窗的逐边依赖

对 $X$ 有 (2)，$L$ 为绝对常数。非负系数及[条件荷导数 (2)](cable.md#结论)给出单调性，且
$\partial_{u_e}\log X\le1/u_e$。对 $u_e\ge1/2$ 已足够。对 $u_e\le1/2$，热核
$$
        W_u(v)=\sum_{n\in\mathbb Z}u^{n^2}e^{\mathrm i n v}
$$
在 $0\le u\le1/2$ 有统一的正下界和有界的 $u$ 导数。确实 $u>0$ 时为圆周热核，$u=0$ 时为一，级数及一次导数一致收敛。$X$ 的积分插入正好是 $\left|\sum_i a_i z_i\right|^2$，故在分子、分母分别用 $|\partial_u W_u|\le C W_u$ 即可。若单测两个不同点之间的点积，则这个插入不再非负，不能用该步骤推出 (2)。

## 对数方向的比较

先说明对任意有界递增函数 $B$ 有
$$
             \partial_\beta\mathbb E_{P_\beta} B
                   \ge c_0\sum_e\operatorname{Cov}_{P_\beta}(B,u_e)
                                  \qquad\text{几乎处处}.              \tag{4}
$$
取 $\delta>0$ 充分小，将每条边的时间先验从 $\rho_\beta$ 换成 $\rho_{\beta+\delta}$，单边密度比为 $R(u)$。由[两个温度的一步估计](clockpower.md#一步读出)，$R$ 不减，且对 $P_\beta$ 的任一单边边缘 $\mu$ 和任一递增函数 $\psi$，
$$
          \operatorname{Cov}_{\mu}(\psi,R)
                       \ge c_0\delta\operatorname{Cov}_{\mu}(\psi,u).
$$
确实对上集指标，$R$ 在两侧的均值差至少 $c_0\delta$，而 $u$ 的差至多一。条件于 $u_e$ 后 $B$ 的条件均值递增，由格条件即知。应用此式，再按[多边同时改动的一阶展开](clockpower.md#沿普通温度积分)，得到 (4) 和关于温度的局部 Lipschitz 性。这里 $B$ 可取负值。

若 $q\ne0$，写 $Y=F^q,\ \epsilon=\operatorname{sgn}q$。因为 $\epsilon Y$ 不减，且 $L\sum u_e-\log F$ 不减，按 Jensen 及正关联，
$$
    \operatorname{Ent}_{P_\beta}Y
       \le \operatorname{Cov}_{P_\beta}(Y,\log Y)
       \le |q| L\sum_e\operatorname{Cov}_{P_\beta}(\epsilon Y,u_e)
       \le |q|L c_0^{-1}\epsilon\,\partial_\beta\mathbb E_{P_\beta}Y.
$$
由 (2) 和有限边数，$F$ 在整张表的所有取值中都有正下界与有限上界，这两界允许依赖图。故可以对任何 $q$ 微分。将上式除以 $q^2\mathbb E Y$ 即为
$$
           \partial_q\log M_{\beta,q}(F)
                   \le L c_0^{-1}\partial_\beta\log M_{\beta,q}(F).
$$
沿直线积分，遇到 $q=0$ 时用连续性。与前引温度积分一样，先在几乎每条平行线段上使用，再作极限，得到 (3)。

## 从正阶到负阶

取 $F=X$。按给定角时间表的 Jensen 和[普通配对式 (2)](../../../ising-to-o-n/work/loop/overlap.md#极点以内)，
$$
       \mathbb E_{P_\beta} X^2
            \le\left\langle\left|\sum_i a_i z_i\right|^4\right\rangle_\beta
            \le2(a^{\mathsf T}G_\beta a)^2 .
$$
又 $\mathbb E X=a^{\mathsf T}G_\beta a$。故至少以 $1/8$ 的概率 $X$ 达到均值的一半。于是 $M_{\beta,\eta}(X)\ge(1/2)8^{-1/\eta} a^{\mathsf T}G_\beta a$。取 $c\le c_0/(2L)$，用 (3) 到 $q'=-\eta$ 就是 (1)。

若只关心几何平均，另有不需要用小正阶的估计。对 (2) 中 $F$，采用 (4) 和正关联，
$$
     \operatorname{Var}_{P_\beta}(\log F)
                      \le L c_0^{-1}\partial_\beta\mathbb E_{P_\beta}\log F .
                                                                    \tag{5}
$$
令 $m=\log(a^{\mathsf T}G_\beta a)$，温度 $s\ge\beta$。$P_s$ 的 $X$ 仍以至少 $1/8$ 的概率满足 $\log X\ge m-\log2$。故 $y(s)=m-\log2-\mathbb E_{P_s}\log X$ 在为正时满足 $-y'\ge c\,y^2$。积分得
$$
             \mathbb E_{P_{\beta'}}\log X
                    \ge\log(a^{\mathsf T}G_\beta a)-\log2
                                                   -C/(\beta'-\beta).
$$

## 全格任意非负磁窗与局部化

在三维最近邻全格中，$P_{\beta'}$ 先取普通自由真空的时间表，$G^\tau$ 取[给定时间的全格自由核](quenched.md)。对任意非负有限支撑 $a$ 有
$$
 \boxed{\quad
       \left\|\frac{a^{\mathsf T}G_\beta a}{a^{\mathsf T}G^\tau a}
                  \right\|_{L^\eta(P_{\beta'})}\le C_\eta .
       \quad}                                                       \tag{6}
$$
事实上有限盒中的 (1) 可以只将抽时间的图先扩大到全格，因[角时间的随机序](quenched.md#先验条件尾与增大图)。再令读点积的有限盒穷竭即可。对同一张时间表，给定全部时间后的条件角律未必预先指定为这个自由态，本式仍对上述自由核成立。

对 $\beta_\chi<\beta<\beta'\le\beta_c$，令 $R=2^n$，取 $a$ 为 $Q_R$ 的指示。由[二点下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)和 (6)，对每个 $d>1/\eta$，几乎必然所有充分大 $n$ 都有
$$
        \frac1{|Q_R|}\sum_{x,y\in Q_R}G^\tau(x,y)
                     \ge c n^{-d}\sum_{x\in Q_R}G_\beta(o,x)
                         \gg n^{-d} R^{3/2} .
$$
若只在 $Q_{A R}$ 内读核，仍有同一结论。确实普通 $Q_{A R}$ 在内盒中有全格同温度的固定倍二点下界，用[普通链的触面损失](slice.md#平面上有一个幂次差距)及固定的轴向下降倍数选 $A$ 即可。

上述下界至少说明 $G^\tau$ 作为 $\ell^2$ 算子无界。它单独不证明任一固定根的行和发散，因为同一盒中每个根的行和未作统一比较。
