# 由初始角图控制逐次删圈中的平方跳差

**研究推导，待复核。** 取[逐图删圈](../schur/depletion.md)中的有限零场铁磁图，$N=3,4$，各点入射边强之和有统一上界。本文将其中 $J(q_s)$ 的期望与算子范数归到一张**初始**条件 XY 图。单次跳差可以取绝对值并沿整条根闭迹加总。关键是用真前缀的后验上界及对偶 Doob 不等式，不要求沿任一确定的删圈步列有磁核单调性。

## 一条桥

给定 $0<q\le1$，以 $V_q(i,j)=\langle z_i\bar z_j\rangle_q$ 为普通桥质量，$z$ 是带实际半径的前两实色组成的复坐标。以 $\rho_q$ 表这两个实色所在平面 $A$ 的平方振幅表 $a$ 的边缘。给定 $a$，角图上写
$$
 \begin{aligned}
    G^a(j,k)&=\langle z_j\bar z_k\rangle_{A,a},\\
    U_i^a(j,k)&=\langle z_i^2\bar z_j\bar z_k\rangle_{A,a},\\
    M_i^a(j,k)&= U_i^{a^{i\uparrow}}(j,k),
       \qquad a^{i\uparrow}_i=1,\qquad a^{i\uparrow}_u=a_u\ (u\ne i).
 \end{aligned}
$$
在 $a^{i\uparrow}$ 中把第 $i$ 点的平方振幅补足到一，含所在边强和外腿。$G,U,M$ 都逐项非负且随 $a$ 逐坐标不减，由圆周 Ginibre 即得。

