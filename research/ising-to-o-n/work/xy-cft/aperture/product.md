# 超三半增长下两枚弱端的命中与时间

**原格条件推导，待复核。** 三维最近邻铁磁 XY，磁化率端点 $\beta_\chi$。零场全格自由态写
$$
 g_r=G_\infty(0,re_1),\qquad b_r^2=C_\infty(2\cdot0-2r e_1),
 \qquad X_r=\sum_{i\in Q_r} G_\infty(0,i),\quad \Gamma_r=r^3 b_r .
$$
只假设

* 对某个 $1<q<3/2$ 有 $X_t/X_s\lesssim(t/s)^{3-q}$，$1\le t\le s$。
* 按盒方差归一的磁场没有高斯弱聚点。

于是[普通历史 (2)](../pole/history.md)与[无全列的尺度输入 (2)](../column/history.md)适用。特别有 $X_t\asymp t^3g_t$、$s/t\lesssim g_t/g_s\lesssim (s/t)^q$，且 $d_s/d_t\lesssim(t/s)^\alpha$、$d_s=b_s/g_s$、$\alpha>0$。

## 结论

有限原格删弱图，$Q_{Ls}$ 内保留全部普通边及振幅，$x,y$ 在该盒以外，$L$ 取充分大固定整数。外端可以重合。除全格输入外，$G,C$ 均在这张图上计算，$\mu_{xy}$ 是质量 $G(x,y)$ 的零场普通桥。记 $F$ 为 $Q_{3s}$ 上均匀概率，$T_D$ 为实际路在 $D$ 上的停留时间总和。则
$$
 \boxed{\begin{aligned}
     \mu_{xy}\{\pi\cap Q_s\ne\varnothing\}
         &\lesssim G(x,F)G(y,F)/g_s,                              \tag{1}\\
     \mu_{xy}\{\pi\cap Q_s\ne\varnothing\}
         &\lesssim \Gamma_s^{-1}\int T_{Q_{10s}}\,d\mu_{xy}.       \tag{2}
 \end{aligned}}
$$
因而[普通桥命中常数](../wire/hard.md)一致有界。没有假设标准柱曲率、正场上界、真二荷磁化率下增长或全格距极限。以下用[按第一份前缀选窗](../twoleg/grid.md)的磁矩损失，并在网格上减轻过于密集的选取。第二枚弱端的响应可以高度不均匀。

## 一枚远端时的二次估计

