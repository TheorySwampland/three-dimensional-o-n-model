# 跨越一个纪录缺口只付荷二权的幂次

**研究稿，待复核。** 三维零场最近邻铁磁 XY，取自由磁化率阈值 $\beta_\chi$ 的自由态。W 表示以方差定标的磁场的每个标度子列极限的四点均满足 Wick 分解。下面给出[跨过增长停滞区间](../../large-charge/recordjump.md)与[行列式传递](../../large-charge/conedrop.md)的一种合用方式。主要改动在一个长缺口中怎样把近端移开。近端二点若急降，必须提前停止移动，并在[近腿估计 (3)](../../large-charge/nearleg.md)保留普通二点的比值。

写 $|x|=|x|_\infty$，$Q_s=\{|x|\le s\}$，$z_x=e^{\mathrm i\theta_x}$，点名也用作单位荷。置
$$
 \begin{gathered}
 C(P)=\langle z^P\rangle,\qquad G(x)=C(x-0),\qquad K(x)=C(2x-2\cdot 0),\\
 g(l)=G(le_1),\quad k(l)=K(le_1),\qquad
 X_s=\sum_{Q_s}G,\quad Y_s=\sum_{Q_s}K,\quad A_s=X_s/s^3,\\
 a_i=2^{-3i/2}X_{2^i},\qquad h_i=2^{3i/2}g(2^i),\qquad
 w_i=2^{3i} k(2^i),\qquad \eta=1/4,\\
 V_i=\max_{0\le l\le i}2^{-\eta(i-l)}\sqrt{w_l},
 \qquad W_i=\sum_{l\ge0}2^{-\eta|l-i|/2}V_l^2,\qquad R_i=1+\log_2(1+W_i).
 \end{gathered}
$$
下面称 $i$ 为纪录，若 $2^{\eta i}a_i$ 不小于此前所有值。$W_i$ 与假设 W 含义不同。只在 W 下使用卷积，以保证 $Y_s=s^{o(1)}$，$W_i<\infty$ 且 $R_i=o(i)$，见[荷二增长判据](../../large-charge/chargecriterion.md)。对任意固定 $\delta>0$，
$$
           R_i\le C_\delta \log(2+Y_{2^L})\qquad (0\le i\le(1-\delta)L)
                                                               \tag{1}
$$
由[卷积求和 (5)](../../large-charge/recordjump.md)即得。常数下文均与尺度无关。

## 传递量和结论

固定末纪录 $n$，$D=2^n$，取[轴向锥的传递量](../../large-charge/conedrop.md)
$$
 \begin{gathered}
 \mathcal Y=\{y:-102D\le y_\ell\le -98D,\ 1\le\ell\le3\},\\
 S_r=\{u:r\le u_1<5r/4,\ \delta_* r\le u_2,u_3<2\delta_*r\},\\
 D^y_{uv}=\frac{C(0+u-y-v)}{G(y)},\qquad
 B_D=\frac{\sqrt{k(\lfloor D/8\rfloor)}}{A_D},\\
 p_i=\max\left\{p:\#\left\{u\in S_{2^i}:
       \min_{y\in\mathcal Y}\frac{D^y_{0u}}{G(u)}\ge p\right\}
                               \ge |S_{2^i}|/2\right\}.
 \end{gathered}
$$
这里 $\delta_*<1/16$ 取该文中增长参数 $1/2$ 所用的小常数，$i$ 从充分大的固定指标起算。我们的纪录也是该文 $1/2$ 的纪录。对任意两个纪录 $i<j\le n$，有
$$
 \begin{gathered}
 p_n\le C B_D,\qquad p_j\ge c 2^{i-j}p_i,\\
 p_j\ge c p_i-C B_D\qquad(j-i\le M,\ i\ge i_0(M)).
 \end{gathered}                                                    \tag{2}
$$
均由该文 (5)–(7) 得到，$c,C$ 与固定正整数 $M$ 无关。对任一固定的首纪录 $i$，$p_i$ 有与 $n$ 无关的正常数下界。

