# 选择游程门槛时保留内层已经取得的二荷增益

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，任意固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 取[周期热力学极限态](../../continuity/sphere.md)。写
$$
 \begin{gathered}
 z=s^1+\mathrm i s^2,\quad G(i,j)=\langle z_i\bar z_j\rangle,\quad
   g_r=G(0,re_1),\quad X_r=\sum_{j\in Q_r} G(0,j),\quad
      b_r=\sqrt{\langle z_0^2\bar z_{re_1}^2\rangle},\\
          x=\limsup_R\log_R X_R,\qquad
          p=\limsup_R\log_R(R^3 b_R) .
 \end{gathered}
$$
本页给出
$$
                  \boxed{\qquad p\ge\frac{213}{200} .\qquad}           \tag{1}
$$
先取热力学极限，再送尺度。不假设 W。主要输入为[慢二荷时的初图算子](../returnpath/slow.md)和[真实盒和的树上计费 (5)–(6)](../returnpath/balance.md#在生成树上积分)。后者原来对每个门槛要求同一项余量，以下只需在充分小的一档取得余量。用二荷与磁权比值的单调包络，可以排除所有门槛都失败。

## 两个不减函数

反设 $p<1+e$，取
$$
      e=0.065,\qquad \beta=2-e,\qquad \lambda=1.62,\qquad \rho=0.1044.
$$
由[慢增长 (1)](../returnpath/slow.md#二荷时间慢时初图算子与普通时间的不等式)及[普通上增长 (1)](cut.md)，
$$
           p<47/42\le x\le2p-3/4<3-\lambda .
$$

记 $a_r=X_r/r^3,\ B_r=\max_{1\le l\le r}(l/r)^3 b_l,\ \theta_r=B_r/a_r$。取 $R$ 充分大，所有对数以 $R$ 为底。按[普通磁距离函数 (2)](../returnpath/balance.md#普通磁距离函数)在 $[0,2]$ 取 $\Phi$，使
$$
 \Phi(0)=0,\quad 1\le\Phi'\le3\ \text{几乎处处},\quad
 \Phi(u)\ge\lambda u,\qquad a_r=R^{-\Phi(\log_R r)+o(1)} .
$$
这里取该文的连续分段线性函数，最后一式在所用尺度上误差一致。定义
$$
         g(u)=\Phi(u)-u,\qquad
         h(u)=\max_{0\le v\le u}\big(\beta v-\Phi(v)\big).
$$
两个函数都连续不减，且
$$
     (\lambda-1)u\le g(u)\le 2u,\qquad
                 (1-e)u\le g(u)+h(u).
$$
在[指定配对上界 (1)](../returnpath/pair.md#结论)中，每处可按分离半径 $r$ 取
$$
                          \theta_r\lesssim_* R^{-h(\log_R r)}.      \tag{2}
$$
星号表示可乘任意预定的小正幂。事实上对 $v\le\log_R r$ 令 $l=\lfloor R^v\rfloor$，由[两尺度比较 (2)](../returnpath/pair.md#两个尺度的比较)有 $\theta_r\lesssim_*\theta_l$，再用 $B_l\lesssim l^{-\beta}$。取到最大值的 $v$ 可以依赖于 $R,r$。这只利用已有上界，不要求 $b_r$ 的逐点下界。

## 不能连续覆盖的区间

写 $\zeta=1/20000$，设
$$
 \begin{aligned}
   A(u)&=(2-\rho)\Phi(u)-(3+\rho e/2+\zeta)u,\\
   B(u)&=(3+\rho e/2)u-(1+2\rho)\Phi(u)-(4+2\rho)h(u).
 \end{aligned}
$$
$B(u)$ 和二荷包络 $B_r$ 区分。存在仅依赖上述数值的 $K>1$，对每个 $0<t_0<1$ 都能在 $[t_0/K,t_0]$ 选到 $t$ 使
$$
             \boxed{\qquad B(s)\le A(l)
                  \quad(0\le s\le t\le l\le2).\qquad}             \tag{3}
$$
所选 $t$ 只需看磁二点的盒和。

为证，令
$$
 \begin{aligned}
 b&=(1+e-4\rho+2.5e\rho)/(1-e),& c&=3-b,\\
 C&=(1+\rho+\rho e/2+\zeta)/(1-e),& d&=2-\rho-C,\\
 a&=\frac{(2-\rho)\lambda-3-\rho e/2-\zeta}{\lambda-1},&
 k&=\frac{d-a}{C}=\frac{\beta-\lambda}{\lambda-1}.
 \end{aligned}
$$
改写为 $g,h$ 的式子即有
$$
              A\ge a g,\qquad A\ge d g-C h,\qquad
                                  B\le b g-c h .                    \tag{4}
$$
第一式用 $u\le g(u)/(\lambda-1)$，其余两式用 $(1-e)u\le g(u)+h(u)$。这些常数满足
$$
       0<a<b<d,\qquad
       b C<c d,\qquad
                             b^2<4 c k a .                         \tag{5}
$$
例如 $0.10875<a<0.109,\ 0.71<b<0.71056,\ c>2.2894,\ C<1.185,\ d>0.7107,\ k>0.508$。

称 $0\le s\le l\le2$ 且 $B(s)>A(l)$ 的区间为坏区间。由 (4) 知 $s>0$ 且 $l/s\le 2b/(a(\lambda-1))=:L$。若 (3) 失败，坏区间的内部给出所测闭区间的开覆盖。这里可用严格不等式和连续性将端点略作延长，遇到 $2$ 时无需再延长右端。取有限子覆盖。从左端开始每次选择可接上的最远右端，得到区间 $[s_i,l_i]$，右端严格递增，且
$$
      s_{i+1}\le l_i,\qquad s_{i+1}\ge l_{i-1}\quad(i\ge2).
$$
否则前一步就能选到更远的右端。覆盖 $[t_0/K,t_0]$ 至少要有 $\log K/\log L$ 个区间。

记 $g_i=g(l_i),\ h_i=h(l_i)$ 及 $a_i=A(l_i)/g_i$。由 (4) 得
$$
        a\le a_i\le b,\qquad h_i\ge (d-a_i)g_i/C>0 .
$$
若还有下一项，令 $r_i=A(l_{i+1})/h_i$。则
$$
      0< r_i\le b C/(d-b),\qquad
      A(l_{i+1}) < B(s_{i+1})\le b g_i-c h_{i-1}\qquad(i\ge2),
$$
其中最后一步同时用了 $g,h$ 不减。以下利用 $h$ 在从一个右端转到下一个右端时没有损失。

* 若 $r_{i-1}\le c d/b$，以 $h_{i-1}=a_i g_i/r_{i-1}$ 代入，
  $$
    r_i\le\frac{C}{d-a_i}\left(b-\frac{c a_i}{r_{i-1}}\right)
                 \le\frac1k\left(b-\frac{ca}{r_{i-1}}\right).
  $$
  中间的函数按 $a_i$ 求导，符号为 $b-c d/r_{i-1}\le0$。于是
  $r_{i-1}-r_i\ge 2\sqrt{ca/k}-b/k>0$。
* 若 $r_{i-1}\ge c d/b$，由 (4) 有 $d g_i\le r_{i-1}h_{i-1}+C h_i$。因 $h_{i-1}\le h_i$，
  $$
          r_i\le b C/d+(b r_{i-1}/d-c)h_{i-1}/h_i
                    \le r_{i-1}-(c-b C/d) .
  $$
  末项的括号也有固定正底。

故右端的总个数有只依赖 (5) 的上界。取 $K$ 足够大得到矛盾，证明 (3)。

## 在选定门槛上使用树估计

给定第一平面平方振幅后独立读两条未归一角桥 $P,Q$，两端先预定，限两路留在 $Q_{C'R}$。积分包括初始振幅的原边缘。顺 $Q$ 列出对 $P$ 整迹的接触，相邻两项之间称为游程，以 $\ell_i$ 记各游程首末距离的对数，距离用 $1\vee|\cdot|_\infty$。可用[薄片位移](../returnpath/slab.md)及[所有大游程的条数](../returnpath/finite.md)，按[一般慢二荷分支](../returnpath/slow.md#逐处只用二荷的分离代价)给一处 $n\ge2$ 枚外接腿取衰减幂 $n\beta/2$。
确实 $(4d_3+d_4)/5=8\beta/5>3$，其中 $d_n=n\beta/2$，按指定物理边还保留额外的跨距比。

取任给充分小的固定 $t_0>0$，在 (3) 中选 $t$。对任给 $M>0$，除联合质量 $O_{M,t_0}(R^{-M})$ 的例外，有
$$
                   \boxed{\qquad
                     \sum_{\ell_i\ge t}\ell_i\le C_M .
                     \qquad}                                        \tag{6}
$$
$C_M$ 不依赖 $t_0$。两端允许有总权多项式有界的混合，先增大 $M$ 即可。注意 (6) 只在所选的 $t$ 上断言，$t$ 可以随 $R$ 改变。

具体地，取全部 $\ell_i\ge t$ 的游程，记有 $m$ 条。因 $t\ge t_0/K$，去掉所允例外后，$m$ 有仅依赖固定参数的上界，且相邻所选游程之间的连接段端距对数至多 $t/\omega+o(1)$，其中 $\omega<1$ 可以预取充分接近一。以下 $m>0$，按[真实盒和 (4)](../returnpath/balance.md#两张角表的费用)的两个估计，先固定位置、距离档、访问次序及重合型。以 $s_v$ 为每个游程端点编号 $v$ 的最近其它编号距离对数上截到 $t$ 后的值。令 $\mathcal P$ 为按 $P$ 的首访次序连接这些编号的树，重合编号连续列出，$\mathcal T$ 为最小生成树。树边 $b'$ 的距离对数记作 $u_{b'}$。

[先读开段](five.md#一条指定边和两份角表)以后，因共同余表上的连接段角矩 $F$ 至多为一，
$$
                  I_1\le I_{5\rho}\le I_0^{1-\rho} I_5^\rho .
$$
这里以同一积分定义非整数次的 $I_{5\rho}$。沿用该处的两表上界并将每一处的比值改用 (2)，得到
$$
 \begin{aligned}
   -\log_R I_1\ \ge\
      &\sum_{i=1}^m\Phi(\ell_i)
        +\sum_{b'\in\mathcal P}
              ((1-\rho)\Phi(u_{b'})-\rho e u_{b'}/2)\\
      &+\sum_v\big(1.5\rho\Phi(s_v)+(2+\rho)h(s_v)\big)
                       -C_1-o(1).
 \end{aligned}
$$
其中 $I_0$ 每个分离点在初读开段及 $P$ 上共有三根腿，付两份 $h$，$I_5$ 则共有至少四根，付三份 $h$。$I_5$ 中只在 $P$ 切开调号，辅助处仍取衰减幂 $\beta$，每条边平均至多损 $e u_{b'}/2$，用[两荷和一荷的合并](five.md#两荷与一荷的合并)中的独立方向即可。有界枚端点的例外以及根位置计数所需的固定幂收入常数 $C_1$，与 $m,t_0$ 无关。各处允许的固定倍率变更不影响 (2)，因为 $\Phi,h$ 的 Lipschitz 常数有界。

树边括号中的函数不减，可换成 $\mathcal T$。合计位置后，记
$$
              J(u)=(3+\rho e/2)u-(1-\rho)\Phi(u).
$$
因 $0\le J'\le 3$ 几乎处处，按[对门槛积分 (6)](../returnpath/balance.md#在生成树上积分)，
$$
   \sum_{b'\in\mathcal T} J(u_{b'})
      \le \sum_i J(\ell_i)+\tfrac12\sum_v J(s_v)
                                +3(1/\omega-1)mt+o(1).
$$
在 $u<t$ 时用单点数加剩余编号数的一半估计分量数，在 $u>t$ 时用游程和连接段交错的树。于是各档位置和的负对数至少为
$$
   \begin{aligned}
    &\sum_i (A(\ell_i)+\zeta\ell_i)
             -\tfrac12\sum_v B(s_v)-3(1/\omega-1)mt-C_1-o(1)\\
    &\hspace{22mm}\ge \tfrac12\zeta\sum_i\ell_i-C_1-o(1).
   \end{aligned}
$$
每枚游程恰有两个编号，两次用 (3) 即可。选 $\omega$ 使 $3(1/\omega-1)<\zeta/2$。对有违反 (6) 的位置的档，可用那组位置作代表，因同档各距离对数相差 $O(1/\log R)$。先取 $C_M>2(M+C_1+2)/\zeta$，再对固定的 $m$ 上界内全部组合和距离档求并即得 (6)。固定 $t_0$ 后，次数依赖的常数及对数因子均并入 $o(1)$。

## 两条桥到同一个点

现按[同一点端的两条桥](../returnpath/balance.md#同一根的两条角桥)取磁纪录列 $X_R\asymp R^3 g_R=R^{x+o(1)}$，分别读 $P,Q$ 从体窗 $\mathbf1_{Q_R}/(R^3\sqrt{a_R})$ 到 $y=0$，留在充分大的固定倍数盒内，联合质量至少 $c a_R$。取 $0<\alpha<(x-p)/4$。若 $Q$ 初碰 $P$ 的位置距 $y$ 至多 $R^\alpha$，该处的首碰估计给 $O_*(R^{3\alpha}B_R)=o(a_R)$。

在其余情形，设置 $t_j^*=2^{-j}t^*$，其中 $t^*<\alpha\omega/2$ 固定充分小。取充分大固定 $M$，先确定 (6) 的常数 $C_M$。给定充分小的 $c_0>0$，取固定整数 $J_0>2C_M/c_0$，在 (3) 中用 $t_0=t^*_{J_0}$。那么在允许的例外以外，
$$
         \frac12\sum_{j<J_0} t_j^*
                \#\{i:\ell_i\ge t_j^*\}
                   \le \sum_{\ell_i\ge t}\ell_i\le C_M .
$$
因此某个 $j<J_0$ 的计数 $m$ 满足 $mt_j^*\le c_0$。该步只用一次 (6)，并不要求每个二进门槛都有 (3)。

对该门槛以上的全部游程，取初碰前臂并用该文[末段的 $I_0$ 位置和](../returnpath/balance.md#同一根的两条角桥)。因 $j$ 只在固定范围内，余下连接段端距至多为 $O(R^{t_j^*/\omega})$，所取游程距离的对数和至少为 $\alpha-o(1)$。以 $y$ 为树根，普通磁边按 $r^{-\lambda}$ 估计，合计后至多为
$$
             C_* a_R R^{-(2\lambda-3)\alpha+
                                  (3-\lambda)(c_0+t^*)/\omega}.
$$
因为 $\lambda>3/2$，预取 $c_0,t^*$ 充分小即是 $o(a_R)$。总质量的正底给出矛盾，证明 (1)。
