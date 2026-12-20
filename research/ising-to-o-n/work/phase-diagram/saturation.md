# Q1　指定长闭环后剩余模型的磁化上限

取任意有限 $N\ge3$，固定 $\beta>0$，用[闭环分拆](partition.md)的 $m,c,d,\lambda,V$。在偶环面原模型的场 $hX$ 中，只数两端都不接场腿的闭环，记
$$
 H_n(h,\delta)=\mathbb E_h\sum_{L\ {\rm closed}}
              (\ell_L/V)\,\mathbf1_{\{\ell_L\ge\delta V\}},\qquad \delta>0 .
$$
在零场按和式中的权选取一条环，除以 $H_n(0,\delta)$ 归一化，删环后按访问表升维，抽取该模型的零场自旋。记这一联合概率为 $Q_{n,\delta}$，$\bar s$ 表示前 $N$ 个分量的整盒平均。

## 一　结论

定义
$$
 M_\delta=\begin{cases}
        m\sqrt{1-\delta/d},&0<\delta<d,\\
        0,&\delta\ge d .
          \end{cases}
$$
对每个 $\epsilon>0$，存在 $c_\epsilon>0$ 使充分大偶环面上有
$$
     Q_{n,\delta}(|\bar s|\ge M_\delta+\epsilon)
                             \le e^{-c_\epsilon V}.                         \tag{1}
$$
$M_\delta>0$ 时，超过 $M_\delta-\epsilon$ 的概率下极限严格正。即使长闭环在原零场图上已经是体积指数小概率事件，(1) 仍是**条件化后**的估计。

因此对任意 $h\downarrow0$、$hV\to\infty$ 有
$$
 \boxed{\qquad
   \lim_n \frac1{hV}\log\frac{H_n(h,\delta)}{H_n(0,\delta)}
                =M_\delta-m .\qquad}                                       \tag{2}
$$
事实上，由逐环删除，给原配分加场时，指定环本身无场腿，其它部分恰是改维模型加场。因此
$$
  \frac{H_n(h,\delta)}{H_n(0,\delta)}
       =\frac{Q_{n,\delta}[\exp(hV\bar X)]}
                    {\langle\exp(hV\bar X)\rangle_0}.                       \tag{3}
