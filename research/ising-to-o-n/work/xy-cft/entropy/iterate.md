# 逐片补棱后反向密度具有全部对数矩

在[六面插值](log.md)的条件下，$D$ 是边长介于 $cn,Cn$ 的格点长方体，$p$ 为三维临界 XY 的全格自由边缘，$q$ 为 $D$ 的自由边缘。读数可用距壁至少 $cn$ 的全部原格点。假设[标准柱曲率](../../os/vector/twist.md)一致有界，取 $0<\epsilon<1/2$ 如[小接线严格幂](../smoothing/pin.md)，写
$$
                    b=1+2\epsilon,\qquad
                    \alpha=\frac{b-1}{4b} .
$$
则对 $0\le f\le1$ 有
$$
      \boxed{\qquad
                 q(f)\le C_1
                  \exp\{-c_1[\log(1/p(f))]^{\alpha/2}\}.
             \qquad}                                                 \tag{1}
$$
在任意固定物理几何、给定连续读数的共同弱极限中，指数可取 $\alpha$。特别在原格上，$u=dq/dp$ 有
$$
        \int u\exp\{c_2[\log(e+u)]^{\alpha/2}\}\,dp\le C_2 .         \tag{2}
$$
因此包括反向相对熵在内的全部固定阶对数矩都一致有界。两律允许共同私有通道。这里没有得到 $u$ 的大于一次的矩。论证的关键是让补棱成本乘上同一事件在另一只自由盒中的概率，再在固定物理余量内嵌套许多只盒。

## 给一小片补边误差保留稀有事件

以下先在有限零场图 $G$ 上计算。取 $D'$ 严格包含所读内域 $X$，保留 $D'$ 内全部边，记 $J$ 为跨其边界的全部键。允许 $G$ 在 $D'$ 外另有删弱边。取任意支在 $D'$ 外的有限键集 $K$。以 $b_K,b_J$ 表相对 $G$ 归一的删边因子，记 $q'$ 为 $D'$ 的自由内域边缘。设 $S$ 是 $D'$ 外的点集，将 $K$ 与 $X,J$ 分隔，且不碰 $K,J$ 端点。假设
$$
 \begin{aligned}
         P^G_{X,S}&\le M\,P^{G\setminus J}_{X,S},\\
          E_G[b_K\mid S]&\ge e^{-\eta},\qquad
          P^{G\setminus J}_{\partial J}\le e^\eta P^{G\setminus(J\cup K)}_{\partial J}.
 \end{aligned}                                                       \tag{3}
$$
这里 $\partial J$ 表 $J$ 的全部端点。若 $0\le\eta\le1$，$f$ 只读 $X$，则
$$
    \boxed{\quad
      |E_{G\setminus K} f-E_G f|
                             \le C M \eta\,q'(f).
       \quad}                                                       \tag{4}
$$
确实令 $v(S)=E_G[b_K\mid S]$。在 $G\setminus J$ 中，给定 $S$ 后 $K$ 端变量的条件分布不变，故
$$
     E_{G\setminus J}v=E_G[b_J b_K]
                        \le e^\eta .