先在 $1<q<2$ 及上述非高斯假设下给出本节估计。取 $K$ 充分大固定，$t=\lfloor s/K\rfloor$，$s$ 随后充分大。令 $U$ 为 $Q_{3t}(z)$ 的均匀窗，$z\in Q_{2s}$。记当前余图为 $p$，要求 $Q_{Lt}(z)$ 完整，活动端 $u$ 在该盒外。若 $G^p(U,F)\gtrsim g_s$，令 $p'$ 为再读一条普通桥 $\mu^p_{uF}$ 后的余图，则
$$
 \boxed{\qquad
     \int\frac{G^p(U,U)-G^{p'}(U,U)}{g_t}\,d\mu^p_{uF}
       \ \gtrsim\ \frac{(G^p(u,U)g_s/g_t)^2}{G^p(u,F)} .
       \qquad}                                                     \tag{3}
$$
分母为零时商取零。常数与 $K$ 无关。在本节中所有余图读数包含实际的腿振幅。

由[在首入时选择远端](../column/history.md#在首入时选择远端)，可以在 $F$ 内选固定正比例的点集 $E$，其上每个 $v$ 距 $U$ 为 $s$ 的固定正倍且 $G^p(v,U)\gtrsim g_s$。这是因为半径 $\delta s$ 内的贡献至多 $C\delta^{3-q}g_s$，其余点的上界为 $C_\delta g_s$。对每个这样的 $v$ 令
$$
         B(i,j)=C^p(u+v-i-j),\qquad i,j\sim U
$$
其中窗上的各次取样独立。[良远端的损失 (7)](../column/history.md)给出
$$
 \int\frac{G^p(U,U)-G^{p'}(U,U)}{g_t}\,d\mu^p_{uv}
                  \gtrsim \mathbb E_{i,j} B(i,j)/g_t .
$$
由[定向数的 Gram 内积 (1)](../pole/gram.md)和[完整窗内下界 (3)](../column/history.md)，
$$
 (G^p(u,U)g_s)^2\lesssim
  (\mathbb E_iG^p(u,i)G^p(i,v))^2
        \le G^p(u,v)\,\mathbb E_{i,j}G^p(i,j)B(i,j).
$$
还可保留二次幂。对同一窗内的 $w$，[差向换腿 (3)](../../large-charge/dipole.md)给
$$
       B(i,j)G^p(v,w)\le
           B(i,w)G^p(v,j)+B(j,w)G^p(v,i).
$$
这里冻结共有的 $v$，从 $u$ 作交换。对 $w$ 平均，左边的普通核至少为 $c g_s$，右边两处普通核至多为 $C g_s$。乘 $G^p(i,j)$ 再对 $i,j$ 平均，单行均值至多为 $C g_t$，故
$$
           \mathbb E_{i,j}G^p(i,j) B(i,j)
                         \lesssim g_t\,\mathbb E_{i,j} B(i,j).
$$
代回，按 $F$ 的原权只对 $E$ 求和，对 $1/G^p(u,v)$ 用 Cauchy，得 (3)。若 $G^p(u,U)>0$，上述 Gram 已保证各相应分母为正。

## 按已选中心减小新权

在 $t\mathbb Z^3\cap Q_{2s}$ 上令
$$
    w_z^0=\min\{1,(2-|z|_\infty/s)^4\},\qquad
    d(z,z')=|z-z'|_\infty/t .
$$
固定 $0<\xi<1/4$。从 $x$ 读一条实际路。某中心 $z$ 的 $Q_{(L+1)t}(z)$ 首次被进入时，把 $z$ 放入表中，未读本次停留。若同时进入多座，按预定次序。设
$$
       P_z=\sum_{z'\text{ 已在表中}}
                     \frac{w_{z'}}{(1+d(z,z'))^{1+\xi}},\qquad
                   w_z=w_z^0 e^{-P_z}.                             \tag{4}
$$
计入权后若累计达到 $\delta K$，停止添表，$\delta>0$ 充分小。另允许在某一提前时刻停止添表，其后无新项。总权至多 $\delta K+1$。下面两条性质是逐路径的。

* 任一网格半径 $r\ge1$ 的球内，总权至多 $C_\xi r^{1+\xi}\log(2r)$。确实球内先前累计为 $m$ 时，下一份球内权至多 $\exp(-m/(1+2r)^{1+\xi})$。故 $\exp(m/(1+2r)^{1+\xi})$ 每次增加至多 $C/(1+2r)^{1+\xi}$，球内最多有 $Cr^3$ 个候选。由二进分层，对任何添加时刻的同一份表，距离至多 $L+3$ 的两座中心的势相差至多 $C_{L,\xi}$，因为远层核差至多 $C_L r^{-2-\xi}$。
* 若实路到达 $Q_s$，且到达前没有提前停止添表，则
$$
                  \sum_{z\text{ 在表中}} w_z
                     \mathbf1_{\{\text{实路命中 }Q_t(z)\}}
                                     \ge c_{L,\xi}K .               \tag{5}
$$
  确实若未达到累计门槛，在从 $3s/2$ 到 $s$ 的一段中每隔 $4t$ 取一处到达点和一枚最近中心。这些中心均已入表，$w_z^0$ 有正下界，数目至少 $cK$。任一点到它们的核和至多 $C_\xi$，由径向间隔及 $1+\xi>1$。故这些中心上的 $P_z$ 之和至多 $C_\xi\delta K$，多数权有正下界，与 $\delta$ 充分小矛盾。既然累计已达门槛，去掉距 $Q_{2s}$ 外至多 $(2L+8)t$ 的中心，它们的总权至多 $C_L/K$。对其余每座 $z$，在其首入时取离当前位置最近的中心 $z'$。该中心至迟在这一步之前已入表，或在这一步同时入表。可在同时进入时把本步全部计完，故上面的总权限改为 $\delta K+C_L$。由 $w_z^0\le C_L w_{z'}^0$、势的局部差界及随时间不减，有 $w_z\le C_{L,\xi}w_{z'}$，同一步内的差也至多 $C_L$。$Q_t(z')$ 已命中，每座 $z'$ 至多代付 $C_L$ 次，证得 (5)。

## 一组已知的窗

给定任一这样产生的表，$U_z$ 为 $Q_{3t}(z)$ 上均匀概率。置
$$
     d_i=\sum_z w_z\mathbf1_{Q_{3t}(z)}(i),\qquad
     R=g_t/g_s,\qquad J=K^{2\xi}.
$$
有 $0\le d_i\le C$，且对任意余图 $p$
$$
                  \sup_i\sum_j d_jG^p(i,j)\le C_\xi t^3g_t J .     \tag{6}
$$
距 $i$ 不超过 $10t$ 的点用全格行和。其余点按距离 $rt$ 的二进档，点权和至多 $C_\xi t^3r^{1+\xi}\log(2r)$，核至多 $C g_t/r$，求和至 $r\lesssim K$ 得 (6)。

在 $G^p(i,F)\ge c g_s$ 的点集 $E$ 上，由[已知窗的加权行和 (14)](../twoleg/grid.md#已知窗的加权行和)的同一证明，对任意根 $u$ 有
$$
        \frac{g_s}{t^3g_t}\sum_{i\in E}d_iG^p(u,i)
                                  \lesssim_\xi J G^p(u,F).         \tag{7}
$$
具体地在[零背景开迹](../../switch/background.md)上，以 $u,F$ 为端，每个已访点在 $E$ 时计一次 $d_i$ 乘其当前振幅平方。一次矩至少为 $c g_s\sum_E d_iG^p(u,i)$，二次矩至多为 $C_\xi t^3g_t J$ 乘该一次矩，后者用 (6) 和 $G^p(j,F)\lesssim g_s$。对总质量 $G^p(u,F)$ 用 Cauchy 即得。取初图、根 $y$，整个 $Q_{3s}$ 皆可用。写 $Y=G(y,F)>0$，于是
$$
               \sum_z w_z A_z\lesssim_\xi R J,\qquad
                         A_z=G(y,U_z)/Y .                           \tag{8}
$$
表的选择可依赖路径，(8) 对每份实际表都成立。

## 乘积上界的纪录

以 $A(s)\ge1$ 表示 (1) 所需的最小常数。每个固定 $s$ 有限，因为访问一点的质量至多 $C\,C(x+y-2i)\le C G(x,i)G(y,i)$，由[单点命中](../../large-charge/twotrail.md)和复 Wick。若 (1) 失效，取 $A=A(s)=\max_{l\le s}A(l)\to\infty$，图及端点满足
$$
        X=G(x,F)>0,\qquad
        P=\mu_{xy}\{\text{命中 }Q_s\}\ge AXY/(2g_s)>0.
$$
用固定多座半径 $\lfloor s/8\rfloor$ 的盒覆盖 $Q_{5s/2}$，三倍盒全在 $Q_{3s}$，各自所需的完整邻域全在 $Q_{Ls}$。由纪录、概率密度比和固定倍率比较，
$$
                  \mu_{xy}\{\text{命中 }Q_{5s/2}\}\lesssim P.       \tag{9}
$$

在 $\mu_{xy}$ 和 $\mu_{xF}$ 上使用同一添表规则。以
$$
         \mathcal L(p)=G(F,F)-G^p(F,F)
$$
首次达到 $\eta_K g_s$ 时提前停止添表。若未达到，则读至终止。用平方振幅连续扣除已用的实际时间。[普通桥损失 (3)](../wire/anchor.md#弱端只出现一次)及复 Wick 给
$$
             \int \mathcal L(p_{\rm fin})\,d\mu_{xy}
                        \le \tfrac12 C(x+y-2F)\lesssim XY .
$$
故提前停止的质量至多 $C P/(\eta_K A)$。固定 $K$ 充分大后取 $\eta_K>0$ 足够小，使 $\mathcal L(p)\le\eta_Kg_s$ 时，在每座 $U_z$ 均有
$$
     G(U_z,U_z)-G^p(U_z,U_z)\le C g_s,\qquad
     |\{i\in Q_{3t}(z):G^p(i,F)<c g_s\}|\le K^{-2}|Q_{3t}|.
                                                                    \tag{10}
$$
这是初图完整性下的内点下界及损失逐项非负，窗权比至多 $C K^3$，可取 $\eta_K=c'K^{-6}$。

在表中舍去 $A_z>K^{q-1+3\xi}$ 的中心。由 (8) 其总权至多 $C_\xi K^{1-\xi}$。有入选者必命中 $Q_{5s/2}$，故由 (9) 舍去部分的权积分至多 $C_\xi K^{1-\xi}P$。记 $\int_*d\alpha$ 为对未舍去者的首入前缀积分，含 $w_z$，不含余程，按中心求和。$u$ 是首入点，$p$ 是该前缀的余图。令
$$
  B_z=\mu^p_{uy}\{\text{后段命中 }Q_t(z)\},\qquad
              a_z=G^p(u,U_z),\qquad b_z=G^p(u,F).
$$
用 (5) 和首入重拼，以及 $K$ 固定后 $A\to\infty$，得
$$
                   \int_* B_z\,d\alpha\gtrsim K P,\qquad
              \int_* b_z\,d\alpha\lesssim K X .                   \tag{11}
$$
第二式重拼到同一条 $\mu_{xF}$ 普通桥。每个时刻的选择只读此前缀。此处不需要 $\mu_{xy}$ 的总质量与 $P$ 同阶。

## 同一条改接桥上的损失

在 $\mu_{xF}$ 上，设 $p_z$ 是 $z$ 入表时的余图。记
$$
       Z=\sum_{z\text{ 入表}} w_z
             [G^{p_z}(U_z,U_z)-G^{p_{\rm fin}}(U_z,U_z)]/g_t .
$$
由 (10) 可以在每处用 (3)，故
$$
               \int_* \frac{(a_z/R)^2}{b_z}\,d\alpha
                          \lesssim\int Z\,d\mu_{xF}
                          \lesssim_\xi J X .                       \tag{12}
$$
为说明后一个上界，在 $\mathcal L$ 首次达阈值时停止，未达则在终止时停下。此时的全部表已知。停前部分由 (10) 至多 $C K/R\lesssim1$。停后若有余路，给定这份前缀，设当前位置 $v$、余图 $p_*$，按[绝对时间停点](../twoleg/grid.md#在普通桥上求和)后段为 $\mu^{p_*}_{vF}$ 除以质量 $G^{p_*}(v,F)$。舍去 (10) 中的坏行及其对应列，费用至多 $C K^{-1}$，用每行在该窗的均值至多 $C g_t$。对余下的 $i,j$，由[同一删路上界](../wire/anchor.md#弱端只出现一次)，后段对 $G^{p_*}(i,j)$ 的损失积分至多
$$
                    C g_s[G^{p_*}(v,i)+G^{p_*}(v,j)] .
$$
对各窗求和、除以 $g_t$，用 (7) 于 $p_*$ 的好行，条件上界即 $C_\xi J$。此处不要求停后尚有一座完整小窗。

在每份计入 (11) 的前缀上 $Q_{Lt}(z)$ 完整，故对 $B_z$ 用尺度 $t$ 的纪录和 $G^p(y,U_z)\le G(y,U_z)$。由 (11)、(12) 及 Cauchy 得
$$
 \begin{aligned}
      K P
       &\lesssim \frac{A Y}{g_s}
                  K^{q-1+3\xi}\int_*(a_z/R)\,d\alpha\\
       &\lesssim_\xi \frac{A X Y}{g_s}
                  K^{q-1+3\xi}\sqrt{KJ}
         \lesssim_\xi P K^{q-1/2+4\xi}.
 \end{aligned}
$$
先选 $\xi$ 使 $q+4\xi<3/2$，再固定充分大的 $K$，取纪录充分大，矛盾。这就证明 (1)。

## 由一次有正条件概率的命中得到时间

以 $\Lambda(s)\ge1$ 表示 (2) 所需常数。固定半径的有限性仍由单点命中及一访给出。假设有 $\Lambda=\Lambda(s)=\max_{l\le s}\Lambda(l)\to\infty$，另取相应图及根使
$$
     P=\mu_{xy}\{\text{命中 }Q_s\}>0,\qquad
                \int T_{Q_{10s}}\,d\mu_{xy}\le 2\Gamma_s P/\Lambda.
$$
此时 (9) 仍成立，把原来的覆盖换成半径 $\lfloor s/8\rfloor$、十倍盒都在 $Q_{10s}$ 内的覆盖，对每座盒用 $\Lambda$ 和上式。

以下只需一个固定 $K>10(L+1)$，$t=\lfloor s/K\rfloor$。用 $O(K^3)$ 座半径 $t$ 的盒覆盖 $Q_s$。至少一座 $Q_t(z)$ 的命中质量 $\ge c_K P$。从 $x$ 起读到首次进入 $Q_{(L+1)t}(z)$，记 $u,p,d\alpha$ 同前，$U$ 是 $Q_{3t}(z)$ 上的均匀概率。由 (9)，
$$
  \int G^p(u,y)\,d\alpha\le C P,\qquad
  \int\mu^p_{uy}\{\text{命中 }Q_t(z)\}\,d\alpha\ge c_K P.
$$
因此余程条件命中概率至少 $c_K/(2C)$ 的前缀在 $G^p(u,y)d\alpha$ 下的质量至少 $c_K P/2$。在每一份这样的前缀上，(1) 给出
$$
                   G^p(u,U)G^p(y,U)\gtrsim_K G^p(u,y)g_t .
$$
由[两副本乘积下界与 Wick (5)](../recurrent/stopping.md#剩余响应与后半路)，令 $V=G^p(u,U)G^p(y,U)$，有
$$
        V^2\le C^p(u+y-2U)
                     [G^p(u,y)G^p(U,U)+V].
$$
该式的两个起点可分别指定为 $u,y$，只对两个 $U$ 标签独立平均。因 $G^p(U,U)\lesssim g_t$，得 $C^p(u+y-2U)\gtrsim_K G^p(u,y)g_t$。现在 $Q_{Lt}(z)$ 仍完整，由[双窗到时间 (4)–(5)](../column/history.md#两根外腿的一访与时间)，
$$
               \int T_{Q_{3t}(z)}\,d\mu^p_{uy}
                            \gtrsim_K \Gamma_t G^p(u,y).
$$
重拼给 $\int T_{Q_{10s}}\,d\mu_{xy}\gtrsim_K\Gamma_s P$，与纪录矛盾。最后这一步只要 $1<q<2$ 和 (1)，门槛 $q<3/2$ 用在 (12) 之后的幂次比较中。
