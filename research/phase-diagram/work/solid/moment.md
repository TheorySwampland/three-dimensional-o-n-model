# 实际位移上的角时间矩与普通二点之间的常数比较

研究推导，待复核。三维最近邻零场 XY。沿用[正高矩包络](../xy/envelope.md)的真空角时间律 $P_s$ 和给定整表后的热核图点积 $G_u$，$u_e=e^{-\tau_e/2}$。原来对每个固定高矩有任意小幂的损失，且右侧用轴值。下面在温度参数之间保留任意固定间隔，去掉随距离增长的损失，允许任意给定的位移。所用两件新步骤是按离该位移的距离选极大点，以及把退出端点盒的半径本身当成随机量，按其对数支付费用。

## 结论

若 $\beta_\chi<\beta_c$，取紧区间 $[a,c]\subset(\beta_\chi,\beta_c)$。对任意固定的 $0<m\le 1\le q<\infty$，存在只依赖该区间和 $m,q$ 的 $C,L<\infty$，对 $a\le s<b\le c$ 和全部 $z\in\mathbb Z^3$，
$$
 \boxed{\begin{aligned}
       \|G_u(0,z)\|_{L^q(P_s)}
             &\le C (b-s)^{-L}G_b(z),\\
       \big(\mathbb E_{P_b}G_u(0,z)^m\big)^{1/m}
             &\ge C^{-1}(b-s)^L G_s(z).
 \end{aligned}}                                                     \tag{1}
$$
$G_s$ 为未删普通全格自由点积。由 $\mathbb E_{P_b}G_u(0,z)=G_b(z)$，两行还给出参数分别为 $s,b$ 时上、下两个任意固定正阶均值之间的同类比较，只须在 $s,b$ 间插入一个参数。

### 两条原有的尺度界