**长步。** 对相邻两个纪录 $i<j\le n$，另有
$$
                  \boxed{\quad p_j\ \ge\ 2^{-C(R_i+R_j)}p_i .\quad} \tag{3}
$$
内部不再出现 $j-i$。旧的[区间跳跃 (11)](../../large-charge/recordjump.md)对 $W_i+W_j$ 付的是指数损失，且当预移位随尺度增大时，那里的短距比较常数未作控制。

## 分离两根独立普通开迹的起点

令 $s=2^j$，$l=2^i$，$T=\lceil C_1(R_i+R_j)\rceil$，其中 $C_1$ 取充分大的绝对常数。若 $j-i\le 64T$，(2) 已够。以下假定 $j-i>64T$。设 $t$ 是 $[l,2^T l]$ 内满足
$$
                          g(t)\le 2^{-40T}g(l)
$$
的首个整数，若不存在则取 $t=2^T l$。将
$$
        E=\{u:4t\le u_1<5t,\quad \delta_* l\le u_2,u_3<2\delta_* l\}
$$
用作过渡点集。对所有 $u\in E,\ v\in S_s,\ y\in\mathcal Y$，有
$$
                         D^y_{uv}\ \ge\ c A_s .                    \tag{4}
$$

给出重叠估计。由[两根分离开迹 (7)–(8)](../../large-charge/recordjump.md)，用独立普通链 $0\to y,u\to v$，其经过 $x$ 的概率分别记作 $P(x),Q(x)$，则
$$
                  D^y_{uv}\ge G(v-u)\exp\left(-C\sum_x P(x)Q(x)\right).
$$
这里 $G(v-u)\asymp A_s$ 由外纪录及位置比较得到。将 $x$ 到第一对和第二对端点的最短距离分别与一取大，记为 $d_1,d_2$，写 $\alpha=\lfloor\log_2 d_1\rfloor,\ \beta=\lfloor\log_2 d_2\rfloor$。固定这两个指标时格点数至多 $C2^{3\min(\alpha,\beta)}$。由[近腿界 (1)](../../large-charge/nearleg.md)，
$$
           P(x)\le C 2^{-3\alpha/2}V_\alpha,\qquad
           Q(x)\le C 2^{-3\beta/2} V_\beta\min(1,2^{j-\beta}).       \tag{5}
$$
对 $\max(\alpha,\beta)\ge i+T$ 的部分，按上述重叠估计 (8) 直接求和，至多
$$
 C \sum_{h\ge0}2^{-\eta[(i+T-h)_++(h-j)_+]}V_h^2
                         \le C 2^{-\eta T/2}(W_i+W_j).
$$
末步使用缺口内的 $V_h\le C 2^{-\eta(h-i)}V_i$ 及 $V_{h+1}\le 2^{3/2}V_h$，见该文 (4)、(8) 后的求和。只对满足最大指标条件的部分使用此估计，故不必先有 $t=2^T l$。

若 $\max(\alpha,\beta)< i+T$，由两组端点相隔至少 $4t$，有 $\max(d_1,d_2)\ge 2t$。这时必发生了提前停止。对相应较大距离的那一条普通链，有改进
$$
                      P(x)\ \text{或}\ Q(x)
                 \ \le\ C 2^{-20T} 2^{-3i/2} V_i .                 \tag{6}
$$
具体地，将 $x$ 移至原点，链的近远端记为 $b,c$，$|b|\ge t$，取 $y_*=le_1$。链的分母 $G(b-c)$ 与其端距处的 $A$ 可比，$G(c)\lesssim G(b-c)$，且 $A_{|c|}\lesssim G(b-c)$，因为 $|c|\ge |b-c|/2$ 且两个端距在末纪录或 $s$ 的固定倍率。记 $H_{bc}=C(2\cdot 0-b-c)$。用[近腿界证明 (3)](../../large-charge/nearleg.md)中的背景三角式，得
$$
  \frac{H_{bc}}{G(b-c)}
  \le C\frac{H_{b y_*}}{G(y_*)}
      +2\frac{G(b)}{G(y_*)}\frac{H_{y_* c}}{G(b-c)} .
