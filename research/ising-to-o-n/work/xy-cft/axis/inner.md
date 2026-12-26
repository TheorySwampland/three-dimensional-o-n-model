# 内部标记迟返仅支付小半径的二荷包络

**研究推导，待复核。** 取[内部时间标记](marked.md)的三维临界自由 XY、$R=2^j,\ j\in\mathcal D$、普通桥窗 $f$、$U,V,h$ 和 $T^+(v)$。令
$$
    w_s=s^{3/2} b_s,\qquad W_s=\max\{1,\max_{1\le l\le s}(l/s)^\epsilon w_l\},
            \qquad M_s=s^{3/2}W_s .
$$
存在固定 $\epsilon,\eta>0$，当 $\sqrt R\le s\le R$，对**固定** $x\in U$ 有
$$
  \boxed{\quad
     \int\!\!\int_{\{x_v=x\}} T^+(v)(x+Q_s)\,dv\,d\mu_{ff}
        \ \lesssim\ a_R b_R\, M_s
            \left(1+\sqrt{\frac{W_s}{w_R}}\right)(s/R)^\eta .
       \quad}                                                      \tag{1}
$$
特别，相对于 $a_R b_R\Gamma_s$ 的代价至多
$C(W_s/w_s)(1+\sqrt{W_s/w_R})(s/R)^\eta$。这里不需知道 $s$ 与 $R$ 之间是否有二荷峰。若 $s$ 也在联合纪录上，$w_R,w_s$ 有固定正下界。于是对 $f$ 归一为 $\|f\|_1\lesssim1/\sqrt{a_R}$ 的情形，可用 $C b_R\Gamma_s W_s^{3/2}(s/R)^\eta$。仍要求 $f_i\lesssim R^{-3}/\sqrt{a_R}$ 且支持与标记宏观分离。

先证明对 $x\in U$ 求和后的 (1)，右端再乘 $R^3$。这一形式只需 $U$ 宏观有界。定义
$$
       \mathscr M(F)=\frac1{a_R\Gamma_R}
         \int\!\!\int_{\{x_v\in U\}} F(\gamma,v)\,dv\,d\mu_{ff},\qquad
       \mathbb E_* =a_R^{-1}\int d\mu_{ff}.
