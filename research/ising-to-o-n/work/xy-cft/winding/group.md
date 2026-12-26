# 任意同号内团的真实反射范数与磁窗

**条件推导，待复核。** 用[任意固定真荷](crown.md)的三维最近邻临界自由 XY 及同样的条件。即非零全格距磁场极限，另加[自由环的正场压强检验](replace.md#结论)，或改加标准柱曲率有界及[整格正场压强检验](pressure.md)。无须共形。

$P=x_1+\cdots+x_k$ 是任意 $k$ 枚正腿，$x_i\in Q_{R/4}$。允许重合、任意嵌套的相对尺度、任意随 $R$ 变化的几何。记 $a_R=\sqrt{G(Re_1)}$，$E_R=Q_{2R}\setminus Q_{\lfloor R/2\rfloor}$，$\vartheta$ 为关于第一坐标 $2R$ 的整格反射。写
$$
       m_P=C_{\partial Q_R}(P),\qquad
       F_P=\frac1{(R^3 a_R)^k}
                     \sum_{y_1,\ldots,y_k\in E_R}
                               C\left(P-\sum_j y_j\right).
$$
则有
$$
       \boxed{\qquad
          \|z^P\|_\vartheta:=\sqrt{C(P-\vartheta P)}
                    \ \le\ m_P\ \le\ C_k F_P .
              \qquad}                                              \tag{1}
$$

式 (1) 只需正场压强检验本身。给定 $\partial Q_R$ 及镜像盒界后，两座内盒条件独立，$z^P$ 的条件均值模至多为 $m_P$，由[任意角度与全正比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)。这给首步。对 $\partial Q_R$ 用[多片递归 (2)](crown.md#从一座硬盒到同一外壳上的多座硬盒)，只取该式的第一步。其证明只要求 $k$ 枚同号明腿均不在待处理盒的十倍空间内。所有这些空间都留在 $E_R$ 中，故对任意给定的 $P$ 都成立。这就给出第二步。

## 任意固定分离模板

还有反方向及分离点形式。令
$$
      M_P(r)= C_{\partial Q_{\lfloor rR\rfloor}}(P),\quad
      A_P(Y)=C(P-y_1-\cdots-y_k),\quad
      v_P=a_R^{-k} A_P(Y_*).
$$
这里 $r$ 为无量纲半径，$Y_*$ 取第一坐标都大于 $4R$ 的任一固定分离模板。以下固定 $1/4<\rho<L<\infty$，$1/R\le\delta\le1$，$Y$ 中各点的最大范数在 $[\rho R,LR]$ 内，且两两距离至少 $\delta R$。则存在 $D_k<\infty$ 使
$$
 \boxed{\begin{aligned}
      \|z^P\|_\vartheta&\asymp m_P\asymp F_P\asymp v_P ,\\
      M_P(r)&\asymp v_P &&(1/4< r\le 2\text{ 固定}),\\
           c\,\delta^{D_k}v_P
       &\le a_R^{-k} A_P(Y)\le C\,\delta^{-D_k}v_P .
 \end{aligned}}                                                     \tag{2}
$$
常数可依赖 $k,\rho,L,r$ 及模板。可把 $\rho$ 略微减小处理取整。指数只须有限，允许依赖 $k$。$P$ 内部所有几何可同时变化。以下按 $k$ 归纳，对所有固定正间隙同时作命题。$k=1$ 直接由二点位置比较、[一荷全正边界](crown.md)及包含关系得到。

### 将有间隙的平均移到确定位置

设已对 $k-1$ 得到 (2)。在 $P$ 取一根 $p$，其余为 $P'$。给出 $k-1$ 枚负腿 $V$ 及一枚额外负腿 $y$。它们满足所述宏观范围及 $\delta R$ 互离。临时位置 $z$ 可在同一环内距 $V$ 保持同样间隙的任意子集 $E$ 上求和。允许 $y$ 与 $E$ 相交。采用[移动普通腿](../pole/signal.md#平均移到确定位置)的背景
$$
               B=P'-V,\qquad K(u,v)=C(B+u-v)/C(B).
$$
这里 $V$ 也表示所列腿之和。对 $u,v\in E\cup\{y\}$ 有
$$
       K(u,v)\le G(u,v)+C\delta^{-D}g_R,\qquad
                   K(u,v)\ge c\delta^D g_R,                        \tag{3}
$$
$D$ 在证明中可依次增大。确实新增正腿 $u$ 在实际配对中接到 $v$ 或某个 $z'\in V$。先抽这条路，后者的代价除以分母后至多
$$
           G(u,z')\,\frac{C(P'-V+z'-v)}{C(P'-V)}
                   \lesssim\delta^{-D} g_R
$$
由 $k-1$ 的第三行及 $G(u,z')\lesssim\delta^{-2}g_R$。下界用[乘积下界](../../infrared/charged.md#证明)
$K(u,v)K(v,u)\ge G(u,v)^2$ 和 $G(u,v)\gtrsim g_R$。

对 $p\to y$ 的[背景开迹](../../switch/background.md#定理)，用 $1/K(z,y)$ 对访问点计权。由[加权二访式 (4)](quorum.md#用一访和二访消去局部权)及 (3)，将 $\sum_{t\in E}K(z,t)$ 上盖为 $C\delta^{-D} R^3g_R$，得
$$
       R^{-3}\sum_{z\in E} A_P(V+z)
                        \le C\delta^{-D} A_P(V+y).                 \tag{4}
$$
按固定位置先在自由盒使用开迹，再送穷竭即可。任取另一张目标表 $Y'$，满足同样的间隙，宏观半径范围可放大固定倍。于是
$$
      \frac1{R^{3k}}\sum_{\substack{Y\text{ 在上述环内}\\
                                     \text{两两距至少 }\delta R}}
                       A_P(Y)
                       \le C\delta^{-D} A_P(Y').                   \tag{5}
$$
确实先选 $k$ 座固定宽度的临时小盒，与原环和目标表及其余临时盒都有固定正间隙。依次用 (4) 将每个被平均的位置移到一座临时盒内的点，再对那里的点取均匀概率。每次只需保留其余尚在原环的点之间的间隙。再由临时盒逐一移到指定目标位置。固定正间隙若小于 $\delta$，在 (4) 中改用二者较小值，不改变最终的幂次。

### 一层上允许碰撞的费用

给定 $1/4<r\le2$，令 $l$ 在 $[(1/4+(r-1/4)/2)R,rR]$ 内。取小整数长度 $s$，$1\le s\le c_rR$。把半径 $l$ 的壳分成至多 $C(R/s)^3$ 片，各片直径至多 $\eta s$。用 (1) 的多片合并方法，每轮留下至多 $k$ 片，其后全部软支撑都在
$$
                  E(l,s)=\{y:\ l-s\le |y|_\infty\le l+s\},
$$
只需 $s\ge s_0(k)$，$\eta$ 充分小固定。每项软场剂量至多按 $1/(s^3 a_s)$ 及[缩盒级数](replace.md#可缩小的待处理盒)支付。用 $a_s\ge a_R$，考虑初选片数后，
$$
        M_P(l/R)
          \le C(R/s)^{6k}(R^3a_R)^{-k}
                       \sum_{Y\in E(l,s)^k} A_P(Y).                \tag{6}
$$
约定半径取整，初始小片的十倍空间可以限制在壳厚 $s/2$ 内。

右侧的和中互相分离的部分用 (5)，目标表为 $Y_*$。若有两个位置相隔小于 $\delta R$，则
$$
    (R^3a_R)^{-k}\!\!\sum_{\substack{Y\in E(l,s)^k\\
                       \exists i\ne j:\ |y_i-y_j|_\infty<\delta R}}
                        A_P(Y)
              \le C\delta\, M_P((l-2s)/R).                         \tag{7}
$$
事实上先固定这两个标签，把第一点放入边长 $\lceil\delta R\rceil$ 的某个网格盒，另一点落在同一盒的固定倍扩张，至多 $C\delta^{-3}$ 种选择。各点求和仍限于 $E(l,s)$，因此在半径 $l-2s$ 的整层条件化后只须将 $z^P$ 换成模至多 $M_P((l-2s)/R)$ 的读数。外部各窗用原零场高矩的 Hölder。按复 Wick 及行和，小窗 $\sum z_y/(R^3a_R)$ 的任意固定阶范数至多 $C\delta^3 a_{\lceil\delta R\rceil}/a_R\lesssim\delta^2$，其余窗为 $O(1)$。乘上覆盖数并对标签对求和得 (7)。

这里特意保留较小半径的 $M_P$，因同号内团可以依赖尺度，此时还没有它的倍增估计。

### 一列同心壳

从 $l_0=\lfloor rR\rfloor$ 出发，每次取
$$
          s_j=\lfloor c_r 2^{-j}R\rfloor,\qquad
          l_{j+1}=l_j-2s_j,\qquad
          \delta_j=\delta_0 2^{-(6k+2)j}.
$$
使 $c_r$ 足够小，则所有半径都在 (6) 允许的范围，环内位置距 $Q_{R/4}$ 也有固定正比例间隙。只要 $s_j\ge s_0(k)$ 且 $\delta_j R\ge1$，合用 (5)–(7)，选择 $\delta_0>0$ 固定充分小，得某个 $B<\infty$ 使
$$
              M_P(l_j/R)\le C 2^{Bj} v_P+
                         2^{-1-2j} M_P(l_{j+1}/R).                 \tag{8}
$$
可取到 $J\ge c_k\log R$ 步。各主项的系数和有界，末项至多为 $2^{-J^2}$。而 $v_P\ge c R^{-B_k}$ 对某个有限 $B_k$ 成立。把 $P-Y_*$ 拆成 $k$ 个偶极，每个矩至少为 $c g_R$，再用
$C(U+V)\ge C(U)^2 C(V)^2$
逐个加偶极即可。此式由[二表乘积下界](../../infrared/charged.md#证明)及 $C(U-V)\le1$。故 $M_P(r)\lesssim v_P$。

给定 $\vartheta$ 的相同反射面，$Y_*$ 在远侧。反射 Cauchy 与普通 Wick 直接给 $v_P\lesssim\|z^P\|_\vartheta$。若 $r\le2$，在 $\partial Q_{\lfloor rR\rfloor}$ 上条件化，再给模板每点取半径小固定倍 $R$ 的不交内盒，同时条件化，得 $v_P\lesssim M_P(r)$，用[一荷边界](crown.md)。即使 $r=2$ 也可使所有模板小盒与第一座盒分离。对 $F_P$ 在半径 $R/3$ 的壳条件化，外部普通窗用 Wick 上盖，得 $F_P\lesssim M_P(1/3)$。结合 (1) 得 (2) 前两行。

最后对第三行，同样将 $P$ 围在半径严格介于 $1/4$ 和 $\min(\rho,2)$ 的固定倍 $R$ 盒内，每个外端分别取半径 $c_\rho\delta R$ 的盒。这些盒可互离。由一荷边界 $m_1(\lfloor c_\rho\delta R\rfloor)\lesssim_\rho\delta^{-1}a_R$ 得上界，半径过小时直接用一。下界从 $F_P\gtrsim v_P$ 开始。用 (7) 的同一覆盖论证在 $E_R$ 中删去任一对相距小于 $\delta_* R$ 的部分，至多付 $C\delta_* M_P(1/3)$。取 $\delta_*>0$ 充分小固定，余下的平均仍支配 $v_P$。在 (5) 取分离度 $\min(\delta,\delta_*)$，目标为待估的 $Y$，即得下界。这完成归纳。
