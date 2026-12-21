# 下降纪录稀少时的剩余权

**研究稿，待复核。** 采用[纪录缺口](jump.md)的三维临界 XY、W 和全部记号。该页所称的纪录，下文记作 $\mathcal I$，即 $2^{i/4}a_i$ 创历史最高。另取[真实根占量试验](../hole/scale.md)所用的下降纪录
$$
      \mathcal R=\left\{i:\ 2^i h_i\ge 2^u h_u\ (0\le u\le i),\quad
                               h_{i+1}\le 2^{i_*}h_i\right\},
                          \qquad i_*=1/5.
$$
这里 $a_i=2^{-3i/2}X_{2^i}$，$h_i=2^{3i/2}g(2^i)$，故 $i_*$ 给出的就是 $g(2^{i+1})\le 2^{-13/10}g(2^i)$。只在这一页的证明中，将满足首个条件的指标称为轴纪录。

## 结论

存在与 $m$ 无关的正整数 $C_*$，使下述估计成立。固定正整数 $m,\ell$，取 $C_m=C_* m$，令整数 $J\to\infty$。取 $I=\mathcal R\cap[J,C_m J]$，再取[加强的折叠下界](../../xy-threshold/mirror.md)中趋于无穷的量
$$
        Z_J=\inf_{i\ge J} 2^i g(2^i)\sum_{t=1}^{2^i} t g(t)
                             \longrightarrow \infty .
