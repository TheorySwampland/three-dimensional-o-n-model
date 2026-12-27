# 用活动响应的时间矩付首达前的变化

**研究推导，待复核。** 在[真格面最后一段](../harmonic/spacing.md#去掉活动点权的远段变差)的设置下，沿用 $N=3,4$、周期端点极限、两枚非负体窗、宽二荷纪录 $R$ 及增长幂
$$
  p=\limsup_{r\to\infty}\log_r(r^3 b_r),\qquad
  x=\limsup_{r\to\infty}\log_r X_r,\qquad
  \nu=\tfrac32(p-1),\qquad \eta=\tfrac12(3-x).
$$
在普通桥上，$\sigma_B$ 为首入高度 $B$ 的步时，$y_B$ 为入点。把 $B$ 独立均匀抽在长度 $\asymp R$ 的整数区间 $J$ 中，其下方起窗和上方终窗 $w,f$ 离它均至少 $cR$。$\mathcal C$ 要求到 $\sigma_B$ 为止都在固定倍盒 $Q=Q_{CR}$。以下先取偶周期热力学极限，允许有限图上极限。

## 每个距离档的两份读数

先不要求 W。写 $i=I_t$，
$$
  L_t=G_{q_t}(i,f)/q_t(i),\qquad
  d\ell_t=dt/q_t(i),\qquad
  M_t=\max_{s\le t}(I_s)_1 .
$$
取整数 $1\le d\le L\lesssim R$，在桥存活且截至 $t$ 留盒时，对 $y\in Q$ 设
$$
       J_y(t)=\mathbf1_{\{d\le y_1-M_t<2d,\quad
                  L\le |i-y|_\infty<2L,\ y_1\in J\}} .
$$
其它情况下取零。取 $Y$ 为任意事后选定的 $Q$ 内一点或空值，空值相应量记零。
在末图上测磁核 $G_*$，给定当时的历史 $\mathcal F_t$，置
$$
     P_t(y)=\mathbb E[G_*(i,y)\mid\mathcal F_t]
           =\frac{\langle\bar z_i^2 z_y z_f\rangle_{q_t}}
                         {2G_{q_t}(i,f)} .
$$
这是[两条路径在同根接回](../stair/energy.md#应用到径向变化)。分母只在有质量的前缀上读取。任给 $\epsilon>0$、固定 $a\ge1$，
$$
 \boxed{\qquad
       \mathbb E\int J_Y(t) P_t(Y)^a\,d\ell_t
                       \lesssim_{\epsilon,a} R^\epsilon L^\nu d^{-a\eta}.
                         \qquad}                                   \tag{1}
$$
这个结论本身允许所有固定有限 $N\ge3$。

按[真点转格胞](../arrival/frontcost.md#从真点到格胞)，在 (1) 可以用 $P_t(\omega_y)$ 代替 $P_t(y)$，付对数幂及任意负幂的加性误差。这里 $\omega_y$ 为 $y$ 周围半径 $\lfloor c'd\rfloor$ 的均匀体概率，取 $c'$ 充分小。确切地，用[局部均值 (2)](../stair/local.md#设置和结论)，空带宽取 $\lfloor c''d\rfloor$，足以让终窗也满足间距要求，$c''$ 依赖 $Q$ 与 $c$；小 $d$ 无须平均。把超过 $C\log^3(2R)P_t(\omega_y)$ 的正部单独取出。因 $0\le P_t(y)\le1$，正部的 $a$ 次幂由一次幂支配。后者按真实时间切开只留下
$$
      \frac1{2q_t(i)}
       \left(\langle\bar z_i^2 z_y z_f\rangle_{q_t}
              - C\log^3(2R)\langle\bar z_i^2 z_{\omega_y}z_f\rangle_{q_t}
       \right)_+
$$
在 $\mu_{wi}$ 上的积分，另除 $G(w,f)\gtrsim1$。局部均值的加性误差乘 $q_t(i)$，例外上用显式半径及 $\|f\|_1$ 的多项式界。故即使对 $i,y$ 求和也可略去。

给定 $B$，置 $p_t(y)=\Pr(Y=y\mid\mathcal F_t,B)$，$p^*(y)=\sup_t p_t(y)$。独立性保证 $P_t$ 不变。以 $p_t(y)$ 替代选择指示，使用条件 Jensen 后才把 $p_t(y)$ 放大到 $p^*(y)$，上界为
$$
   \mathbb E\sum_{y\in Q}p^*(y)
      \sum_{i\in Q:\ L\le|i-y|_\infty<2L}
                     \widetilde T_i G_*(i,\omega_y)^a,\qquad
          \widetilde T_i=-\log q_{*,i}.
$$
这里已略去最高层限制。按[两座互离格胞 (1)](../arrival/rectangle.md#结论)，对各 $i,y$ 同时有 $G_*(i,\omega_y)\lesssim R^\xi d^{-\eta}$，把第一侧取作单点计数即可。余下的一次幂用第一侧的对数时间，环带以有限座边长 $\asymp L$ 的格胞覆盖，得 $O(R^\xi L^\nu d^{-\eta})$。任意小 $\xi>0$ 均可，例外可取任意负幂。[选择鞅](../stair/adaptive.md#一批概率鞅)给 $\|\sum_y p^*(y)\|_4\lesssim\log(2R)$，
$\sum_{i\in Q}\widetilde T_i$ 有任意固定阶的多项式矩。Hölder 即得 (1)。

另一方面，取 $Y=y_B$，若不留盒取空值。对固定整数 $m\ge2$ 令 $h=m^2-1$，
$$
        \Lambda_m^h=R^3 b_R^m g_R^{(1-m)/2}.
$$
此时由[活动响应 (1)](integer.md#实际对数时间)，
$$
 \boxed{\qquad
         \mathbb E\int J_Y(t)L_t^h\,d\ell_t
                    \lesssim_{\epsilon,m} R^\epsilon\frac dR\Lambda_m^h .
                    \qquad}                                       \tag{2}
$$
确实给出整条桥，$M_t$ 已定，至多 $d$ 个独立高度能满足条件。此步使用与活动位置**同一时刻**的历史最高层。

## 不带权的变化

从这里取 $N=3,4$。置
$$
    \gamma=\nu(1-1/h),\qquad \kappa=\eta-1/h-\gamma .
$$
若 $\kappa>0$，对 $D=\lceil R^\delta\rceil$、$0<\delta<2-p$ 有
$$
 \boxed{\quad
       \mathbf1_{\mathcal C}\int_0^{\sigma_{B-D}}
                 \left|\frac{d}{dt}G_{q_t}(y_B,f)\right|dt
              =O_{\Pr}\big(
                 R^\epsilon\Lambda_m R^{-1/h+(p-1)\gamma}D^{-\kappa}
                          \big).
                   \quad}                                         \tag{3}
$$
固定候选 $y$ 对 $q_t$ 求导，再代入 $y_B$。按[半径导数](../traceaxis/slope.md#普通两点和一枚标记)有
$$
              |dG_{q_t}(y,f)|\lesssim L_t P_t(y)\,d\ell_t .
$$
在给定 $d,L$ 档，(1) 取 $a=h/(h-1)$，与 (2) 作 Hölder，得该档的总变差期望至多
$$
             C_\xi R^\xi\Lambda_m(d/R)^{1/h} L^\gamma d^{-\eta}.
$$
对两种距离分别作二进分档，$L\ge d$。按[高度间的步数 (2)](../harmonic/spacing.md#去掉活动点权的远段变差)，除负幂概率外，在 $\mathcal C$ 上只需 $L\lesssim R^{p-1+\xi}d$，因为从 $\sigma_{B-2d}$ 至 $\sigma_B$ 的步数有此上界，$2d>cR/2$ 时直接用大盒限制。先对 $L$ 求和，再对 $d\ge D/2$ 求和即得 (3)，取 $\xi$ 充分小并用 Markov。例外概率仍可取负幂。

## 最小增长处

设 $p=x=9/8$，并在该列有 $R^3 b_R,R^3 g_R=R^{9/8+o(1)}$。此时取 $m=3$，
$$
     \Lambda_3=R^{-3/32+o(1)},\qquad
          \gamma=21/128,\qquad\kappa=83/128 .
$$
于是 (3) 的衰减幂除任意小损失为
$$
                \frac{203}{1024}+\frac{83}{128}\delta.
$$
故任意 $309/664<\delta<7/8$ 均能压到 $R^{-1/2}$ 以下。取 $\delta=15/32$ 得 $2057/4096$。又 $G(y_B,f)\lesssim\sqrt{g_R}$，从而有某个 $\zeta>0$，除负幂概率外，在留盒事件上
$$
 \boxed{\quad
       \sup_{t\le\sigma_{B-D}}G_{q_t}(y_B,f)\le R^{-1/2-\zeta},
        \qquad
       \#\{\text{此后至首达的步}\}\le R^{19/32+\epsilon}.
        \quad}                                                     \tag{4}
$$
第二式取上述 $\delta=15/32$。对[无限桥的首达点 (5)](../harmonic/spacing.md#转成首达点的必要上冲)再假设 W 及无死亡，用同一随机平移、共同高面换端及留盒撤限，(4) 允许将该式原来的 $D$ 改用上述较小值。换端所用的高度在给定起点后每个质量仍至多 $C/R$，故 (2) 不受影响。剩余末段若有幂次放大，(4) 还不能将它排除。