从任一非负窗 $w$ 向另一非负窗 $f$ 读一条普通桥 $\sigma$，记 $d\mu^q_{wf}$ 为[保留绝对时间的测度](../traceaxis/active.md#普通链的绝对时间)。沿桥用实际时间 $t$，当前位置 $i_t$，已走时间逐点从 $q$ 扣除得 $q_t$，寿命为 $\zeta$。定义
$$
  W_{jk}(\sigma)=\int_0^\zeta
                |\partial_{q_{i_t}}V_{q_t}(j,k)|\,dt,\qquad
  D^a(\sigma)=\sum_i T_i^\sigma M_i^a .
$$
特别 $|V_{q-T^\sigma}-V_q|$ 逐项不超过 $W$。对任意预定的非负矩阵 $H$，用 $(C,H)=\sum_{jk}C_{jk}H_{jk}$。对 $1\le p<\infty$ 有
$$
 \boxed{\quad
  \int (W,H)^p\,d\mu^q_{wf}
     \le (C p)^p\,\mathbb E_{a\sim\rho_q}
             \int (D^a,H)^p\,d\mu^a_{wf} .
       \quad}                                                       \tag{1}
$$
右边的桥在给定 $a$ 的 XY 图上读，时间照旧用实际时间。$C$ 只依赖 $N$ 和入射边强界。两侧可同时限定积分只计预先指定位置处的导数和 $T_i^\sigma$。

### 把求导位置补足

[双向导数 (1)](../traceaxis/slope.md#普通两点和一枚标记)及振幅分解给
$$
       |\partial_{q_i}V_q(j,k)|
            \le C q_i^{-2}\mathbb E_{\rho_q} U_i^a(j,k)
            \le C'\mathbb E_{\rho_q} M_i^a(j,k).
$$
确实 $U_i^a\le C a_i^2 M_i^a$。在角图的分子逐边展开，若两枚负腿中有 $h$ 枚位于 $i$，显式半径贡献为 $(\sqrt{a_i})^{2+h}$，平衡所需的相邻边副本至少为 $2-h$ 枚。各项系数非负，故与补足以后的分子相比至多乘 $a_i^2$。单星变动给配分比固定上界，$a_i\le q_i$ 即得。这一步允许重合点或任意小的 $q_i$。

### 在真实前缀撤掉条件投影

若总质量为零则 (1) 平凡。否则将左边普通桥归一，按[共同染色 (2)](../traceaxis/color.md#一份公共的底层测度)把它放在 $A$，以 $a_0$ 表原振幅。等价的未归一联合律正是右边的 $d\rho_q(a_0)d\mu^{a_0}_{wf}(\sigma)$。$\mathcal H_t$ 只读无色桥到 $t$ 的实际历史，包括本次停留中已走过的时间，不预读停留总长或终点。对 $t<\zeta$，
$$
   \mathbb E_{\rho_{q_t}} M_{i_t}^a(j,k)
      \le \mathbb E[M_{i_t}^{a_0}(j,k)\mid\mathcal H_t].
$$
这是[真前缀 (4)–(5)](../traceaxis/color.md#有终点后验的前缀)。停留中平移当次时间微元仍得同一后验，具体先对 $a_0$ 扣掉已读的时间，余振幅按 $\rho_{q_t}$ 乘当前 $A$ 图的 $i_t\to f$ 响应再归一。$M$ 和该响应都递增，振幅有格条件。再把已走时间补回 $a_0$ 只会增加 $M$。

置 $F_t=\mathbf1_{\{t<\zeta\}}(M_{i_t}^{a_0},H)$。因此 $(W,H)\le C\int \mathbb E[F_t\mid\mathcal H_t]dt$。若 $Y\ge0$，则
$$
   \mathbb E Y(W,H)
       \le C\,\mathbb E\!\left[
               \sup_t\mathbb E[Y\mid\mathcal H_t]\cdot\int F_t\,dt\right]
       \le C p\|Y\|_{p'}\left\|\int F_t\,dt\right\|_p ,
       \qquad p'=\frac p{p-1}.
$$
用右连续的桥资料和 Doob 最大不等式，$p=1$ 直接用上确界范数。寿命有界于 $\sum_i q_i$，单图上的积分有限。对偶并补回总质量得 (1)。特别这里的 $p$ 是对偶侧的最大不等式常数，不随经过的点数增加。

## 多次删圈

令 $S$ 为任意非空点集，$P$ 表向 $S$ 的限制，$\alpha=N/2$。在 $q$ 上对每个 $x\in S$ 给根闭迹 $\sigma$ 强度 $\alpha\,d\mu^q_{xx}$，跳至 $q-T^\sigma$，从全一表开始记时刻 $s$ 的表为 $q(s)$。对一跳写 $\Delta V=V_{q-T^\sigma}-V_q$，置
$$
 \begin{aligned}
   J(q)&=\alpha\sum_{x\in S}
                \int\Delta V P^*P\Delta V\,d\mu^q_{xx},\\
   J_s^A(a)&=\alpha\sum_{x\in S}
       \int D^a P^*P D^a\,e^{-s T^\sigma(S)}d\mu^a_{xx},
       \qquad T^\sigma(S)=\sum_{i\in S}T_i^\sigma .
 \end{aligned}
$$
$J_s^A$ 在初始振幅 $a$ 上计算。则对任意预定实列 $h$ 有
$$
   \boxed{\quad
         \mathbb E J(q(s))(h,h)\le
                 C\,\mathbb E_{a\sim\rho_{\mathbf1}} J_s^A(a)(|h|,|h|).
        \quad}                                                     \tag{2}
$$
对依赖当前图的列，则在给定 $q$ 后对每个 $h$ 同时有
$$
     J(q)(h,h)\le C\,\mathbb E_{a\sim\rho_q}
                                      J_0^A(a)(|h|,|h|).           \tag{3}
$$
(3) 是 (1) 取 $p=2$，对 $j\in S$ 逐行用 $H=\delta_j|h|^\top$，再对根求和。

为证 (2)，在初始 $\rho_{\mathbf1}$ 下取 $a_0,b_0=\mathbf1-a_0$，在两组分量上分别作独立删圈，强度各用本组维数的一半乘该图的根闭迹测度。任一时刻的两张余表写为 $a_s,b_s$。则两表相加恰按 $q(s)$ 演化，且给定迄今全部无色历史后 $a_s$ 服从 $\rho_{q(s)}$。事实上总强度为 $\sum_{x\in S}q_x(s)$，没有新圈时不改变振幅后验；发生一跳时按[两块卷积 (2)](../traceaxis/color.md#一份公共的底层测度)，两种颜色各自给同一未归一无色测度乘本组维数的一半，扣去时间以后两种颜色均给所述余振幅。有限图总跳率有界，逐跳即得。

将 (3) 的右边平均，改用 $a_s$。在新根闭迹的被积函数中 $D^{a_s}$ 逐项上控为 $D^{a_0}$。给定 $a_0$ 时这一项仅依赖新根闭迹的实际时间，故对旧的 $A$ 图删圈用[时间衰减 (6)](../traceaxis/active.md#时间衰减)，补回新根闭迹的初图测度及所写指数，即得 (2)。

## 算子范数

记 $K^a(x,i)=\langle z_x^2\bar z_i^2\rangle_{A,a}$，定义逐项非负对称矩阵
$$
 \begin{aligned}
   R^a_{xik}
     &=\min\left\{
          \tfrac12 K^a(x,i),\ \tfrac12 K^a(x,k),\ \tfrac12 K^a(i,k),
                   \ G^a(x,i) U_k^a(x,i),\
                     G^a(x,k) U_i^a(x,k),\
                     G^a(i,k) U_x^a(i,k)
                      \right\},\\
   M(a)&=\alpha\sum_{x\in S}\sum_{i,k}
                     R^a_{xik}\,M_i^a P^*P M_k^a .
 \end{aligned}
$$
对 $1\le l<\infty$ 有
$$
   \boxed{\quad
    \left(\mathbb E\|P J(q(s))P^*\|_{\rm op}^l\right)^{1/l}
       \le C
         \left(\mathbb E_{\rho_{\mathbf1}}\|P M(a)P^*\|_{\rm op}^l\right)^{1/l}.
        \quad}                                                     \tag{4}
$$
同样可去掉最外两枚 $P,P^*$。

为此有
$$
                \int T_i^\sigma T_k^\sigma\,d\mu_{xx}^a
                     \le R^a_{xik}.
$$
在根闭迹的两个时刻切开，两个次序各给三条共用时间表的指定桥 $x\to i,\ i\to k,\ k\to x$ 的质量，次序反向取值相同。即使点重合仍按两个标记的先后计。因此左端关于三点全对称。舍弃一枚 $T_k^\sigma\le1$ 后余下 $K^a(x,i)/2$。另一种估计先读 $x\to i$，其余两桥的质量是当前图的 $U_k(x,i)/2$，由 Ginibre 放大到初图。乘两个次序得 $G^a(x,i)U_k^a(x,i)$。置换三点即可。故 $J_0^A(a)\le M(a)$ 按逐项成立，且 $M$ 随振幅逐项不减。

对 (3) 限在 $S$ 上，先按 $M(a)$ 上控，再对单位列取上确界，得到 $C\mathbb E_{\rho_q}\|P M(a)P^*\|_{\rm op}$。用 Jensen、上述双组删圈耦合与 $a_s\le a_0$，逐项非负矩阵的算子范数随矩阵元不减，故 (4) 成立。这里没有使用 $M(a)$ 半正定。

(2) 还可直接对 $0\le s\le T$ 积分，将初图指数换成 $(1-e^{-T T^\sigma(S)})/T^\sigma(S)$，分母为零处取 $T$。这些式子使[薄带平方跳差 (3)](../schur/depletion.md#多质量要求多少平方跳差)只须考虑初图上的角图单次实验。要排除多质量，仍需给出消失量级，或直接在 (3) 中利用最优列的抵消。