$$
任去掉至多 $m-1$ 个指标的半径 $\ell-1$ 邻域。剩下的下降纪录总权满足
$$
 \boxed{\qquad
  V_J=\min_{\substack{T\subset I\\ \#T\le m-1}}
      \sum_{\substack{i\in I\\ |i-t|\ge\ell\ \forall t\in T}} a_i^2
  \ \ge\ c_m J\left(Z_J+\min_{J\le u\le C_m J} a_u^2\right) .
 \qquad}                                                           \tag{1}
$$
常数可依模型，起始尺度还可依赖 $\ell$。没有对 $a_i$ 或 $Y_{2^i}$ 的增长率另作假设。

## 两种纪录的缺口

由[行列式推论 (1)](../../large-charge/conedrop.md)与[折叠下界 (11)](../../sector/fold.md)，固定一个 $1/6<\sigma<1/5$，有
$$
                 c 2^{-\sigma i}\le h_i\le C a_i\le C'2^{\sigma i}.   \tag{2}
$$
确实上界给 $g(l)\lesssim l^{-3/2+\sigma}$，所以 $1+\sum_{l\le t}l g(l)\lesssim t^{1/2+\sigma}$，折叠式给相反下界。还将用到比 (2) 更局部的一条估计。对 $i\le N$，
$$
         h_i\ge c\left(\max_{0\le u\le N}a_u\right)^{-1}.            \tag{3}
$$
同一折叠式中 $1+\sum_{l\le 2^i}l g(l)\lesssim 2^{i/2}\max_{u\le N}a_u$，且 $X_{4\cdot 2^i}\lesssim 2^{3i/2}\max_{u\le N}a_u$，即得。

任一 $i\in\mathcal I$ 都有 $h_i\gtrsim a_i$，由[纪录位置比较 (3)](../../large-charge/recordjump.md)。对 $u\le i$，$h_u\le C a_u\le C2^{(i-u)/4}a_i$，故在 $[i-K_0,i]$ 内必有轴纪录，其中 $K_0$ 是固定整数。若 $[i-K_0,i+K_0]$ 中无下降纪录，那么从该轴纪录起直到 $i+K_0$ 每一步都使 $h$ 放大超过 $2^{1/5}$，且每一步仍是轴纪录。于是 $2^{(i+K_0)/4}a_{i+K_0}>2^{i/4}a_i$，只要初始时把 $K_0$ 选得充分大。因而对相邻的 $i<j$ 属于 $\mathcal I$，
$$
             j-i>K_0
       \quad\Longrightarrow\quad
             \mathcal R\cap[i-K_0,i+K_0]\ne\varnothing.              \tag{4}
$$
证明只用到两种纪录各自的定义。

## 从缺口端点附近的荷二权重新起算

沿用[长步估计](jump.md)的末纪录 $n$、$D=2^n$、$p_i$ 及卷积权 $W_i$。存在固定 $W_*<\infty$，使在 $J\le i\le n\le C_m J$、$i\in\mathcal I$ 时
$$
          W_i>W_*,\quad a_i\le 2^J
          \quad\Longrightarrow\quad p_i\ge 2^{-3J} .               \tag{5}
$$
这里先固定 $m,C_m$，再让 $J$ 充分大。事实上
$$
                 W_i\le C\sum_{k\ge0}2^{-\eta|i-k|/2}w_k .
$$
将 $V^2$ 的最大值放大成和，再对两个几何权卷积即可。由 W，$w_k\le 2^{o(k)}$，于是对任一固定 $\epsilon>0$，$|k-i|\ge\epsilon J$ 的贡献趋零，对上述 $i$ 一致。先对 $k\le2 C_m J$ 用该次幂界，再以指数衰减处理余尾即可。因此取 $W_*$ 足够大，总能找到
$$
                         |k-i|=o(J),\qquad w_k\ge1 .                \tag{6}
$$
可取满足 $w_k\ge1$ 的最近指标。

令 $e=\min(i,k-2)$，$r=2^e$。对每个 $z\in S_r$ 有 $|z|_1\le2^k$，所以 $K(z)\ge k(2^k)=2^{-3k}w_k$，右边的 $k(\cdot)$ 是轴向荷二函数。由 $X_r\le X_{2^i}$，
$$
                 G(z)\le C A_r\le 2^{J+o(J)} 2^{-3e/2}.
$$
对任意 $y\in\mathcal Y$，[同号三角式](../../large-charge/collisionlimit.md)给出
$$
                  D^y_{0z}\ge \frac{K(z)}{2G(z)}
                          \ge 2^{-J-o(J)}2^{-3e/2}.
$$
若 $e=i$ 已得 (5)。否则对任何 $v\in S_{2^i}$，[锥中行列式 (4)](../../large-charge/conedrop.md)给 $D^y_{zv}\ge c2^{e-i} A_{2^i}$。该证明只要求较大半径为普通纪录。$z$ 所在锥只用到其几何位置。对 $S_r$ 的列和仍由 Wick 给出 $\sum_{z\in S_r}D^y_{zu}\le C X_r$，$u\in S_r$。因此[窗口二访 (9)](jump.md)给
$$
                  D^y_{0v}\ge 2^{-2J-o(J)} A_{2^i}.
$$
除以 $G(v)\le C A_{2^i}$ 即得 (5)。

## 剩余权过小时全段的对数振幅

取实现 $V_J$ 的 $T$。以下只须考虑
$$
                       V_J\le J\left(Z_J+\min_{J\le i\le C_m J} a_i^2\right).         \tag{7}
$$
我们证明
$$
             2^{-K_1 J}\le h_i\le 2^{K_1 J}
                   \quad (J\le i\le C_m J) ,                       \tag{8}
$$
其中 $K_1$ 不依赖 $m$，也不依赖 $C_m$ 的选法。

先固定任意末纪录 $n\in\mathcal I\cap[J,C_m J]$。由 (2)，首个不小于 $J$ 的 $\mathcal I$ 纪录 $i_1$ 至多为 $C J$。确实至 $J$ 的纪录高度至多 $C2^{(1/4+\sigma)J}$，到 $C'J$ 已至少为 $c2^{(1/4-\sigma)C'J}$。从一个充分大的固定首纪录直接传至 $i_1$，由[行列式步 (2)](jump.md)有 $p_{i_1}\ge 2^{-C J}$。

取固定大整数 $M\ge \max(K_0,C_m)$。从 $i_1$ 起，若前方 $M$ 个指标内有不超过 $n$ 的新纪录，移到其中最远者，称短步。否则移至下一个纪录，称长步。直到到达 $n$。相邻两步总长度大于 $M$，故总步数至多 $2 C_m J/M+2$。短步用[固定跨度 (2)](jump.md)，代价是一个与 $M$ 无关的因子及减项 $C B_D$。长步 $i\to j$ 用[缺口估计 (3)](jump.md)，每步因子至少 $2^{-C(R_i+R_j)}$。区分三种情况。

* 若 $i<J+K_0$，或 $i$ 距 $T$ 中某点不超过 $K_0+\ell$，其步数至多 $O_{m,\ell}(1)$。由 $R_i,R_j=o(J)$，这些步总共只付 $o(J)$ 的对数代价。
* 其它长步中，若 $W_i,W_j\le W_*$，只付一个固定因子。
* 余下的长步，由 (4) 有一个距 $i$ 至多 $K_0$ 的下降纪录未被去掉。由固定倍率比较和 (7)，$a_i\le C\sqrt J\,(a_J+\sqrt{Z_J})$。在 $Z_J$ 中直接取 $i=J$，由 (2) 可知 $Z_J\le C2^{2\sigma J}$。又 $j-1$ 还未超过 $i$ 的纪录高度，所以 $a_j\le C a_i$，包括 $j=i+1$。由 (2) 这两项都至多为 $2^J$。因此 $W_i,W_j$ 中超过 $W_*$ 的那个端点满足 (5)。

若第三类出现，取时间上最后一个满足上述条件的端点，从 (5) 开始后续传递。若在左端重新开始，该步再付 $o(J)$ 的对数代价。其后只余前两类长步和短步。若从未出现第三类，就从 $i_1$ 开始。每个传递因子可减小至多为 $1/2$，使全部减项之和至多为 $2C B_D$。总步数至多 $2J+2$，故合并 $p_n\le C B_D$ 得
$$
                    B_D\ge 2^{-K_2 J}.
$$
$K_2$ 可独立于 $m,C_m,\ell$ 选取。另一方面 $B_D=2^{9/2}\sqrt{w_{n-3}}/a_n$，$w_{n-3}\le 2^{o(J)}$，故对全部这些 $n$ 有 $a_n\le 2^{(K_2+1)J}$。其余 $i\le C_m J$ 若自身非纪录，则 $a_i$ 不超过此前最近的纪录值。在 $J$ 以前直接用 (2)，包括整段内没有 $\mathcal I$ 纪录的情形。最后用 (3) 即得 (8)。

## 去掉少数邻域

仍在 (7) 的情形。由 (8) 及 $h_u\le C2^{\sigma J}$ 对 $u<J$，有一个与 $m,C_m$ 无关的整数 $K_3$，使 $[J,C_m J]$ 内的每个长度 $K_3 J$ 的子段都含下降纪录。确实，一段从 $u$ 起时，此前 $2^i h_i$ 的最大值至多是 $2^{u+K_1 J}$，至多走 $(2K_1+2)J$ 步便出现轴纪录。若其后没有下降纪录，$h$ 每步放大超过 $2^{1/5}$，再走 $(10K_1+2)J$ 步即违反 (8)。

任两个下降纪录 $k<l$ 之间有
$$
                 \sum_{i=k}^l a_i^2
                      \le C\sum_{i\in\mathcal R\cap[k,l]}a_i^2.     \tag{9}
$$
先看轴值。非轴纪录 $u$ 的 $h_u$ 至多是其前一个轴纪录 $v$ 的 $2^{v-u} h_v$。这些平方按 $v$ 分组可以求和。在轴纪录中，凡未下降者归入其后的首个下降纪录，此前每步 $h$ 至少按 $2^{1/5}$ 放大，平方仍可求和。两次归组都在 $[k,l]$ 内。再由
$$
                      a_i\le C\sum_{u\le i}2^{-3(i-u)/2}h_u
$$
及 $h_u\le 2^{k-u}h_k$ 对 $u<k$，可见 $u<k$ 的部分至多为 $C2^{-3(i-k)/2}h_k$。在段内的部分用几何卷积，证得 (9)。

现在固定 $C_*$，足够容下 $m$ 个互距至少 $J$、长度 $4K_3 J$ 的区间，例如 $C_*=4K_3+4$ 即可。在 (8) 的情形，任去掉 $m-1$ 个邻域，必有一个区间完整保留，因为 $\ell$ 固定而 $J$ 趋于无穷。取其首尾各 $K_3 J$ 长的子段中的下降纪录 $k,l$，由 (9) 得剩余权至少为 $cJ\min_{J\le i\le C_m J}a_i^2$。还须保留 $Z_J$。将 $K_3$ 预先取到大于 $8K_1+10$，则 $l-k\ge2K_3J$。对 $k+K_3J\le i\le l$，
$$
       Z_J\le C h_i\sum_{v\le i}2^{-(i-v)/2}h_v .
$$
右端 $v<k$ 的部分由 (2)、(8) 至多为 $C 2^{2K_1 J-K_3J/2}$。其余部分对 $i$ 求和，用 $2h_i h_v\le h_i^2+h_v^2$ 及几何级数，得
$$
                 J Z_J\le C\sum_{i=k}^l h_i^2+o(1)
                              \le C'\sum_{i\in\mathcal R\cap[k,l]}a_i^2+o(1).
$$
合并两个下界，再用 (7) 失败时的直接下界即得 (1)。

本页把[纪录稀疏障碍 (2)](../hole/profile.md)所用的四倍指标段扩大到与试验次数成正比的指标段。使用 (1) 还须让一次试验的失败率小于该放大倍数的任意指定负幂。