$$
分母的对数除以 $hV$ 趋于 $m$，用[小场割线](recolor.md#一小场的压强与图的总量)，$m=0$ 时由零场分类及凸性也成立。分子由 (1)、$|\bar X|\le1$ 和 $h\to0$ 得上界，正下界用方向均匀和 $M_\delta$ 附近的质量。若 $M_\delta=0$ 直接用 Jensen。按 $Q_{n,\delta}$ 加场乘权后，$\bar X$ 依概率趋于 $M_\delta$，由同一上下界可知。

## 二　门槛不超过宏观总质量

先设 $d>0$。在未删环的零场模型中，横轴 $Y$ 满足
$$
 \Pr\big(A_Y<c+\lambda\bar Y^2-\epsilon\big)
                                  \le e^{-c'_\epsilon V},                 \tag{4}
$$
$A_Y=\beta V^{-1}\sum_{ij}Y_iY_j$，和取所有无向近邻边。给出单侧界的理由。对固定 $u\in[-1,1]$，以 $\lambda(2u\bar Y-u^2)$ 替换右边的 $\lambda\bar Y^2$。每个平移不变 Gibbs 态上，$A_Y$ 的密度均值都至少为 $c+\lambda(2u\langle Y_0\rangle-u^2)$，因为在方向为 $e$ 的纯态两边之差为 $\lambda(m e_Y-u)^2$。对相应局域差的负值加充分小的固定正源，压强增量至多为源乘 $\epsilon/4$，用[小扰动式 (3)](recolor.md)的凸性论证，先取源足够小再取充分大体积。Chernoff 即给带 $\epsilon/2$ 余量的线性版本。取有限网使 $\lambda(\bar Y-u)^2<\epsilon/2$ 即证 (4)。

用[删环式 (3)](partition.md)传递 (4)，那里的 $F$ 可通过一致多项式逼近取任意连续的 $Y$ 轴函数，再按单调逼近取开集指标。右边的 $A_X$ 一致有界，左边非负。于是按未归一化单环测度 $\mu_1$ 抽取删后的自旋，各轴同时有 (4) 的下界，例外质量体积指数小。因此
$$
                      A\ge Nc+\lambda|\bar s|^2-N\epsilon
$$
也仅有相同级别的例外。另有删环后
$$
                      A+\ell_L/V\le Nc+d+\epsilon                         \tag{5}
$$
也仅有体积指数小的例外。确实，在任一改维模型中，$\langle e^{tVA}\rangle_v\le\mathbb E_v e^{tK'}$ 对 $t>0$ 成立，左边将边强乘 $1+t$，右边乘 $e^t$，配分的系数非负。乘上 $e^{t\ell_L}$ 后对 $\mu_1$ 积分，右端为 $\mathbb E_0[(K/V)e^{tK}]$。由零场压强可微，总副本密度的极限为 $Nc+d$，取小 $t$ 作指数估计即得 (5)。前因子可用 $K/V\le C_\eta e^{\eta K}$，取 $\eta$ 充分小。

在 $\ell_L\ge\delta V$ 上合并两界，得 $\lambda|\bar s|^2\le d-\delta+(N+1)\epsilon$。当 $\delta<d$，归一化常数有严格正极限，而且任意靠近 $M_\delta$ 的质量有正下极限，均由[分拆式 (12) 及其后推论](partition.md)得到。当 $\delta=d$，下一节说明归一化常数仅损失 $e^{o(V)}$，故 (1) 仍成立。

## 三　门槛以上的严格代价

由[长度代价](rate.md)及[开环式 (3)](maximum.md)，对每个固定 $x>0$ 有
$$
       -V^{-1}\log H_n(0,x)\longrightarrow I(\log\beta,x).
                                                                            \tag{6}
$$
确实，返回概率把 $\ell_L/V$ 换成 $t_L/V$，在 $K\le C V$ 上两种权之比至多为多项式，因为 $2\ell_L/(N+2K)\le t_L\le 2\ell_L/(N+2)$。取 $C$ 足够大，$K>C V$ 的贡献由总副本的指数矩压到比该有限代价更小。记右边为 $I(x)$，它在 $[0,d]$ 为零，且对 $\delta\ge d$ 和任意 $\eta>0$ 有 $I(\delta+\eta)>I(\delta)$。

下证 $\delta\ge d$ 时的 (1)，包括 $d=0$。反设有 $\epsilon>0$ 及子列，使 $Q_{n,\delta}(|\bar s|\ge\epsilon)\ge e^{-o(V)}$。由方向均匀，$\bar X\ge\epsilon/2$ 同样只付次体积代价。故可取 $h=h_n\downarrow0$ 充分慢，$hV\to\infty$，使
$$
              \log Q_{n,\delta}[e^{hV\bar X}]\ge hV\epsilon/3 .
$$
对 $h$ 用凸性，得到在这份加场后的联合律中，整盒纵向均值至少 $\epsilon/3$。

给定所删环的历史，加场后剩余的正是升维正场模型。对该模型的每个点有
$$
 \langle X_i^2-Y_i^2\rangle_{v,h}\ge
                                  \langle X_i\rangle_{v,h}^{\,4}.
$$
事实上给定第一平面以外的全部坐标，角变量是非负场 XY。记平面半径为 $r_i$，条件余弦均值为 $b_i$。由[有限 XY 二次幂下界](../embedding/charge-axis.md#整数电荷的二次幂下界)，二倍角余弦均值至少 $b_i^4$。乘 $r_i^2\ge r_i^4$ 再用 Jensen 即得。在历史和点上再用 Jensen，左边的平均至少 $(\epsilon/3)^4$。

按[单点平方后验](infinite.md#一加场再撤场)，上式左边等于 $2n_i^{\rm open}/(N+2v_i+2n'_i)$ 的期望，$n'_i$ 为残图配对数，包含场腿。该比值至多为一。记开链格边总步数为 $L_{\rm op}$，场腿数为 $J$。开配对总数恰为 $L_{\rm op}+J/2$，而 $\mathbb E J\le h V$。故有常数 $\eta>0$，使 $L_{\rm op}\ge\eta V$ 的概率有正下界，同时可限制 $J\le\sqrt h V$。还可限制含指定闭环在内的总副本数 $K\le C V$。确实，加场后未归一化的指定环总权至少为 $Z_0 H_n(0,\delta)$，其中 $Z_0$ 是零场配分。舍去指定条件，按 $K/V$ 乘权并以 $e^K$ 估计尾部，改变边强和场只付固定体积指数，故由 (6) 可取 $C$ 足够大。

所以在普通加场图上，带一条长度至少 $\delta V$ 的指定闭环、另有总长度至少 $\eta V$ 的开链、满足上述两个截断的配置，按指定闭环长度除以 $V$ 加权后的总权至少为
$$
                       Z_0\exp[-V I(\delta)-o(V)].                       \tag{7}
$$

## 四　将稀少端点全部连入指定闭环

把 (7) 中的图变成零场图，保留全部普通边副本，将所有开链并入同一指定环。下面说明代价是 $e^{o(V)}$，这里不能只用每次改动花 $O(\log V)$，因为 $h$ 可能趋零很慢。

在指定环拆一个配对。将其留下的段以及所有开链视为以端点位置为顶点的抽象边，允许零步自环。用格树覆盖这些端点。可用 $o(V)$ 条边，且上界对截断内的图一致。具体地取整数 $R\to\infty$ 充分慢，使 $R\le n/2$ 且 $R(\sqrt h+1/V)\to0$。将环面分成边长介于 $R$ 与 $2R$ 的盒子，连接所有盒角点和盒内端点，边数至多 $C(V/R^2+R(J+2))$，再取生成树。将树边各添一或两枚新副本，沿树从叶到根选奇偶，使每个点总度数为偶，根自动满足。对所得连通偶图取 Euler 回路，按回路顺序拼接，去掉零步段和全部场腿。若树只有一个点可直接串接。所有新增格边在各自边上取末尾标号。新环长度至少 $(\delta+\eta)V$。

给出权与重数估计。所有受影响的点共 $q=o(V)$ 个，树的格点度数至多六，故每点新增半边至多十二。设原来第 $i$ 点有 $l_i$ 枚场腿。每点配对数的变化为新增格边半边数减去 $l_i$ 再除以二，故每点分母的可能增加只来自常数次新增访问。边阶乘的可能增加也只来自每边至多两个新增副本。故这些因子给原权除以新权的上界为
$$
 \exp\left[C\sum_{i\ {\rm 受影响}}\log(2+n_i)\right]
       \le \exp\left[Cq\log(2+C'V/q)\right]=e^{o(V)},
$$
$n_i$ 计原图配对。边强幂另付 $e^{o(V)}$，闭环数不变。场因子保留 $h^J/\prod_i l_i!\le 1/\prod_i l_i!$。原指定权 $\ell_L/V$ 有界，新环指定权至少 $\delta+\eta$。

反向记录新增边的多重集、拆开的原配对、各点场腿数及原来与场腿相接的旧格边半边集合。前三项中新增边与场腿数是总量 $o(V)$ 的整数表，拆点与所拆的两枚半边只需多项式选择。旧半边集合是从 $O(V)$ 个标号中选 $o(V)$ 个。总计 $e^{o(V)}$ 种选择，由二项式上界即得。其它原格边半边之间的配对保持不动。在点 $i$ 若要接回 $b_i$ 枚已指定旧半边，余下场腿彼此配对，有至多
$$
              \frac{l_i!}{2^{(l_i-b_i)/2}((l_i-b_i)/2)!}\le l_i!
$$
种方式，恰被场阶乘吸收。原指定环由拆点的配对识别。选择树与回路可事先固定规则，无需恢复选择过程。

于是 (7) 至多为 $e^{o(V)}Z_0 H_n(0,\delta+\eta)$，与 (6) 的严格代价差矛盾。这完成了 (1) 和 (2)。

## 五　温度方向

在正场和零场分别比较同一闭环门槛 $\delta$ 的温度亏损。令 $I_n^h(a,b;\delta)$ 为[分拆式 (13)](partition.md)的积分在场 $h$ 下的版本，仍只标记闭环。与零场作差得到
$$
 \lim_n\frac{I_n^h(a,b;\delta)-I_n^0(a,b;\delta)}{hV}
          =(m_b-M_{\delta,b})-(m_a-M_{\delta,a}).
$$
特别在 $d_a>\delta$ 而 $d_b=0$ 时，冷端必须完全失去热端的正场压低效应。这个公式给出了两份亏损的差，尚缺对温度变化本身的单侧控制。