$$
末步是[两道删边配分比](../smoothing/pair.md#反向比较的方向)。具体地，将其写成在 $G\setminus J$ 与 $G\setminus(J\cup K)$ 中，**加回** $J$ 的正因子的期望比，再用 (3) 的最后一式。

由 $v\ge e^{-\eta}$ 得 $E_{G\setminus J}|v-1|\le e^\eta+1-2e^{-\eta}\le C\eta$。$X$ 和 $K$ 给定 $S$ 后独立，所以
$$
 \begin{aligned}
     |E_{G\setminus K} f-E_G f|
        &\le E_G[f |v-1|]\\
        &\le M E_{G\setminus J}[f |v-1|]
          = M q'(f)\,E_{G\setminus J}|v-1|.
 \end{aligned}
$$
最后一步由于 $X,S$ 在 $G\setminus J$ 中独立。此证明不需要对 $X$ 的最坏给定角型作反向比较。

## 一条棱只付片数

设 $D'$ 由原盒 $D_0$ 六面各向内移动 $g$ 格得到，$1\ll g\le c' n$，$X$ 到 $D'$ 的壁仍至少 $c'n$。在全格按[三个方向的面片](log.md#三个方向依次消去)删去穿过 $D_0$ 的六面键，但留下宽度 $m=\lceil \delta n\rceil$ 的棱边带。取 $m\ll g$。记这时的图为 $G_0$。余下应删的键可分为 $O(n/g)$ 组，每组 $K$ 在一条长不超过 $g/100$、宽 $O(m)$ 的带内。逐组删去，以下的 $G$ 为当前图。

每次以半径约 $g/8$ 的整格立方表包住该组，令它为 $S$。它与 $J$ 和 $K$ 均有 $\gtrsim g$ 的距离，且在 $D'$ 外。比较 $P^G_{X,S}$ 与再删 $J$ 后的同一边缘时，由[任意记录删边式 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)，用 $X,S$ 对 $\partial J$ 的扭转。把 $X$ 按尺度 $c'n$ 分片，把 $S$ 按尺度 $g$ 分片，各只需有界片数。由[接线分片与补边](../../lee/series.md#串联与分片)，$M\le C$ 一致，**没有按 $g$ 分割 $J$ 的整个表面**。

将 $K$ 再分成 $O(g/m)$ 个直径 $O(m)$ 的小片。无论在 $G$ 还是已去掉 $J$ 的图中，逐片作[小洞的平方比较](../stress/hole.md#回到删边)，对 $S$ 或 $\partial J$ 的边缘都只付
$$
                   \eta\le C(g/m)(m/g)^b=C(m/g)^{b-1}.
$$
因为这两种读数都在每小片的 $\gtrsim g$ 外部，子图仍可补边。这就验证 (3) 所用比较。由 (4)，每组的误差均乘同一个 $q'(f)$。全部棱边补齐后 $D_0$ 已独立，故
$$
        q_{D_0}(f)\le E_{G_0}f
                       + C(n/g)(m/g)^{b-1} q_{D'}(f).               \tag{5}
$$
以上各步可先在任意充分大的有限自由图上算，再沿自由穷竭过极限。

## 连续嵌套

设 $H=\min(n,\log(1/p(f)))$ 足够大，取
$$
      \delta=D_1 H^{-1/4},\qquad
      N=\lfloor c_4 H^\alpha\rfloor,\qquad
      g=\lfloor c_5 n/N\rfloor .
$$
$c_5$ 足够小，可从 $D$ 起连续 $N$ 次内缩 $g$ 格，每只盒的边长与 $X$ 的余量都仍有固定下界乘 $n$。$m/g\lesssim\delta N\to0$，且 $g,m$ 都足够大。对于每只盒，先按同样的 $\delta$ 作六面删除。由[插值和迂回 (6)](log.md#三个方向依次消去)，所得 $G_0$ 满足
$$
         E_{G_0} f
           \le C\exp(C\delta^{-2}-c_6\delta^2 H)
           \le C\exp(-c_7 H^{1/2}) .
$$
最后先取 $D_1$ 充分大。此处每次都从**同一全格律**出发，不在上一次的自由盒内作解析传播。另一方面，(5) 中系数至多
$$
                C N^b\delta^{b-1}\le C c_4^b D_1^{b-1}
                                              \le\tfrac12
$$
只须再取 $c_4$ 充分小。连续 $N$ 次用 (5)，末项用一，即得
$$
           q(f)\le C e^{-c_7H^{1/2}}+2^{-N}
                         \le C'e^{-c_8 H^\alpha}.                   \tag{6}
$$
若 $\log(1/p(f))\le C_9 n^2$，$H$ 至少为该对数的平方根乘正常数。否则用穿壁有限能量 $q(f)\le e^{C_9 n^2/2}p(f)$，常数 $C_9$ 可取充分大。得 (1)。令 $f=\mathbf1_{\{u>e^t\}}$，利用 $p(f)\le e^{-t}$ 并积分尾得 (2)。固定极限读数时，先对连续 $f$ 用 (6)，再逼近事件得更大的指数 $\alpha$。
