# 外场磁矩的每一枚额外净荷都给一个融合幂

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)。记
$$
     g_r=a_r^2=\langle z_0\bar z_{re_1}\rangle_\infty,\qquad
     b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle_\infty,\qquad
     d_r=b_r/g_r,\qquad z_x=e^{\mathrm i\theta_x}.
$$
由[原格二荷指数](../pole/exponent.md)，对任意 $0<\alpha<D_2-2\Delta$ 有
$d_s/d_r\lesssim(r/s)^\alpha$，$1\le r\le s$。在如下两种图中读同向纵场 $h\ge0$ 下的磁矩 $C(P)=\langle z^P\rangle_h$，点名表示单位正荷。

* **内区。** [一枚标点](marked.md)的有限图，普通边可任意削弱，场支于 $Q_N$ 外。令 $w=W_{\lfloor N/8\rfloor}$，$1\le s\le N/1000$，标签在 $Q_{\lfloor N/40\rfloor}$。
* **整层。** [平移不变层](../amplitude/planar.md)的全格图，场只依赖高度，标签都在选定的一张格层上，$w$ 是该层实际磁化。允许整层硬钉的极限。齐次场时也允许三维标签。

两种情形均设 $w\le\epsilon_0 a_s$，$\epsilon_0$ 是充分小的常数。令 $P$ 由 $j$ 个普通中心和 $k$ 个二荷中心组成，各带 $\pm1$ 或 $\pm2$ 的相应荷。记 $n=j+k$，总荷绝对值 $H\ge1$。设中心互距在 $[c r,r]$ 内，其中 $0<c<1$ 固定，$1\le r\le s$。则
$$
 \boxed{\quad
       0\le C(P)\le C_{n,c}
          \left(\frac w{a_r}\right)^H
          \left(\frac{d_s}{d_r}\right)^{H-1} a_r^j b_r^k .
 \quad}                                                            \tag{1}
$$
单中心亦可用任意 $r$。相对[任意净荷的最近距离界](../amplitude/external.md)，这里对相隔同阶的一组中心多保留了 $H-1$ 个荷比。特别 $H=2$ 时费用为
$$
                 C_{n,c}\frac{w^2 d_s}{b_r}\,a_r^j b_r^k .
$$
分母 $b_r$ 允许小于 $g_r$ 一个幂次。下面的交换始终让全部场腿留在同一份输出中。

## 同一尺度的输入

内区情形先按 Ginibre 补齐普通边到全格，原场按零延拓；固定点后再送自由穷竭。整层情形只取有限场后送极限。统一将场接至共同自由点 $\star$，磁矩均以补齐净荷后的零场矩计算。总荷为正时，加入的 $H$ 枚 $\star$ 标签全为负。可设 $w>0$，$w=0$ 时由同号或普通 Wick 上界即可。

取互距为 $r$ 的固定正倍数的局部点 $x,y,u,v$。只在含有不同名字的项中要求不同位置，允许明写的倍荷。下列界的常数允许依赖距离倍率，
$$
\begin{aligned}
   G(x,y)&\asymp g_r,\quad G(x,\star)\le w,\\
   C(2x-2y)&\lesssim b_r^2,\quad
   C(2x-u-v)\lesssim b_r g_r,\quad C(2x-u-\star)\lesssim w b_r,\\
   C(2x-2\star)&\lesssim w^2 d_s,\quad
   C(x+y-2\star)\lesssim w^2 d_s/d_r .