以下以最大范数计距离。由[原有包络 (2)](../xy/envelope.md#结论)，在 $c$ 与 $\beta_c$ 之间固定一个参数，再用[严格幂](../xy/endpoint.md#结论)，可取 $p>1$，使对任意固定 $h\ge1$，
$$
     \|G_u^\Lambda(x,y)\|_{L^h(P_s^\Lambda)}
          \le C_h(1+|x-y|)^{-p}
               \qquad(a\le s\le c).                                \tag{2}
$$
$\Lambda$ 为任意有限自由立方盒，常数不依赖盒子和 $s$。这里只从原包络取一个粗的距离幂，由[增大图及强度](../xy/quenched.md#先验条件尾与增大图)从全格 $c$ 上的读数得到。

写 $R=|z|$，以下只需 $R$ 充分大。普通点积满足
$$
      G_s(z)\ge c_0 R^{-3/2},\qquad
      G_s(z')\le C (1+|z'-z|)^{1/2} G_s(z)
                              \quad (|z'-z|\le R/2).                \tag{3}
$$
首式用[全格倒数和的推论 (2)](../../../ising-to-o-n/work/infrared/inverse.md#结论)。第二式给出细节。沿 $z$ 达到最大值的坐标取时间，并反号使该坐标为正。在时间分量至少 $R/2$ 处，普通点积每个坐标的一步差绝对值至多 $C R^{-1-p}$。确实联合转移谱中时间步差的因子不超过 $E$，横向一步差的因子也至多 $C E$，由[转移谱锥 (1)](../erosion/cone.md)。单点自旋的联合谱测度非负，故用 $E e^{-RE/2}\le C R^{-1} e^{-RE/4}$ 后，只剩轴值 $g_s(\lfloor R/4\rfloor)$，可用 (2) 或普通严格幂。这里用偶周期极限与自由的普通点积相同。沿格步从 $z$ 到 $z'$，用首式除掉 $G_s(z)$，比值至多
$$
              1+C |z'-z| R^{1/2-p}\le C(1+|z'-z|)^{1/2}.
$$

## 在有限盒选择带权极大点

只需证明 $q\ge64$ 时的上界。固定包含 $0,z$ 的充分大自由立方盒 $\Lambda$。记 $P=P_s^\Lambda$，
$$
   A_{xy}(u)=G^\Lambda_u(x,y),\qquad
   w(\xi)=(1+|\xi-z|)^{-3/5},\qquad
   B(s)=\max_{x,y\in\Lambda:\ |x-y|\ge R/2}
            w(y-x)\|A_{xy}\|_{L^q(P)}.
$$
取盒充分大，使参数 $a$ 的普通盒点积 $G^\Lambda_a(0,z)\ge c_0R^{-3/2}/2$。此后 $B(s)$ 有相同下界。在极大点写
$$
        \xi=y-x,\qquad w=w(\xi),\qquad F=A_{xy},\qquad
             M=\|F\|_q,\qquad B=w M .
$$
由 (2)，若 $|\xi-z|\ge R/16$，则 $B\le C_q R^{-3/5-p}=o(R^{-3/2})$，矛盾。因此
$$
                   |\xi-z|<R/16,\qquad M\ge c' R^{-3/2}.           \tag{4}
$$
令 $dQ/dP=F^q/M^q$，$\mathcal H=\mathbb E_Q\log(dQ/dP)$。对几乎每个 $s$，取[整表耦合 (7)](../xy/envelope.md#固定高阶矩下的整表耦合)，令 $u\sim P,v\sim Q$，使 $u\le v$，并记 $N=\#\{i:u_i\ne v_i\}$。有
$$
                     \mathbb E N\le C_q\partial_s\log B(s).
                                                                    \tag{5}
$$
事实上 $F^q$ 递增且不显含 $s$。有限个局部 Lipschitz 函数取最大值后，几乎处处任一取到的极大项的导数都是最大值的导数。下面在这样的 $s$ 上工作。

## 一个随机半径

对任一键 $i=kl$，用 $r_i$ 表示其两端点到 $x,y$ 的最短距离。在[一键的改动上界 (4)](../xy/envelope.md#热核的单边和割边)中，每个乘积 $A_{xk}A_{ly}$ 或 $A_{xl}A_{ky}$ 都写成较近因子 $U_i$ 和较远因子 $V_i$，按所涉两段距离区分。下文对两个乘积都提出要求。

### 由原律支付的部分

在一张表 $v$ 上，令 $D_0(v)$ 等于二加上下列条件失效的最大 $r_i$，没有失效时加零。仅检查 $r_i\ge2$，
$$
   1+\tau_i^{-3/2}\le r_i^{1/20},
   \qquad U_i\le r_i^{-1},
   \qquad V_i\le r_i^{-1}\ \ \text{若 }r_i>R/8 .
$$
在原律 $P$ 下 $\mathbb E_P D_0^h\le C_h$ 对每个固定 $h$ 成立。事实上给定半径 $r_i=l$ 最多有 $C(1+l)^2$ 条底边，两个因子的距离都不小于 $l$。由 (2) 取足够大的矩可使超界概率有任意预定的幂次下降。时钟项用[短时的条件尾](../xy/quenched.md#先验条件尾与增大图)。因此对任意 $\epsilon>0$，
$$
                      \mathbb E_Q\log D_0\le C_\epsilon+
                                             \epsilon\mathcal H .  \tag{6}
$$
只须在 $Q$ 下对 $D_0^{1/\epsilon}\,dP/dQ$ 用对数 Jensen。这里将整张表放到倾斜律下，没有在每条边上分别付熵。

### 由极大性支付的部分

对 $2\le r_i\le R/8$，较远因子对应的位移按 $x$ 到 $y$ 的方向取，比 $\xi$ 至多相差 $r_i+1$。确实有一个端点距 $x$ 或 $y$ 为 $r_i$，而该键的另一端点只多一步。依 (4)，较远位移仍有长度至少 $R/2$。故由极大点的定义，
$$
                 \|V_i\|_{L^q(P)}\le C (1+r_i)^{3/5} M .
$$
在 $V_i>r_i^{3/4} F$ 的事件上用 $V_i$ 换出倾斜密度的分子，得到
$$
      Q\{V_i> r_i^{3/4}F\}
               \le C_q r_i^{-3q/20}.
$$
令 $D_1(v)$ 为二加上在这段距离中发生上述事件的最大 $r_i$。因 $3q/20>3$，按半径求和有 $\mathbb E_Q\log D_1\le C_q$。另设 $D_2(v)=2+(M/F(v))^{10}$。因 $Q\{F/M<z\}\le z^q$，也有 $\mathbb E_Q\log D_2\le C_q$。

### 一起改回远处的键

取 $D$ 为不小于下式的最小二进整数，
$$
              \max\{D_0(v),D_1(v),D_2(v),[C_2(1+N)]^5\}.
$$
由 (5)、(6) 及 Jensen，
$$
    \mathbb E\log D\le C_{\epsilon,q}+\epsilon\mathcal H+
                            5\log(1+C_q\partial_s\log B).            \tag{7}
$$
从 $v$ 出发，将 $x+Q_D,y+Q_D$ 的内部边以外的全部坐标改回 $u$，包括割边。若 $D\le R/64$，两盒分离。每条改动的边有 $r_i\ge D$。在全部时钟取较大 $u$ 坐标值的那张表 $v$ 上计算上界，由[一键的删除式](../xy/envelope.md#热核的单边和割边)和逐键单调性，一次改动的损失至多为
$$
             C(1+\tau_i(v)^{-3/2})\sum U_i(v)V_i(v).
$$
对于 $r_i\le R/8$，这至多为 $C r_i^{-1/5}F(v)$。对于 $r_i>R/8$，用
$$
          F(v)\ge M D^{-1/10}\ge c r_i^{-3/2-1/10}
$$
和两个因子的 $r_i^{-1}$ 界，损失至多为 $C r_i^{-7/20}F(v)$。取 $C_2$ 足够大，至多 $N$ 次改动总共损失不超过 $F(v)/2$。

## 退出随机端点盒

对任意确定的二进 $d\le R/64$，如[两次退出 (10)](../xy/envelope.md#退出两端小盒)，将两端 $d$ 盒的内部边时间任意改动，点积仍不超过只用 $u$ 的一个随机变量 $Y_d$。具体地，两次从外部用热核割边上界，每个盒选一条割边，盒内因子取一，剩下外部诱导图的点积和两条割边的 $C(1+\tau_i^{-1})$。按所有选择求和就是 $Y_d$，小盒均与 $\Lambda$ 取交。两条割边因子按一致条件尾逐个平均，外部点积的平均至多是普通全格点积。故
$$
        \mathbb E_P Y_d\le C d^4
             \max_{|\zeta-\xi|\le 2d+2}G_s(\zeta).
$$
由 (3)、(4)，
$$
         w\,\mathbb E_P Y_d\le C d^4 (1+d)^{1/2} G_s(z).
$$
因此
$$
       Y=1+\sup_{d\le R/64,\ d\text{ 二进}}
                       \frac{wY_d}{d^6 G_s(z)}
                \qquad\text{满足}\qquad \mathbb E_P Y\le C .
$$
代入刚才的随机半径，若 $D\le R/64$，得到 $wF(v)\le 2D^6 G_s(z)Y(u)$。若 $D>R/64$，由 $F(v)\le1$ 和 (3) 自动有同样的界，调整常数即可。这里不要求 $D$ 与 $u$ 独立。

取对数及耦合平均，用 (7) 则
$$
 \begin{aligned}
        \log\frac{B(s)}{G_s(z)}+\frac{\mathcal H}{q}
          &=\mathbb E\log\frac{wF(v)}{G_s(z)}\\
          &\le C_{\epsilon,q}+6\epsilon\mathcal H
                                      +30\log(1+C_q\partial_s\log B).
 \end{aligned}                                                      \tag{8}
$$
取 $\epsilon<1/(12q)$，可吸收右侧的熵项。特别
$$
       \left(\frac{B(s)}{G_s(z)}\right)^{1/30}
                         \le C_q(1+\partial_s\log B).               \tag{9}
$$

## 参数间的比较

固定 $a\le s<b\le c$。在 $s\le l\le b$，(9) 允许把分母换成 $G_b(z)$。令 $U(l)=(G_b(z)/B(l))^{1/30}$，则几乎处处有
$$
                       U'(l)\le \tfrac1{30}U(l)-c_q .
$$
乘以 $e^{-l/30}$，从 $s$ 积到 $b$，由 $U(b)\ge0$ 得 $U(s)\ge c'_q(b-s)$。于是
$$
                  B(s)\le C_q (b-s)^{-30}G_b(z).
$$
常数与盒子无关。送 $\Lambda$ 到全格，用[给定全表的点积](../xy/logline.md#全格上的条件角律)或单调穷竭，得到 (1) 首行。有限多个小 $R$ 直接用 $G_a(z)>0$。

设 $0<m<1$，记 $M_m(b)=(\mathbb E_{P_b}G_u(0,z)^m)^{1/m}$。取 $\theta\in(0,1)$ 使 $1=\theta/m+(1-\theta)/2$，令 $s_j=b-2^{-j}(b-s)$。由 Hölder、时间表的单调性及第一行，
$$
       G_{s_j}(z)\le M_m(b)^\theta
          [C (s_{j+1}-s_j)^{-30}G_{s_{j+1}}(z)]^{1-\theta}.
$$
取对数反复代入。$j$ 每增加一，新增的对数费用至多为 $C(1+j+|\log(b-s)|)$，而权重为 $(1-\theta)^{j+1}$。末项的 $\log G_{s_j}(z)\le0$ 可舍，故
$$
          \log G_s(z)\le \log M_m(b)+C_m(1+|\log(b-s)|).
$$
这就是 (1) 第二行。证明中只对高阶 $q$ 的极大点做了倾斜耦合，无须对低阶直接求远边事件的并集。
