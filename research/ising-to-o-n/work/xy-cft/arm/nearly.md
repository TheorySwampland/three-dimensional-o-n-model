# 正场换端剂量的二次对数上界

**原格推导，待复核。** 三维自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限](../normalization.md)与[标准柱曲率界](../../os/vector/twist.md#把三维环带压到一个标准柱体)。记号同[中间正场](annular.md)，$a_s^2=g_s$ 为全格零场一色轴值，$H_s=1/(s^3a_s)$。取
$$
 J=R/s,\qquad w=H_s\mathbf1_{Q_{6R}\setminus Q_{2R}},\qquad
 \operatorname{supp} u\subset Q_R,\qquad
 \operatorname{supp} v\subset Q_{8R-1}^c ,
 \qquad h=u+v+w .
$$
$u,v$ 为任意非负场，允许硬端，原图在 $Q_{8R}$ 内完整。对每个固定 $\alpha>2/(3-\Delta)$ 有
$$
 \boxed{\qquad
    T=K_h(u,v)\le C_\alpha
              \exp\left[-c_\alpha\frac{J}{(\log(2+s))^\alpha}\right].
       \qquad}                                                       \tag{1}
$$
因而[单轴正场检验](../erasure/positive.md#余图)对每个 $\delta>0$ 都可取剂量
$$
                   L(R)=(\log(2+R))^{2+\delta}.                     \tag{2}
$$
齐次横向质量相应有 $s\,m_T(H_s)\ge c_\alpha(\log(2+s))^{-\alpha}$。以下先证明
$$
   s\to\infty,\qquad J\asymp(\log(2+s))^\alpha
                \quad\Longrightarrow\quad T\to0                     \tag{3}
$$
对所有端场和外部删边统一成立。以 $X$ 为纵色，$Y$ 为横色。

## 厚带及损失

若 (3) 不成立，取 $T\ge c_*>0$ 的列。场先取有限。用 $\mu=\mu_{uv,h}$ 表示从 $u$ 到 $v$ 的实色横向路径测度，$p$ 是沿整条路径抽取的余振幅。选取 $\asymp J$ 条互不相交的厚带
$$
  A_j=\{i: \big||i|_\infty-r_j\big|\le2s\},\qquad 3R\le r_j\le5R ,
$$
其中心半径间隔至少 $6s$。令 $w_j=w\mathbf1_{A_j}$，$b_j=h-w_j$，
$$
       L_j(p)=\log\frac{Z_1(h)Z_p(b_j)}{Z_1(b_j)Z_p(h)}.
$$
$Z$ 含实际振幅的键和外场，由[全部前段 (1)、(2)](../smoothing/tip.md#一段可使用的场和后续终点)，
$$
     L_j\ge0,\qquad \sum_j\int L_j(p)\,d\mu\le C .                   \tag{4}
$$
对 $A_j$ 内任意集合 $E$，$|E|\le C_0s^3$，有
$$
       H_s^2\sum_{x,y\in E}
                  [\,G_1(x,y)-G_p(x,y)-C_1g_s\,]_+
                         \le C_{C_0} L_j(p)                         \tag{5}
$$
只要求 $E$ 在 $A_j$ 中央半幅内。$G$ 是相应有限图撤去全部场后的横色核。这里把[厚环内的小表证明](../smoothing/tip.md#厚环内的任意小表)的误差留在**每一对点**上。具体地，在 $b_j$ 背景对 $E$ 补上 $H_s$，增压损失至多 $L_j$，未削弱图的该次增压有常数上界。后者由 $m_h(i)\le C a_s$ 于中央带成立，可先在一点周围的 $s$ 级小盒外全正钉扎，再用一臂及盒内线性响应。增压转成指数差后，每个整荷项的差都非负。各二次异号项的点积差还至少为
$$
      2[\,G_1(x,y)-G_p(x,y)-\tfrac12 m_{p,b_j}(x)m_{p,b_j}(y)\,]_+ ,
$$
因 Ginibre、纵向截断核不超过横向核及撤场上界。两处磁化不超过上述 $C a_s$，故可在求和以前取正部。所有比较逐份 $p$ 成立，$E$ 可在看完路径后取。

## 在一条路旁分窗

取固定充分小的 $\epsilon>0$，$d=\lfloor\epsilon s\rfloor$，再取 $0<\eta<1/2$，$t=\lfloor d J^{-\eta}\rfloor$，$K=d/t\asymp J^\eta$。在路径首次达到第 $j$ 条带中间半径处取点 $z$，此后直到离开 $Q_d(z)$ 的一段给出某坐标上连续 $d$ 层的投影。按固定的 $t$ 倍间隔分组，取 $n\asymp K$ 组连续 $t$ 层，每组有一段路径留在常数倍 $t$ 的小盒中并给出其中连续 $t$ 层的投影。具体地，在每组的第一层选一点，以它作中心，沿路直到首次离这个点距离 $t$，改用这一段达到距离 $t$ 的坐标即可。选择起点时保留其后有距离 $t$ 的余量。各中心在原指定投影上仍每 $t$ 层至多一枚。应用[分窗比较](array.md#一组局部窗)时每个小盒可任选自己的跨越坐标。

以 $f_i$ 表各小盒中心处边长 $t$ 的均匀概率，$L=n^{-1}\sum_i f_i$。令 $F$ 是离 $z$ 距离 $5d$ 的另一座边长 $d$ 的立方体均匀概率，故 $F$ 到各个增大的 $D_i$ 距离至少 $d$，此处 $K\to\infty$。这些窗都在中央半幅内。$F_x\le Cd^{-3}$，$L_y\le C K^2 d^{-3}$。以两份支撑的并作 $E$，(5) 给
$$
  K_{p,w}(F,L)
       \ge c_2 g_d-C_2g_s-C_3\epsilon^{-6} K^2 g_s L_j(p) .         \tag{6}
$$
确实原图 $G_1(F,L)\ge c_2 g_d$ 由[试探桥留在局部盒](vicinity.md#格点试探桥)与分离二点下界；取 $\epsilon$ 小时这些盒可全保留。最后从 $G_p$ 到 $K_{p,w}$ 损失至多两处磁化的乘积的一半，由 $m_{p,w}\le m_h$ 计入第二项。三常数可独立于 $\epsilon$。
先取 $\epsilon$ 固定充分小，再取 $\kappa>0$ 充分小，使 $L_j(p)\le\kappa K^{-2}$ 时 (6) 至少为 $c_2g_d/2$。这些带称为合格。由 (4)，
$$
     \int\#\{\text{合格带}\}\,d\mu\ge cJ T-C_\kappa K^2\ge c' J .
                                                                    \tag{7}
$$
末步用 $T\ge c_*$ 和 $2\eta<1$。在每个合格带按[分窗接触 (1)](array.md#一组局部窗)，普通余图中相应 $F$ 下的接触质量至少为
$$
      c_\delta a_d\min\{1,K^{1-\Delta-\delta}/(\log(2+t))^{1+\delta}\}.
                                                                    \tag{8}
$$
其中小盒作用的外场最多 $H_s\le C H_t$。根与目标相距至少 $d$，目标只取各增大盒中的路径点和外邻点。

## 回到正交取样

沿用[正交端取样](../smoothing/orthogonal.md)，外场为 $X_w+Y_{u+v}$，$N$ 为两端间实际配对路径条数，$S_*$ 为通到共同端号的横簇上 $w$ 加权的横色绝对值和。给每条路径分别计一份的强度测度 $\nu$ 满足 $\mu\le\nu\le C\mu$。在该标记条件下可补一张 $p$ 振幅、仅有 $X_w$ 的普通余图。余图接到路径的簇都在原来的共同端号簇内。若只接到外邻点，从根只沿路径点以外的开边选择一个可达外邻点，再用[最后一条边的补开](../smoothing/touch.md#给定一条已抽路径后的接通)。所选邻点至路径边还未读，邻点和相邻路径点的单位横振幅同时超过 $1/2$ 有统一条件概率；实际余振幅过小处由[额外补开](tunnel.md#余图到原图的独立补开)处理。这里都在中央带，原始格边完整而且普通纵场有界。故 (8) 只损常数。由 $H_s d^3a_d\asymp_\epsilon 1$、各合格带互离及 (7)，有
$$
 E_\perp[N S_*]\ge c_{\delta,\epsilon}
       J\min\{1,K^{1-\Delta-\delta}/(\log(2+t))^{1+\delta}\}.
$$
另一方面[正交表的矩 (2)、(3)](../smoothing/graded.md#正交场中固定号簇的高矩)给 $E_\perp N^2\le CT\le C$ 及 $E_\perp S_*^3\le\exp(C\sqrt{\log(2+J)})$，从而左端为 $J^{o(1)}$ 的上界。取 $\eta$ 充分接近 $1/2$，再取 $\delta$ 足够小，使
$$
                  \alpha[1+\eta(1-\Delta-\delta)]>1+\delta .
$$
右端至少有 $J$ 的一个正幂，矛盾，证得 (3)。

## 给定带外的指数尾

在两固定横色端间的同号图中，异号与同号的配分比恰是 $E_\perp(-1)^N$。因此两组各自合并为一枚自由号时连通率至多 $2E_\perp N\le C T$。用 (3) 取边长参数 $\lceil s(\log(2+s))^\alpha\rceil$，足够大的 $s$ 上即可将上述概率压到任意预设小常数。对有界 $s$ 可由[单对数长度](annular.md)选择固定倍数。按[小盒链](annular.md#放在一串小盒中)得 (1) 及质量下界。相同论证在两端先剪成自由环时也适用，所有局部盒都留在完整环段，端部只用补边后的曲率上界。最后对任一固定门槛，取 $s=\lfloor cR/(\log(2+R))^\alpha\rfloor$，$c>0$ 充分小，用[混合压强上盖](../risk/background.md)即可。把 $\alpha$ 取到充分接近 $2/(3-\Delta)$，由正则变化 $H_s/H_R\le C_\xi(\log(2+R))^{\alpha(3-\Delta+\xi)}$，取 $\xi$ 足够小即为 (2)。