\end{aligned}                                                       \tag{2}
$$
这里 $G(x,y)=C(x-y)$。内区见[内区二荷](../amplitude/interior.md)、[六个半空间](../amplitude/face.md)、[带外场的近腿](../amplitude/external.md#当地的三点)及[同号两腿](../amplitude/split.md)。整层的前两行与同点上界见[弱磁化层 (1)、(4)](../amplitude/layer.md)及[层内场腿 (1)](../amplitude/planar.md)。最后一项按[一张平移不变层](../arm/calibrate.md#一张平移不变层)的局部比较，但在距离 $r$ 而非自然半径上使用。具体在该层距 $x,y$ 均与 $r$ 可比的方块中取辅助点 $u,v$。由
$$
 C(2x-u-v)\,w
   \le C(2x-u-\star)G(x,v)+C(2x-v-\star)G(x,u)
$$
及撤场后的[分离三点下界](../../embedding/association/harmonic-bridge.md#结论)，至少在方块的固定大比例上有 $C(2x-u-\star)\gtrsim w b_r$，因为例外集的直径可先取得任意小固定倍的 $r$。对 $y$ 同做。由[局部比较 (4)](../amplitude/split.md#一个局部比较)的带背景两访证明，
$$
                 C(x+y-2\star)
          \lesssim [C(2x-2\star)+C(2y-2\star)]/d_r .
$$
其中只需平面行和 $\sum_u G(u,v)\lesssim r^2g_r$，由 $2\Delta<2$ 足够。$r$ 有界时直接用[局部换位](../../embedding/energy.md#有界电荷的局部换位)。齐次场用三维的同一证明。

## 只转移负二荷

设总荷为正，记
$$
                    W(P)=a_r^j b_r^k .
$$
先消去局部负二荷。令 $i$ 为当前一枚负二荷，$J$ 为当前所有正二荷中心的集合。对 $i$ 和 $J$ 内各中心 $x_t$ 取辅助点 $u_t$，相距 $\delta r$ 量级，$\delta$ 只依赖 $n,c$ 且充分小，整层情形仍在层内。令
$$
            Q=-x_i+u_i+\sum_{t\in J}(x_t-u_t).
$$
对于同一中心始终保留原辅助点。在余表中可能有位于 $u_t$ 的负普通荷，此时 $x_t$ 仍有一枚或两枚正荷。若其正荷也已全部取走，则 $u_t$ 上负荷仅作为独立负普通荷保留。所有不同的候选位置间距仍可比于 $r$。

由[辅助偶极交换](../row.md#按自身单位去掉二荷)，从 $P-Q$ 在 $x_i$ 的一枚负腿出发，有
$$
       C(P)\le\sum_v C(P+x_i-v)\,\frac{C(Q-x_i+v)}{C(Q)}.           \tag{3}
$$
右边的 $v$ 取差荷中的正腿。所有 $\star$ 腿始终同为负，不能成为 $v$。以下列出系数上界及去掉一枚负二荷后的权比。

| $v$ | 系数上界，略去常数 | $W(P+x_i-v)/W(P)$ |
|---|---|---|
| 正普通腿 | $b_r$ | $1/b_r$ |
| $x_t,\ t\in J$ | $b_r^2/g_r$ | $g_r/b_r^2$ |
| 空辅助点 $u_t,\ t\in J$ | $b_r/g_r$ | $g_r/b_r$ |

前两行是[外场辅助偶极 (3)](../amplitude/external.md#各自宽度的辅助偶极)的单尺度版本，只涉及不含 $\star$ 的中性局部表。整层时同一估计成立。确实单个中心上的一次加荷用 (2) 的 $C(2x-u-v)$；两中心各加一次时用[层内六点交换](../amplitude/layer.md#分离二荷的固定阶上界)。分母的短偶极积下界只要求普通二点与 $g$ 可比，取 $\delta$ 充分小。加入其余偶极的四腿换位只用这两项和该下界。第三行在 $Q$ 中去掉 $x_t-u_t$，分子变成新背景上加 $x_t-x_i$，付第一行的 $b_r$，分母付增添偶极的下界 $c_\delta g_r$。若 $u_t$ 上已有负荷，差荷在该点为零，不会重复产生一枚新负荷。

每步使局部负二荷数减一，总荷不变，至多增加两枚普通腿。由表中乘积，证明 (1) 只须处理没有局部负二荷的情形。$r$ 小到容不下辅助点时，将全部二荷直接拆为两枚同号普通腿即可，因 $r$ 有界，按 $W$ 只损常数。此种情形以下所有位置上界均允许有界距离及同点，正负源重合时保留标号。

## 在同号比较中同时使用全部负腿

现有 $k$ 枚局部正二荷、若干正普通腿，共 $L$ 枚正标签。局部负普通腿为 $y_1,\ldots,y_{L-H}$。设 $\eta=d_s/d_r$。取共同负源
$$
     Z_\omega=\frac{z_\star}{w}
        +\mathbf1_{\rm 内区}\frac{z_f}{g_s}
        +\frac{\eta}{g_r}\sum_{j=1}^{L-H}z_{y_j},\qquad
     c(S)=\frac{1}{|S|!}\Big\langle z^S\bar Z_\omega^{\,|S|}\Big\rangle .
$$
内区的辅助点 $f$ 距全部局部标签均与 $s$ 可比，可沿第一坐标移动 $3s$，仍在保留的内区。若靠近 $Q_{\lfloor N/40\rfloor}$ 的边缘，可向盒内移动。整层无须此点。对正标签位置 $x,x'$，有
$$
   c(x)\gtrsim1,\qquad c(x,x)\lesssim d_s,\qquad c(x,x')\lesssim\eta .
                                                                    \tag{4}
$$
第一式在内区保留 $f$，整层则 $G(x,\star)=w$。后二式中仅含 $\star$ 者由 (2)。仅含 $\star,f$ 者还用[保留一根外腿](holder.md#保留一根外腿的裂腿界)及[两枚相同远腿](ghost.md#增广图内的输入)在端距 $s$、裂距 $r$ 的估计，分母 $g_s$ 对应每枚 $f$。有一枚或两枚 $y$ 时，异点 $x,x'$ 的项按普通 Wick 在未乘 $\eta$ 前已有常数上界；同点项在未乘 $\eta$ 前至多为 $C d_r$，由 (2) 及[一近一远 (3)](ghost.md#增广图内的输入)。因 $\eta\lesssim1$，这就给 (4)。对 $r,s$ 只差固定倍数的情形，相同上界只需 (2) 及普通 Wick。若 $r$ 有界，含 $y$ 的项中对其它远腿仍先用普通 Wick 保留 $w,g_s$。

在 $L$ 枚正标签上取一棵树，优先连上 $k$ 对同中心标签。从任一根开始逐枚加入。由[固定负源的同号比](../axis/shift.md#反号源固定后的同号比)，加入子点 $u$ 的比至多为 $c(u,v)/c(v)$，其中 $v$ 是已在表中的父点。此处在另外的正标签上先微分，再对两枚剩余标签用 Rayleigh 不等式即可；标签允许同址。若 $L\ge2$，第一条边直接付二点 $c$，其后用 (4)，得到
$$
             c(S)\lesssim_n d_s^k\,\eta^{L-1-k}
                           =d_r^k\,\eta^{L-1}.
$$
仅一枚正标签时，直接用 $G(x,\star)\le w$。在负源中只保留指定的 $H$ 枚 $\star$ 与各枚 $y$，便有
$$
      C(P)\lesssim_n w^H (g_r/\eta)^{L-H}
                       d_r^k\,\eta^{L-1}
                 = (w/a_r)^H \eta^{H-1}W(P).
$$
末式用普通腿数 $2L-H-2k$，证明 (1)。整个论证只取固定阶，没有给出阶数增长时的指数型常数。