$$
[逐腿反射 (1)](../../large-charge/pointmirror.md)把首项控制在
$C\sqrt{k(\lfloor l/8\rfloor)}\sqrt{G(b)/G(y_*)}$，另一项由 (5) 的同一近腿界至多为 $C 2^{-3i/2} V_i G(b)/G(y_*)$。因 $G(b)\le g(t)$ 以及 $\sqrt{k(\lfloor l/8\rfloor)}\le C2^{-3i/2}V_i$，得到 (6)。

按 $d_1,d_2$ 较大者选用 (6)，另一因子按 (5) 以较小的指标 $h$ 求和。每个 $h$ 至多 $C2^{3h}$ 个点，不必再乘较大指标的种数。于是这部分代价至多
$$
      C 2^{-20T}2^{-3i/2} V_i
                   \sum_{h\le i+T} 2^{3h/2} V_h
      \le C 2^{-17T} V_i^2 .
$$
末步对 $h\le i$ 用 $V_h\le 2^{\eta(i-h)}V_i$，以上用相邻上界。取 $C_1$ 充分大，总重叠有绝对上界，证得 (4)。

## 从内纪录到过渡点

$g$ 对数凸且 $g(0)=1$，故 $g(x+1)\ge g(1)g(x)$。由 $t$ 的选取有 $g(t)\ge c 2^{-40T}g(l)$。又 $g(l/2)\lesssim g(l)\asymp A_l$，故将 $l/2,t$ 上的割线向右外推至 $8t$ 得
$$
                           g(8t)\ge 2^{-C T} A_l .                  \tag{7}
$$
这一步不从 $l$ 直接外推到 $2^T l$。

固定 $y\in\mathcal Y$。对 $z\in S_l,\ u\in E$，按[行列式比较 (4)](../../large-charge/conedrop.md)及 $G(y-z)\le G(y)$，
$$
 D^y_{zu}\ge G(u-z)-G(u)
        \ge g(u_1-\lfloor l/2\rfloor)-g(u_1)
        \ge c(l/t) g(u_1)\ge 2^{-C T} A_l.                          \tag{8}
$$
中间的距离比较由 $|u-z|_1\le u_1-l+2\delta_*l$ 给出。这也是过渡集只在第一坐标放宽的原因。轴差分下界用[单点预测 (6)](../../continuity/prediction.md)在任意轴距 $d$ 有 $g(Bd)\le g(d)/2$，其中 $B$ 为充分大的固定整数，再用 $g$ 凸性。

两次使用[窗口二访 (3)](../../switch/window.md)的约分形式。若点集 $A$ 上 $D^y_{0z}\ge m>0$，则对外点 $b$ 有
$$
 D^y_{0b}\ \ge\quad
      \frac{m \sum_{z\in A}D^y_{zb}}
           {4\max_{w\in A}\sum_{z\in A}D^y_{zw}} .                 \tag{9}
$$
取权 $\mathbf1_A(z)/D^y_{0z}$，上界二访右端中的列和并约去一次 $\sum D^y_{zb}$ 即得，若该和为零则显然。对所用两集，Wick 上界为 $D^y_{zw}\le G(z-w)+C G(w)$。

先取 $A$ 为 $S_l$ 中定义 $p_i$ 的至少半数点。取 $m=c A_l p_i$，列和至多 $C X_l$。由 (8) 得对每个 $u\in E$ 都有
$$
                            D^y_{0u}\ge 2^{-C T} A_l p_i.
$$
再取 $A=E$，其大小至少 $c l^3$，列和至多 $C (X_{12t}+t^3 A_l)\le 2^{C T} X_l$。由 (4)、(9) 得对所有 $v\in S_s$ 有 $D^y_{0v}\ge 2^{-C T} A_s p_i$。当 $p_i=0$ 所求直接成立。由于 $G(v)\lesssim A_s$，且各步对 $y$ 一致，得到 (3)。

这里的长步没有用 W 的收敛速度。W 用于控制 $R_i$ 和使用 (2) 中的固定跨度传递。若纪录缺口很多，(3) 的对数代价之和仍可能与总跨度同阶。
