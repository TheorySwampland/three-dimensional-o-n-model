# 正场横向核的双场比较与降低逆温度

在三维最近邻 $XY$ 模型中，令 $X_i=\cos\theta_i$、$Y_i=\sin\theta_i$。有限自由盒 $\Lambda$ 上取指数权

$$
 \beta\sum_{\langle i,j\rangle\subset\Lambda}s_i\cdot s_j+
 h\sum_{i\in\Lambda} X_i .
$$

无限体积量均取自由盒穷竭。记

$$
 K_{\beta,h}(0,x)=\langle Y_0Y_x\rangle_{\beta,h},
 \quad M_\beta(h)=\langle X_0\rangle_{\beta,h},
 \quad P_\beta(h)=\int_0^h M_\beta(t)\,dt .
$$

$P_\beta$ 是相对零场的每点增压。有限盒磁化按 Ginibre 不等式随盒增大，深内点在中心小盒与全空间读数之间，故按场强积分得此压强公式。$K$ 的极限可由 $2Y_0Y_x=\cos(\theta_0-\theta_x)-\cos(\theta_0+\theta_x)$ 的两项分别取极限得到。下文给出从[标记开路展开](../lee/screen.md)出发的加强。

## 结论

固定 $0<\beta_-\le\beta_+<\infty$。存在只依赖这两个数的 $c>0$，使得对 $\beta\in[\beta_-,\beta_+]$、$0\le a\le b\le1$，置

$$
 \delta=P_\beta(b)-P_\beta(a),\qquad
 d=c\delta,\qquad \beta'=\beta e^{-d},
$$

有逐点不等式

