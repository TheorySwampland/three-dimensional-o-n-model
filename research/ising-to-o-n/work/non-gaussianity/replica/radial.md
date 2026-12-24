# 固定同号标签以后，一条普通桥的径向方程

**研究推导，待复核。** 有限连通铁磁图、零场单位球面，固定有限 $N\ge2$，记 $\kappa=N/2$。取正的平方半径表 $q$，在作用和每根标签上都使用实际自旋 $\sqrt{q_i}\,s_i$。$\langle\cdot\rangle_q$ 是此图上的期望，$H(q)$ 是配分乘 $\prod_i q_i^{\kappa-1}$。令 $z_i=\sqrt{q_i}(s_i^1+\mathrm i s_i^2)$，各窗非负且非零。对 $P=\prod_{\ell=1}^k z_{f_\ell}$，定义
$$
     a(q)=\langle P e^{\bar z_W}\rangle_q,\qquad
     A_i(q)=\langle z_i P e^{\bar z_W}\rangle_q,\qquad
     B_i(q)=\langle z_i\bar z_W\rangle_q,\qquad
     u_i(q)=\frac{A_i(q)}{a(q)B_i(q)}.
$$
由[同向标签比较](coefficient.md#一个带号方向)，$0<u_i\le1$。本页始终假定正边图连通。$i$ 为每次移动以后的真实格点，$W$ 不必是点。

## 向前消耗一段停留

边强写作 $J_{ij}$。有
$$
 \begin{aligned}
        \partial_{q_i}(H A_i)
             &=\tfrac12\sum_j J_{ij}H A_j + W_i H a,\\
        \partial_{q_i}(H B_i)
             &=\tfrac12\sum_j J_{ij}H B_j + W_i H .
 \end{aligned}                                                       \tag{1}
$$
左边两式当 $q_i$ 降为零时的原函数皆为零。确实同号标签不能互接，在 $A_i$ 中先读 $i$ 到指定 $W$ 的普通桥，其余 $k$ 条留在余图。全部反端是同一 $W$，接法数与指数中的阶乘恰消。按[实际时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)，第一段停留 $\sigma$ 积分后得到
$$
    H(q)A_i(q)=\int_0^{q_i}
           \left(\tfrac12\sum_j J_{ij}H A_j+W_i H a\right)
                                             (q-\sigma\delta_i)\,d\sigma .
$$
换元后求导即得，空标签同理。若再在反端固定若干负标签，可适用同一论证，但只将首根正标签接到 $W$ 已不能计入其它可能的终点。

置
$$
     r_{ij}(q)=\tfrac12 J_{ij}B_j(q)/B_i(q),\qquad
     d_i(q)=W_i/B_i(q),\qquad
     v_i(q)=\partial_{q_i}\log a(q).
$$
则
$$
   \boxed{\quad
     \partial_{q_i}u_i
       =\sum_j r_{ij}(u_j-u_i)+d_i(1-u_i)-u_i v_i .
    \quad}                                                          \tag{2}
$$
沿归一的普通 $i\to W$ 桥，当前位置 $X_t$ 以速率一消耗所处点的平方半径，速率 $r_{X_t j}$ 跳至 $j$，速率 $d_{X_t}$ 结束。确实，留在 $i$ 且未结束至时间 $s<q_i$ 的概率等于 $(H B_i)(q-s\delta_i)/(H B_i)(q)$，再用 (1) 求导。用 $q(t)$ 记尚余平方半径，桥长为 $T$。令 $u$ 在结束状态取一，则对任何前缀停时 $\tau\le T$，
$$
    \boxed{\quad
      \frac{a(q(\tau))u_{X_\tau}(q(\tau))}{a(q)}
      = \mathbb E_{iW}\!\left[
         \left.\frac{a(q(T))}{a(q)}\right|\mathcal F_\tau\right].
       \quad}                                                       \tag{3}
$$
这是用余图继续普通桥并把其余 $k$ 枚标签在末图上求积。终值有界，因为固定图上 $a$ 在闭半径盒有界。特别是在任意固定历史上，已出现的 $a$ 可作为未来期望的上界。未将 $a(q(t))$ 本身断言为超鞅。

只要求未结束时 $q(t)$ 留在严格正的紧区，对停止于离区或更早的 $\tau$，有
$$
     \mathbb E_{iW}u_{X_\tau}(q(\tau))-u_i(q)
                =\mathbb E_{iW}\int_0^\tau u_{X_t}(q(t))v_{X_t}(q(t))\,dt .
                                                                    \tag{4}
$$
左边的阶差来自沿桥的生成元，在 (2) 用 $-\partial_{q_i}$ 而非正号。取整个终点时可用这些停止的极限理解右边。若 $v_i\ge0$，则单调收敛给整段积分。

## 改用有旧标签的一条桥

令 $\mathbb P_{iW}^{P}$ 是有 $k$ 条旧标签到 $W$ 时新桥的归一边缘。由 (3) 除以 $u_i(q)$ 即得前缀密度。新桥的步率与结束率为
$$
                 r_{ij}\frac{u_j}{u_i},\qquad d_i\frac1{u_i}.
$$
在 $q(t)$ 的严格正紧区停止，令 $\Phi(x)=x\log x-x+1$。则
$$
 \begin{aligned}
    &D_{\rm KL}\big(\mathbb P_{iW}^{P}|_{\mathcal F_\tau}
                            \,\big\|\,\mathbb P_{iW}|_{\mathcal F_\tau}\big) \\
    &\quad=\mathbb E_{iW}^{P}\int_0^\tau
            \left(\sum_j r_{X_t j}\Phi(u_j/u_{X_t})+
                         d_{X_t}\Phi(1/u_{X_t})\right)(q(t))\,dt \\
    &\quad=\mathbb E_{iW}^{P}\left[
           \log\frac{u_{X_\tau}(q(\tau))}{u_i(q)}
                                  -\int_0^\tau v_{X_t}(q(t))\,dt\right].
 \end{aligned}                                                      \tag{5}
$$
最后一行直接对前缀密度取对数。第二行将对数密度写为各次跳跃及结束的对数率比之和，再减去两种总率之差的时间积分。按新桥的瞬时跳率平均得到 $\Phi$。局部化使速率和对数率比均有界，零边和零结束率可直接略去。

在 $N=2$ 时 $v_i\ge0$。事实上按 $W$ 标签展开，$a$ 是平面角图的非负荷矩和，每项还带外腿的实际半径。任一荷矩对每条边不减，可用[平面两份角的正关联](../intersection/response.md)中的 Ginibre 比较。故在这一条件下
$$
    u_i(q)=\mathbb E_{iW}\exp\left(-\int_0^T v_{X_t}(q(t))\,dt\right),
        \qquad
    D_{\rm KL}(\mathbb P_{iW}^{P}\|\mathbb P_{iW})
                         \le-\log u_i(q).                          \tag{6}
$$
第一式由 (3) 及沿停留求对数导数，在有限图正半径终止几乎必然。第二式也可直接用全程密度逐点至多 $1/u_i(q)$。

## 横色的局地方程

回到 $N\ge3$ 的单位半径，在所有点给定平面以外的实坐标 $U_i=(s_i^3,\ldots,s_i^N)$。写 $Y_i=s_i^3$，此时 $q_i=1-|U_i|^2$，角图用上文的 $N=2$。定义
$$
     \rho_i(U)=e^{\sum_{ab} J_{ab}U_a\cdot U_b}H(q)A_i(q),\qquad
     \rho_0(U)=e^{\sum_{ab} J_{ab}U_a\cdot U_b}H(q)a(q)
$$
其中和按无向边，$\rho_0$ 下标只表没有活动标签。则
$$
     \partial_{Y_i}\rho_i
           =\sum_j J_{ij}(Y_j\rho_i-Y_i\rho_j)-2W_iY_i\rho_0 .      \tag{7}
$$
直接用 (1) 及 $\partial_{Y_i}q_i=-2Y_i$ 即得。因为剩下的平面维数为二，球面投影到 $U_i$ 的密度在单位球内为常数。$\rho_i$ 在 $|U_i|=1$ 为零，故该式可直接作分部积分。若把活动标签的符号换成负号，保留的正标签均固定位置，则末项改为对该位置逐个移去正标签后的密度乘 $-2Y_i$ 求和。这是[保留零方向的角流](shear.md#两个分离的截面)的一阶局部读法。

一般球面上 (1)–(5) 直接有效，(6) 的非负杀率只在平面条件化以后使用。原图中 $u_i$ 趋一，尚不能据此说条件角图中的 $u_i$ 在同一概率下也趋一，因为给定横色后 $a(q)B_i(q)$ 的平均未必等于两者均值的乘积。
