# 均匀叶窗和可比弱端也会破坏逐终点的平方根界

**有限图反例。** 零场铁磁 XY，固定有界度、同一边强 $J$、初始半径均一、均匀终窗。使用[树上的普通桥时间](branch.md)证明。这里只考察任意图的推广，树不具备三维半盒的空间几何。

## 所检验的形式

采用[逐终点的记号](chain.md)，给定非负窗 $w,F$、$n$ 个终点各自的确定时刻 $t_i$，$G_t$ 是在这些时刻之前实际删圈后的随机磁二点。$F_i>0$ 的位置记
$$
   P_i=G_0(i,F),\qquad W=G_0(w,F),\qquad \nu_i=F_i G_0(w,i)/W,
                \qquad \rho_i=G_{t_i}(i,F)/P_i .
$$
置
$$
   U=\sum_i F_i\mathbb E G_{t_i}(w,i)/W,\qquad
   Q=\sum_{ij}\nu_i\frac{F_j\mathbb E G_{\max(t_i,t_j)}(i,j)}{P_i}.
$$
[共同时刻](../slow/domination.md#同一份端窗)给 $U^2\le2Q$。但在真实删圈链上，一般不能对逐终点的时刻有
$$
     U \le C[\log(2+n)]^C
             \left(\sqrt Q+\sqrt{\sum_i\nu_i\mathbb E\rho_i^2}\right).   \tag{1}
$$
把第二个根号换成 $\sum_i\nu_i\mathbb E\rho_i$ 时当然也不成立。以下所有 $P_i$ 相等，所有 $G_0(w,i)$ 也相等。删圈依次施加确定剂量，时刻不依赖轨迹。

## 模型

取固定整数 $b\ge2$ 及深度 $d$ 的完全 $b$ 叉树，记根为 $o$。在深度 $d-1$ 的每个点指定一个孩子记作预删叶，其余叶为终点，$F$ 是终点集的指标，$w$ 是根上的单位点源。于是 $n=(b-1)b^{d-1}$。先对全部预删叶施加同一剂量 $M$。再按任意顺序扫过每个终点，在 $i$ 的时刻 $t_i$ 先读出磁核，再在 $i$ 施加剂量 $M$。先固定 $d$ 送 $M\to\infty$，不等式若对所有有限剂量成立，就必须通过此极限。下文涉及二次矩时取上极限即可。

沿用[树的记号](branch.md#记号)，令 $\alpha=a_1(J)$，$\beta=a_2(J)$。选 $J$ 使 $b\beta$ 略大于一，详见下文。存在 $J_c>0$ 使 $b\beta=1$，因为 $\beta$ 连续严格增加且两端极限为 $0,1$。对严格增加，可写 $a_k$ 为 $\cos(k\theta)$ 在密度正比于 $e^{J\cos\theta}$ 下的均值，$|\cos\theta|$ 的边缘相对于无场的密度正比于 $\cosh(J|\cos\theta|)$，随 $J$ 有严格增加的似然比。另有 $\alpha^2>\beta$ 于 $J>0$，因为 $I_1^2$ 和 $I_0I_2$ 在 $\lambda^{2m+2}$ 处的系数分别为
$$
  \frac{\binom{2m+2}{m+1}}{m!(m+2)!},\qquad
  \frac{\binom{2m+2}{m+2}}{m!(m+2)!}.
$$
这是对两个级数直接用二项式卷积。因此 $\sigma=\log(b\alpha^2)$ 在 $J_c$ 已严格为正。

## 一枝的存活

从一个给定时间 $s$ 的点出发，在一棵不含主路径的后代树上按核 $D$ 读时间。令 $u_h(s)$ 为第 $h$ 代有某点时间正的概率，$u_0=\mathbf1_{\{s>0\}}$。再令 $\tilde u_h(s)$ 为第 $h$ 代指定叶中有某点时间正的概率，每个父亲指定一个孩子。给定上代后子树相互独立，故
$$
  \mathcal T f=1-(1-D f)^b,\qquad
          u_h=\mathcal T^h u_0,\qquad
          \tilde u_h=\mathcal T^{h-1} D u_0\quad(h\ge1).
$$
在 $b\beta>1$ 时，两列一致收敛到同一个连续正解 $u$，这里正指在 $(0,1]$ 严格正。还有
$$
   m=\|u\|_\infty\longrightarrow0,\qquad
                   u(s)/m\longrightarrow s\quad\text{一致}
                      \qquad(J\downarrow J_c).                      \tag{2}
$$

具体地，$D(s,dt)$ 在 $t>0$ 的密度是 $s\,d_J(s,t)$，$d_J$ 在正紧 $J$ 区间和 $[0,1]^2$ 上连续且有正下界，这从[级数 (3)](branch.md#时间的转移核)可见。因此对 $f(0)=0$，$(Df)(s)/s$ 可连续延至零。$\mathcal T$ 保序，$u_h$ 单调递减。由 $D(t)(s)=\beta s$，在 $b\beta>1$ 时，$s\mapsto c s$ 对充分小的 $c>0$ 满足 $\mathcal T(c s)\ge c s$，也可选 $c\le\beta$ 使 $D u_0\ge c s$。故上下迭代均给非零解。

证明非零解在 $0\le f\le1,\ f(0)=0$ 中唯一。任一这样的解 $f$ 都使 $f(s)/s$ 连续延至零且有正底。若对两解有 $f\ge c g$ 而最大比例 $c<1$，则 $f=\mathcal T f\ge\mathcal T(cg)>c g$ 于正 $s$，因为 $1-(1-x)^b$ 严格凹。严格差有正积分，故 $D(f-cg)(s)/s$ 在零的极限严格正，$[f(s)-c g(s)]/s$ 在零的极限亦严格正。这与最大比例矛盾，互换两解得证。故上下迭代夹住 $\tilde u_h$，单调收敛到连续极限给一致收敛。

当 $b\beta=1$，若有非零解 $f$，则 $f(s)<b D f(s)$ 于 $s>0$。记 $R=\max f(s)/s$，有 $Df(s)\le R\beta s$，所以 $f(s)<R s$ 于 $s>0$。由 $d_J$ 的正下界，在零点也有 $\lim Df(s)/s<R\beta$，与 $R$ 的定义矛盾。由核的连续性，$J\to J_c$ 时任何解列等度连续，其聚点是临界处的解，故 $m\to0$。将方程除以 $m$，有
$$
          u/m=bD(u/m)+O_b(m).
$$
故 $u/m$ 也相对紧。其任一聚点 $f$ 满足 $f(0)=0,\ \|f\|_\infty=1,\ f=bD_{J_c}f$。$f(s)/s$ 是概率核 $b\,t\,d_{J_c}(s,t)dt$ 下连续不变的函数，在最大点取平均知只能是常数。因此 $f(s)=s$，证得 (2)。

## 主路径上的代价

在 $\Pr_k$ 下，沿主路径的 $T$ 是[平稳 Markov 链 (2)](branch.md#时间的转移核)，核为 $P_k$，边缘 $\pi_k$。从根走至一个终点叶，在距离底层为 $h$ 的主路径点，其余 $b-1$ 个孩子的后代避开全部叶的条件概率为
$$
                 m_h(s)=(1-Du_{h-1}(s))^{b-1} .
$$
若只需避开预删叶，当 $h\ge2$ 就用 $\tilde u_{h-1}$ 代 $u_{h-1}$，$h=1$ 时只要求指定的那个孩子时间为零。两种条件概率都有一致正下界，因为 $D(s,\{0\})$ 有正下界。由上一节，两种函数都一致趋于
$$
                          m_\infty(s)=(1-Du(s))^{b-1}.
$$
故这两个事件的积分都可将 $d$ 个因子换成 $m_\infty$，所得比值在固定 $J$ 时为 $e^{o(d)}$，由逐项对数误差的 Cesàro 平均即可。

有 $\gamma_k=\gamma_k(J)>0$ 使
$$
       \mathbb E_{\pi_k,P_k}\prod_{j=1}^d m_\infty(T_j)
                                      =e^{-\gamma_k d+O(1)} .       \tag{3}
$$
确实 $P_k$ 相对于 $\pi_k$ 的密度有正的上下界，故上式左边在 $d+\ell$ 处与 $d,\ell$ 两份的乘积上下可比，取对数得相加误差有界。加减该界分别用次可加及超可加极限即得 (3)。$\gamma_k>0$ 由 $m_\infty<1$ 在正区间上成立且每步有固定概率进入该区间。这项估计也容许链首带任意初值，舍去第一因子后密度已与平稳边缘可比。

由 (2)，置 $\varepsilon=(b-1)\beta m$，有 $m_\infty(s)=1-\varepsilon s+o(\varepsilon)$ 一致。因此
$$
          \gamma_k=\varepsilon\,\frac{k}{k+1}+o(\varepsilon)
                                      \qquad (J\downarrow J_c).     \tag{4}
$$
为核对，固定块长 $l$，从任意初值出发的 $l$ 个因子乘积期望为
$$
        1-\varepsilon[l k/(k+1)+O(1)]+o_l(\varepsilon).
$$
这里 $O(1)$ 与 $l$ 无关，因为 $P_k$ 以统一正比例支配 $\pi_k$，从任意点出发的均值与平稳均值的差按几何级数衰减。按块条件化，取上述期望对所有初值的上下界连乘，由 (3) 可将 $\gamma_k$ 夹在两个界的负对数除以 $l$ 之间。先送 $J\downarrow J_c$，再送 $l\to\infty$，得 (4)。

现在固定 $J$ 使
$$
                   0<\gamma_1<\gamma_2,\qquad 2\gamma_2<\sigma .   \tag{5}
$$
由 (4) 和 $\sigma(J_c)>0$ 可选。

## 单叶与双叶

用[真实删圈 (1)](branch.md#记号)及上述两种限制，所有终点 $i$ 同时满足
$$
   \lim_{M\to\infty}
            \frac{\mathbb E G_{t_i}(o,i)}{G_0(o,i)}
                  = e^{-\gamma_1 d+o(d)} .
$$
因为该时刻的删叶集含预删叶，且包含在除 $i$ 之外的全部叶中。因此 $U$ 取同一量级。

对两枚不同终点叶 $i,j$，设最近共同祖先距离底层为 $l$，两叶间距为 $2l$。在时刻 $t_i$ 只保留预删叶的限制，且只看两条叶臂上距离底层 $1,\ldots,l-1$ 的点所挂的旁支，舍弃共同祖先处及其以上的限制。由同一计算
$$
     \lim_{M\to\infty}\frac{\mathbb E C_{k,t_i}(i,j)}{C_k(i,j)}
                  \le e^{-2\gamma_k l+o(l)}
                                       \quad(k=1,2),                \tag{6}
$$
误差只依赖 $l$。两枚叶的主路径合起来仍是一条平稳链，舍去共同祖先处一个因子只付固定倍数。

还需要 $k=1$ 的二阶矩。给定任一删圈后的半径表，设 $X=G_{t_i}(i,j)/G_0(i,j)$，$Y=C_{2,t_i}(i,j)/C_2(i,j)$，则有仅依赖 $J$ 的常数 $D_0>2$ 使
$$
                         0\le X\le1,\qquad Y\ge X^{D_0}.
$$
事实上对每条边的新强度 $0\le r\le J$，有
$$
            \frac{a_2(r)}{a_2(J)}
                \ge \left(\frac{a_1(r)}{a_1(J)}\right)^{D_0}.
$$
在 $(0,J)$ 取对数作比，零点极限是二，在 $J$ 处由 $a_1'(J)=\operatorname{Var}_J(\cos\theta)>0$ 知极限有限，故存在该常数。按树上角差独立，将此式逐边相乘并加上两个终点的半径因子即可。置 $\theta=1/(D_0-1)$。由 $X^2\le X^{1-\theta}Y^\theta$、Hölder 及 (6)，有
$$
       \limsup_{M\to\infty} \mathbb E X^2\le e^{-2\gamma_*l+o(l)},
               \qquad \gamma_*=(1-\theta)\gamma_1+\theta\gamma_2>\gamma_1 .
                                                                    \tag{7}
$$

## 代回比较

由对称性，每个终点 $i$ 有 $\nu_i=1/n$ 且
$$
                  P_i\asymp \sum_{l=0}^d b^l\alpha^{2l}
                       \asymp e^{\sigma d}.
$$
上界只数同距离的叶，取下界只需看与 $i$ 在根下不同分支的终点。$\rho_i$ 是各 $X$ 按 $F_jG_0(i,j)/P_i$ 的平均。Jensen 及 (7) 给
$$
        \limsup_{M\to\infty}\mathbb E\rho_i^2
               \lesssim e^{-\sigma d}
                   \sum_{l=0}^d e^{(\sigma-2\gamma_*)l+o(l)}
                 = e^{-2\gamma_* d+o(d)}
$$
用到 (5)。同理由 (6)，$\limsup_{M\to\infty}\mathbb E\rho_i\le e^{-2\gamma_1 d+o(d)}$。在 $Q$ 中，两个不同终点在较晚时刻一定已有一个被加势。因为普通桥在真端停留正时间，[删圈极限](branch.md#记号)给出所有异点项为零。对角项至多 $1/P_i$，故 $\limsup_{M\to\infty}Q\lesssim e^{-\sigma d}$。

于是 (1) 的左端为 $e^{-\gamma_1d+o(d)}$，右端至多 $e^{-\gamma_*d+o(d)}$，因为 $\log n\asymp d$。这与 (7) 矛盾。本反例不涉及只有 $\sqrt{\sum_i\nu_i\mathbb E\rho_i}$ 的较弱上界。