$$
 \boxed{\displaystyle
 K_{\beta,b}(0,x)\le e^{-d(1+|x|_1)} K_{\beta',a}(0,x) .}
 \tag{1}
$$

特别地，取横向质量

$$
 m_T(\beta,h)=\sup\left(\{0\}\cup
 \left\{s>0:\sum_{x\in\mathbb Z^3}e^{s|x_1|} K_{\beta,h}(0,x)<\infty\right\}\right),
$$

则

$$
 m_T(\beta,b)\ge m_T(\beta',a)+d .
 \tag{2}
$$

若保持 $\beta$ 不变，也有 $m_T(\beta,b)\ge m_T(\beta,a)+d$，见下文的直接比较。这里不需要假设有场横向核对 $\beta$ 单调。

## 有限盒标记与增场

先固定自由盒 $\Lambda\ni0,x$。记有限盒配分函数为 $Z(\beta,t)$，把每条键强改为 $\beta p_i p_j$、每点场强改为 $t p_i$ 的配分函数记为 $Z_p(\beta,t)$，其中 $0\le p_i\le1$。对盒内有向最近邻游走 $\gamma:0\to x$，用 $L$ 表示步数，$k_i$ 表示顶点序列中 $i$ 出现的次数，包含首尾，令 $S=|\{i:k_i>0\}|$。零长路只记一次访问。由[实场下的开路公式](../lee/screen.md)，有限盒横向核是所有这些路的权之和，其中

$$
 w_{\beta,t}(\gamma)=\frac{\beta^L}{2^{L+1}}
 \int\frac{Z_p(\beta,t)}{Z(\beta,t)}\prod_i d\lambda_{k_i}(p_i^2),
 \qquad
 d\lambda_k(u)=\frac{(1-u)^{k-1}}{(k-1)!}\,du\quad(0\le u\le1,\ k\ge1),
 \qquad \lambda_0=\delta_1 .
 \tag{3}
$$

特别地 $\lambda_k([0,1])=1/k!$，且 $Z_p/Z\le1$。式 (3) 的因子可由圆自旋偶矩配对看出。标记连接两个 $Y$ 外腿的开路后，每点剩下 $m$ 对半边，其局部权比为 $2^{-k}m!/(m+k)!=2^{-k}\int u^m d\lambda_k(u)$。每条余半边得 $p_i=\sqrt u$，场半边也同样削弱。

记 $m_i(t)=\langle X_i\rangle_{\Lambda,\beta,t}$，$m_i^p(t)$ 为削弱图中同一单位自旋分量的均值。有限图 Ginibre 比较给 $0\le m_i^p(t)\le m_i(t)$，由此

$$
 \frac{Z_p(\beta,b)/Z(\beta,b)}{Z_p(\beta,a)/Z(\beta,a)}
 =\exp\!\left[-\int_a^b\sum_i(m_i(t)-p_i m_i^p(t))\,dt\right]
 \le \exp\!\left[-\sum_i(1-p_i)\int_a^b m_i(t)\,dt\right].
 \tag{4}
$$

这也证明了 $w_{\beta,b}\le w_{\beta,a}$。给定 $\gamma$，按 (3) 在 $a$ 场下归一化标记律。对任一已访问点，给定其他全部标记后，仍有

$$
 \mathbb P(p_i^2\le1/2\mid (p_j)_{j\ne i},\gamma)
 \ge \tfrac12 e^{-(6\beta_++1)}=:\eta.
$$

事实上归一化 $\lambda_{k_i}$ 对该事件给质量 $1-2^{-k_i}\ge1/2$，而单独改变 $p_i$ 时指数权的变化量至多 $6\beta_++1$。因此对任意点集 $D\subset\Lambda$，若每个 $i\in D$ 都有 $\int_a^b m_i(t)\,dt\ge\delta/2$，则

$$
 w_{\beta,b}(\gamma)
 \le e^{-c_1\delta\,|D\cap\operatorname{range}\gamma|}
 w_{\beta,a}(\gamma).
 \tag{5}
$$

确实，(4) 中每个相应因子条件均值至多 $1-\eta(1-e^{-(1-1/\sqrt2)\delta/2})\le e^{-c_1\delta}$，这里 $0\le\delta\le1$。逐点积分即可，未使用独立性。

## 步数与访问点数

下设 $\delta>0$，否则 (1) 直接由 (4) 得到。固定 $H>|x|_1$，取 $D=[-H,H]^3\cap\mathbb Z^3$。先使 $\Lambda$ 充分大，按自由盒极限与有界收敛，(5) 的前提对整个 $D$ 成立。所有走出 $D$ 的路至少访问 $H$ 个不同的内点，故在 $b$ 场下的权之和至多 $e^{-c_1\delta H}$，因为 $a$ 场下的总权至多一。所有留在 $D$ 的路都有 $S\ge r:=1+|x|_1$。若在此直接用 (5) 后先送 $\Lambda$ 再送 $H$ 趋于无穷，便得到

$$
 K_{\beta,b}(0,x)\le e^{-c_1\delta r} K_{\beta,a}(0,x).
 \tag{6}
$$

为同时改变温度，需要控制重访。固定一个大常数 $A$，后面说明选择。对每条游走，由 (3) 和 Ginibre 点积单调性有

$$
 w_{\beta',a}(\gamma)\ge e^{-dL}w_{\beta,a}(\gamma).
 \tag{7}
$$

这是因为 $\partial_\beta\log(Z_p/Z)$ 等于每条边的 $p_ip_j\langle s_i\cdot s_j\rangle_p-\langle s_i\cdot s_j\rangle$ 之和，逐边非正。取 $c\le\min(1,c_1/(4A))$。对留在 $D$ 且满足 $L+1\le AS$ 的路，(5) 的因子至多 $e^{-4d(L+1)}$，由 (7) 得

$$
 w_{\beta,b}(\gamma)\le e^{-2dr} w_{\beta',a}(\gamma).
 \tag{8}
$$

对 $L+1>AS$ 的路，用 (4)、(7) 及 $1-e^{-v}\le v$ 得

$$
 w_{\beta,b}(\gamma)
 \le e^{-2dr}w_{\beta',a}(\gamma)+3d(L+1)w_{\beta,a}(\gamma).
 \tag{9}
$$

后一项可以求和。由多项式系数界和 $m!\ge(m/e)^m$ 有

$$
 \prod_i\frac1{k_i!}\le\frac{S^{L+1}}{(L+1)!}
 \le\left(\frac{eS}{L+1}\right)^{L+1}.
$$

每个长度至多 $6^L$ 条路，(3) 因此给

$$
 3\sum_{\gamma:L+1>AS}(L+1)w_{\beta,a}(\gamma)
 \le \frac32\sum_{L\ge r-1}(L+1)(3\beta_+)^L(e/A)^{L+1}
 \le e^{-C_A r},
 \tag{10}
$$

其中 $A$ 足够大时可令 $C_A\to\infty$。这一步对任意有限盒一致。

另一方面，只取 $D$ 内的一条最短路。它的 $r$ 个访问点各出现一次，故全部标记测度的总质量为一。改变这些点的标记至多改变 $6r$ 条键及 $r$ 个场，且 $\beta'\ge\beta_-/e$。于是

$$
 K_{\Lambda,\beta',a}(0,x)\ge
 \frac{(\beta_-/e)^{r-1}}{2^r}e^{-(6\beta_++1)r}\ge e^{-C_0r}
 \tag{11}
$$

可用与 $A,c$ 无关的 $C_0$。先令 $C_A\ge C_0+2$，再按 (8) 前的限制选取 $c$。因 $d\le1$，(9) 的误差和至多

$$
 d e^{-C_A r}
 \le (e^{-dr}-e^{-2dr})K_{\Lambda,\beta',a}(0,x),
$$

最后一步使用 $e^{dr}-1\ge dr$ 和 (11)。综合 (8)–(11)，补回走出 $D$ 的路，得

$$
 K_{\Lambda,\beta,b}(0,x)\le
 e^{-dr}K_{\Lambda,\beta',a}(0,x)+e^{-c_1\delta H}.
$$

固定 $\beta,a,b,x,H$ 先取自由盒极限，再取 $H\to\infty$，即得 (1)。证明没有交换无穷路和与热力学极限，也不要求远离边界的深度对 $a,b$ 一致。

## 临界应用与距离目标的差距

由 (1) 对任意 $0\le s<m_T(\beta',a)+d$，在左侧乘 $e^{s|x_1|}$ 后可求和。若 $s<d$，直接用右侧核至多一及三维指数衰减；若 $s\ge d$，使用质量定义即可。故 (2) 成立，(6) 同理。取 $\beta=\beta_\chi$、$a=0$、$b=h>0$，得

$$
 m_T(\beta_\chi,h)\ge
 m_{\rm ax}\!\left(\beta_\chi e^{-cP_{\beta_\chi}(h)}\right)+cP_{\beta_\chi}(h).
 \tag{12}
$$

这里 $m_{\rm ax}(\beta')=\inf_{j\ge1}-j^{-1}\log G_{\beta'}(je_1)$，$G$ 为零场点积。零场 $K=G/2$，而 $\beta'<\beta_\chi$ 时的[轴向比较及谱矩](../infrared/scale.md)给 $G_{\beta'}(x)\le G_{\beta'}(|x|_\infty e_1)\le e^{-m_{\rm ax}(\beta')|x|_\infty}$，反向只取轴上的点并用谱矩对数凸性，故 $m_T(\beta',0)=m_{\rm ax}(\beta')$。

临界性在这里有两处作用。任意正 $h$ 都使 (12) 右端的零场逆温度处于磁化率有限区。另由[磁化率发散时的正场下界](../lee/transverse.md)，$M_{\beta_\chi}(t)\gtrsim t^{1/3}$，所以仅保留末项已有 $m_T(\beta_\chi,h)\gtrsim h^{4/3}$，加强了[固定场衰减估计](../lee/screen.md)中直接逐点使用的 $h^2$ 尺度。由 $M_\beta(t)/t$ 递减还知 $hM_\beta(h)/2\le P_\beta(h)\le hM_\beta(h)$。距离同页足以证明三次压强上界的 $m_T\gtrsim P_\beta(h)^{1/3}$ 仍有缺口，(12) 未给出该结论。