$$
$\mathscr M$ 是总质量有界的正测度，由[一枚时间切口](palm.md)及 $H_{ab}(x)\lesssim a_R b_R$，$a,b\in\operatorname{supp} f,\ x\in U$。这里和下文外半径的二荷包络可任取固定 $\rho_0\in(3-\alpha,3)$，以[普通历史 (2)](marked.md#纪录上普通二点的双边比较)确保合格。置 $\rho=3/2+\epsilon$，$\epsilon$ 小于 $\rho_0-3/2$，记 $B_\sigma(l)=\max_{t\le l}(t/l)^\sigma b_t$。用到
$$
 B_{\rho_0}(l)\lesssim b_R(R/l)^{\rho_0},\qquad
 B_{\rho_0}(l)\le B_\rho(l)\lesssim W_s s^{-3/2}(s/l)^\rho
                                   \qquad(1\le l\le C s).           \tag{2}
$$
以下设 $\delta=s/R$ 足够小，并按固定小比例扩大 $V$ 仍与 $f$ 分离。

## 以真实标记积分代替定长时钟

记 $T$ 为全程时间，取任意 $\xi\in(0,3-\rho)$ 与任意充分大的固定奇数 $n$。有
$$
 \begin{aligned}
   \sup_{y\in V}\mathbb E_* [T(y+Q_s)/M_s]^n
                      &\lesssim_n1,\\
   \mathscr M\left[
       \left(\sup_{y\in x_v+Q_s,\ 1\le l\le s}
             \frac{T(y+Q_l)}{M_s(l/s)^\xi}\right)^n\right]
                      &\lesssim_n\delta^{-\rho_0}.
 \end{aligned}                                                       \tag{3}
$$
首行按[上占据的分格](cell.md#小盒的最高占据)，所有标记用 (2) 次个费用，原两端都远，合计付 $C a_R$，由[体窗的计算](marked.md#体窗的停后小集)。次行在每个给定 $x=x_v$ 时，先对相对 $x$ 固定的一个 $l$ 盒做同样分格，要求抽出的 $n$ 个时间标记彼此及与 $x$ 分离 $c_n l$。连同 $x$ 处原标记一起，沿路径切开 $n+1$ 次，所有切口处各给一枚二荷，沿程符号交替，两个外端各一普通腿。偶数个切口时两端异号。放开指定配偶即得相应荷矩上界，有限种顺序与标号只改 $C_n$。按[不同距离的荷表 (3)](cell.md#不同距离的局部荷表)，每个双荷都可用 $B_{\rho_0}(c_n l)$。对原标记用 (2) 首项，其余用次项。求 $x$ 的和后，分离部分除以 $a_R\Gamma_R M_s^n$ 至多
$$
             C_n(R/l)^{\rho_0}(l/s)^{n(3-\rho)} .
$$
若抽样常常不分离，仍有一小子胞承载固定比例总时长，底层用 $T_i\le1$ 及 $\mathscr M(1)\lesssim1$。按原法吸收各子胞，再求 $O((s/l)^3)$ 个覆盖盒的和，取 $n(3-\rho-\xi)>3+\rho_0$ 即可。

从 $v$ 向前读到首次距 $x_v$ 为 $\lceil hR\rceil$，停点记 $u$，此前全部位置含停点为 $\mathcal P$。给定已读资料取 $E\subset x_v+Q_s$，满足
$$
   |E|\le\nu s^3,\qquad
   \operatorname{dist}(E,\mathcal P)\ge dR,\qquad
                K/R\le d\le\delta,\quad d/\delta\le\nu\le1 .
$$
则对任意 $0<\theta<1-\rho/3$ 及充分大固定奇数 $n$，
$$
       \mathscr M\big[(T^+(v)(E)/M_s)^n\big]
                    \lesssim_n d^{-C_*}\nu^{n\theta},              \tag{4}
$$
$C_*$ 与 $n$ 无关。若只保留 $u\in V$，已读规则可以按每个 $x,v$ 自选停点，仍需未读当前停留。$d=K/R$ 时不要求空隙。

按[保留空隙的停后交换 (5)](cell.md#保留空隙的停后标记)。现在用 $l=\lfloor c_n s\nu^{1/3}\rfloor$，要求给定标记 $x$ 也与停后选出的每一点分离至少 $l$。不分离的聚集费用用 (3) 次行，取 $3\theta<\xi$。在 $d^2R$ 充分大时，仍取不超过 $c'_n dR$ 的辅助偶极长度 $t_0$，依旧在**外半径** $R$ 用普通历史选取，故 $t_0/R\gtrsim_n d^2$，且 $t_0\ll l$。对交换两份表的处理有如下修改。

1. $E$ 中保留下来临时换端的至多四个标记坐标，现在扩大到 $x+Q_s$，每个费用 $O(s^3)$，余下各付 $\nu s^3$。原两端 $a,b$ 在积分恢复以前都固定。
2. 恢复时活的负端 $-u$ 连回已读前缀。对给定标记位置 $x$ 保留时间积分 $dv$，于此切开前缀，反转它与 $a$ 相接的部分。所得表把 $-u$ 换成 $a-2x$。这是带标记的精确还原，只需放宽余下配偶作上界。具体地，在还原表上读从 $a$ 到两枚 $x$ 中第一枚的路，接着从第二枚 $x$ 反向读到指定停止，剩余活动端就是 $u$。原时刻的停留拆为两份，Jacobian 为一。每个给定 $x$ 仅用固定标号，因而不再另付允许停止的时刻数。与 $b$ 有关的停止参数可仍取原值。
3. 放开指标后新增二荷至多付 $C_n b_R(R/l)^{\rho_0}$，因为到所有留下的坐标仍有至少 $l/2$ 的距离。两原端按 $f_a f_b$ 求和至多付 $C a_R$，可放大到 $C a_{t_0}$ 作为原证明的一对普通腿费用。对 $x$ 求和并除以 $\Gamma_R$ 后，新增费用合计至多 $C_n(R/l)^{\rho_0}$。其余二荷仍按 (2) 次项。故分离部分费用至多
$$
       C_n(R/l)^{\rho_0}
          (a_{t_0}/a_R)(s/t_0)^{4\rho}
                 \nu^{(n-4)(1-\rho/3)} ,
$$
由 $l\gtrsim_n dR,\ t_0\gtrsim_n d^2R$ 即得 (4)。

在 $d^2R$ 有界时，带原标记的全部传递权对 $x,u$ 合计至多 $C R^6$。事实上停点在 $V$，截去入边后前方已是未归一桥；每个 $x$ 的标记积分至多一，再求两点的和。任意余图上的 $E$ 时间 $n$ 次矩至多 $C_n M_s^n\nu^{n(1-\rho/3)}$，仍用 (2) 次项及[最窄层的分格](cell.md#保留空隙的停后标记)。因 $1/(a_R\Gamma_R)$ 至多为固定多项式，取 $C_*$ 足够大即得全式。

## 距已读位置较近

沿[内部标记的参数](marked.md#体窗的停后小集)取 $3/2<L<2,\ L(1/2-\tau)<3/4$，然后 $\epsilon$ 足够小。记
$$
                  r=\lfloor R\delta^L\rfloor,\qquad
                          K_s=W_s/w_R .
$$
这里 $\delta\ge R^{-1/2}$，故 $r\to\infty$。在 $x_v+Q_s$ 将距 $\mathcal P$ 至多 $C_2r$ 的部分按距离 $[dR,2dR]$ 作二进分层，最末层全取 $O(K)$ 宽。记各层为 $E_d$。对固定 $\gamma<1$ 充分接近一，使 $L\gamma>3/2$，有
$$
 \mathscr M(|E_d|/s^3)
      \lesssim K_s\,\nu_d,\qquad
                    \nu_d=d^\gamma\delta^{-3/2}.
$$
确实逐路将 $v$ 放大为对距每个 $y\in V$ 至多 $s$ 的全部时间求和。则左侧至多
$$
 \frac1{s^3\Gamma_R}
       \sum_{y\in V}\mathbb E_*
       [T(y+Q_s)\mathbf1_{\{\operatorname{dist}(y,\mathcal V)\le C dR\}}]
       \lesssim \frac{R^3 M_s}{s^3\Gamma_R}d^\gamma
$$
由 (3) 首行、两端到 $V$ 的距离及[小盒命中](../../non-gaussianity/transport/box.md)。

$|E_d|\le \nu_d^{1/2}s^3$ 时用 (4)，其余情形用 Markov 和 (3) 次行，得
$$
 \mathscr M(T^+(v)(E_d))/M_s
      \lesssim_n d^{-C_*/n}\nu_d^{\theta/2}
           +\delta^{-\rho_0/n}\sqrt{K_s}\,\nu_d^{1/4}.
$$
这里 $d/\delta\le\nu_d^{1/2}$，且 $\nu_d\lesssim d^{\gamma-3/(2L)}$，在 $\delta$ 小时小于一。取固定 $n$ 充分大，各层几何求和即得 $C(1+\sqrt{K_s})\delta^\eta$。

## 远处只用更短半径

按[远处换端 (5)–(6)](marked.md#远处换端的半径可以进一步向内)，在不超过 $r$ 的二进数中选 $t$ 最大化 $X_t/t^{1+\alpha/2}$。沿用该文 (6)，即使所选 $t$ 有界也可在完整邻域用固定距离换位和 $T_y\le1$，增大固定的 $C_2$ 即可。由 $t\le r\le s$，这次用
$$
 \begin{aligned}
       q_t\frac{a_R}{b_R}
         &=\frac{b_t}{b_R}\frac{a_R}{a_t}\\
         &\lesssim K_s (R/t)^{3/2}(s/t)^\epsilon
                         (r/R)^{1+\tau}(t/r)^{2-\alpha/2}\\
         &\lesssim K_s\delta^{-L(1/2+\epsilon-\tau)} .
 \end{aligned}
$$

换端后从 $z$ 反读的普通桥，迟返的时间一阶矩以 $C a_R s^3\sqrt{b_R W_s s^{-3/2}}$ 支付。确实用[近臂迟返 (6)](palm.md#一条臂的迟返)的镜像求和，以 $B_{\rho_0}(R)\lesssim b_R$ 支付远处，近处逐点以 $B_{\rho_0}(l)\le B_\rho(l)$ 用 (2) 求和。故这一部分在 $\mathscr M$ 下除以 $M_s$ 后，至多
$$
       C\frac{a_R q_t}{b_R}
              \frac{s^3\sqrt{b_R W_s s^{-3/2}}}{M_s}
                  \lesssim \sqrt{K_s}\,
                       \delta^{3/4-L(1/2+\epsilon-\tau)} .
$$
取 $\epsilon$ 足够小，指数为正。与近处合并得所求的积分式。

若 $\delta$ 有固定正下界，直接取 (3) 次行的全盒时间上界。此时盒可遇到端点，在每次分格的分离要求中加上距离两个原始端点至少 $c_n l$ 即可。分离项中两枚普通端的费用按 $f_a f_b$ 平均至多 $C_n a_l\lesssim a_R(R/l)^2$，只需 $n(3-\rho-\xi)>5+\rho_0$，其余不变。

## 取回给定标记

固定 $x$ 及原窗 $f$。对每个 $u\in Q_{\lfloor cR/20\rfloor}$，同时把标记和原窗平移 $u$，(1) 的左端不变。以预先固定的
$$
                   f'_i=\max_{|u|\le cR/20} f_{i-u}
$$
放大各平移窗，由逐步列权非负，左端只增。$f'$ 仍满足原假设，且与标记盒 $x+Q_{\lfloor cR/20\rfloor}$ 分离。对这些平移取平均即从已证积分式得到 (1)。
