# 同一转折列上的大份额子集

**研究稿，待复核。** 用[转折列修正](cost.md)的三维临界自由 XY、W 和全部记号。给出一种只要求控制少量余点的版本。它允许 $D_R=X_R^2/R^3$ 最终增长快于所有固定对数幂，也允许早先一个峰值承担大部分平方泡图。

令 $\mathcal R$ 为[下降纪录](weight.md)。只要求
$$
  \limsup_{l\to\infty}\#\{i\le l:\ i\in\mathcal R,\quad
                              D_{2^i}\ge D_{2^l}/4\}=\infty .       \tag{1}
$$
尤其，只要 $\liminf_R\log X_R/\log R\le3/2$，在 W 下 (1) 自动成立，见末节。这里没有要求普通二点有统一下增长。

## 结论

有一列二进 $R\to\infty$ 满足
$$
     \limsup S_{2R}/S_R\le\sqrt8,\qquad
     \liminf S_{4R}/S_{2R}\ge\sqrt8,\qquad
                  D_R/\mathcal B_R\longrightarrow0 .
$$
对每个固定深长方体 $K_0$，在同一列上写 $A=F\cap RK_0$，可按原触面点集取 $A^\circ\subset A$，有
$$
 \boxed{\qquad
     \limsup_{\rm box}\mathbb E \#(A\setminus A^\circ)=o(X_R),
        \qquad
     A_R\limsup_{\rm box}\mathbb E C_+(A^\circ)=o(1).
 \qquad}                                                          \tag{2}
$$
$\# A$ 的期望在取盒上、下极限时均与 $X_R$ 可比（假定长方体有内部），由下文的外端比较及[触面概率 (5)](../../sector/residue/fold-moment.md)得到。因而第一项确实覆盖期望个数中趋于一的比例。与[典型单迹](../occupation/typical.md)不同，不要求 $\max_{s\le R}D_s=o(\mathcal B_R)$，这里只求容量的归一化上界，不给双份重叠的精确量级。

## 将给定指标移到转折点

沿 (1) 中计数 $H$ 趋于无穷的指标 $l$，令 $\epsilon=H^{-1/2}$，置
$$
            b_i=\log_2(S_{2^i}/2^{3i/2}),\qquad
            a_i=\sqrt{D_{2^i}}=X_{2^i}/2^{3i/2}.
$$
$S_r\asymp X_r$，所以 $|b_i-\log_2 a_i|\le C$，相邻 $b_i$ 的差有界。取 $j=l$ 起步。若 $b_j-b_{j-1}>\epsilon$，向左走到此式首次不成立。一定能停，且至多舍去 $O(1/\epsilon)$ 个 (1) 中的指标。事实上所舍去的这些 $i$ 都有 $b_i\ge b_l-C'$，而左移每步都使 $b$ 减少超过 $\epsilon$。因此不能一直走到零。若初始即 $b_j-b_{j-1}\le\epsilon$，则只要 $b_{j+1}-b_j<-\epsilon$ 就向右走。此过程也必须停止，否则将给所有充分大的半径以 $X_r\lesssim_\epsilon r^{3/2-\epsilon}$，违反[临界反射下界](../../os/reflection.md)。

两种情形都得到 $b_j\le b_l$，$b_j-b_{j-1}\le\epsilon$，$b_{j+1}-b_j\ge-\epsilon$。取 $L=j-1,\ R=2^L$，则
$$
           S_{2R}/S_R\le\sqrt8\,2^\epsilon,\qquad
           S_{4R}/S_{2R}\ge\sqrt8\,2^{-\epsilon},\qquad
           D_R\lesssim D_{2^l}.                                    \tag{3}
$$
在 (1) 中未被舍去且不超过 $L$ 的指标中，去掉最小和最大的各 $\lfloor H/4\rfloor$ 个，留下集合 $I$，记 $m=\# I$。则 $m\to\infty$，且
$$
               D_{2^i}\gtrsim D_R\quad(i\in I),\qquad
               \min I\to\infty,\qquad 2^{\max I}/R\to0.
$$
这些纪录中的每一个在互不相交的一范数壳 $2^{i-1}<|x|_1\le 2^i$ 上有 $\sum G(x)^2\gtrsim D_{2^i}$，故 $\mathcal B_R\gtrsim m D_R$。

由 (3)，$g(R)\gtrsim A_R$。事实上 $S_{4R}-S_{2R}\gtrsim X_R$，内盒 $Q_{\delta R}$ 的贡献至多 $C\delta^2 X_R$。余下按轴值上界及高斯权求和，得 $g(\lfloor\delta R\rfloor)\gtrsim A_R$，再按轴向对数凸性外推。这同样给 $g(2x_1)\gtrsim A_{x_1}$ 对 $x\in RK_0$ 一致成立。

## 按实际点数取子集

固定 $x\in RK_0$，距边界大于 $4\cdot 2^{\max I}$。把根移到 $x$，对 $I$ 上均匀权使用[不分离的权重列 (8)](trial.md)。得到在按 $\Lambda_x$ 偏置的根律下，以趋于一的概率，至少有 $\xi m/2$ 个 $i\in I$ 在距根 $[2^{i-1},3\cdot 2^i]$ 的环带给根迹至少 $\theta X_{2^i}$ 的份额，结论对这些位置一致。每点总份额至多一，且 $g(32\cdot2^i)\gtrsim A_{2^i}$。定义
$$
        U(x)=\sum_{i\in I}g(32\cdot 2^i)
                           \#(A\cap(x+Q_{3\cdot 2^i})),\qquad
        A^\circ=\{x\in A:U(x)\ge c_0 m D_R\}.
$$
选固定 $c_0$ 充分小，则根律下 $U(x)<c_0 m D_R$ 的概率趋零。由[根处去偏](../../large-charge/rootisolation.md)的二阶矩估计，真空中 $x\in A\setminus A^\circ$ 的概率上极限是 $o(A_R)$。边界带相对体积为 $O(2^{-c m})$，直接用触面概率上界。求和即得 (2) 第一式。

取 $A^\circ$ 的正均衡测度 $\lambda$，总质量 $C_+(A^\circ)$。与[按最大成功段收费](../hole/layer.md#各处只付最大的成功段)相同，对每个 $y\in A$，
$$
 \sum_x\lambda_x\sum_{\substack{i\in I\\3\cdot 2^i\ge |x-y|}}
                        g(32\cdot 2^i)
                \le C\sum_x\lambda_x g(6|x-y|)\le C .
$$
第一步由下降纪录的轴值比较及滑动估计对所有较大的指标求和。第二步比较 $y$ 的最近正支撑点，均衡势在那里等于一。因而
$$
          c_0 m D_R C_+(A^\circ)\le\sum_x\lambda_x U(x)\le C\# A .
$$
用 $\mathbb E\# A\lesssim X_R$ 给出 (2) 第二式，上界为 $O(1/m)$。

若 $A_R C_+(A)$ 仍以固定正概率离开零，则 $A\setminus A^\circ$ 也须如此。确实正容量次可加，由任一概率按两部分拆开、舍弃非负交叉能量再对质量比例取极小即得。这正是 (2) 留下的限制，单凭其第一式不能清掉所有余点。

## 若可用的旧纪录总数有界

反设 (1) 不成立。取固定整数 $M$，使每个 $l$ 以前（含 $l$）满足 $a_i\ge a_l/2$ 的下降纪录数都至多为 $M$。下降纪录无穷，由[剩余权 (1)](weight.md)即得。依次列作 $s_1<s_2<\cdots$。记
$$
               v_k=\log_2 a_{s_k}.
$$
对 $k\ge M+1$ 令 $P_k$ 为 $v_1,\dots,v_k$ 中最大的 $M+1$ 个值之和，$z_k$ 为这些值中最小的一个，重合照计。对 $s_k<l\le s_{k+1}$，必有
$$
   \log_2 a_l>z_k+1,\qquad
   P_{k+1}-P_k=v_{k+1}-z_k>1.                                     \tag{4}
$$
否则至少 $M+1$ 个早期下降纪录满足所说的二分之一门槛。

对相邻两个下降纪录间的所有 $s_k\le l\le s_{k+1}$，有
$$
             a_l\le C\big(2^{-(l-s_k)/5}a_{s_k}
                             +2^{-(s_{k+1}-l)/5}a_{s_{k+1}}\big).   \tag{5}
$$
确实，按[下降纪录的定义](weight.md)，从 $s_k$ 起，未到下一次轴纪录前，$h_l=2^{3l/2}g(2^l)$ 至多为 $2^{-(l-s_k)}h_{s_k}$。若又到达轴纪录，则直至 $s_{k+1}$ 每一步都是轴纪录且 $h$ 至少按 $2^{1/5}$ 放大，因为期间没有下降纪录。对 $h$ 已得 (5) 型上界。再用 $a_l\lesssim\sum_{u\le l}2^{-3(l-u)/2}h_u$，其中 $u<s_k$ 的部分由 $h_u\le 2^{s_k-u}h_{s_k}$ 控制。两项分别按几何和求和即得 (5)。

因此对 $k\ge M+2$，由 (4)、(5)，
$$
 \begin{aligned}
 s_{k+1}-s_k
   &\le C\big(1+(v_k-z_k)_++(v_{k+1}-z_k)_+\big)\\
   &\le C'\big(P_k-P_{k-1}+P_{k+1}-P_k\big).
 \end{aligned}
$$
第一行因为每个内点都要在至少一个端点的指数衰减项仍大于 $c 2^{z_k}$ 的范围内。第二行用 $z_k\ge z_{k-1}$ 及 (4)。求和得
$$
              s_k\le C_M+C' P_k
                 \le C_M+C'(M+1)\max_{i\le s_k}\log_2 a_i .
$$

这个估计对上指数已有严格增益。要得到下指数，反设沿某列 $l\to\infty$ 有 $\log_2 a_l\le o(l)$。在 $i\le l$ 中去掉至多 $M$ 个下降纪录以后，余下每个下降纪录都满足 $a_i<a_l/2$。我们证明
$$
              \max_{0\le i\le l}\log_2 a_i=o(l).                  \tag{6}
$$
固定任意 $0<\delta<1/4$，取 $J=\lfloor\delta l\rfloor$，从 $J$ 到 $l$ 重复[剩余权中的对数振幅估计 (8)](weight.md#剩余权过小时全段的对数振幅)。给出参数核对。对任意位于该段的 $2^{i/4}a_i$ 上纪录 $n$，从第一枚不早于 $J$ 的这类纪录出发，其指标为 $O(J)$。取固定步长上限至少 $2/\delta$，故总步数至多 $2J+2$，每个短步只付绝对因子。长步左端在 $J$ 或去掉的 $M$ 枚下降纪录的 $K_0$ 邻域内的总数至多 $O_M(1)$，总共付 $o(J)$ 对数代价。其余每个长步左端的 $K_0$ 邻域中有未去掉的下降纪录，见该文 (4)，这里 $K_0$ 固定且步长上限也取到至少 $K_0$。于是长步两个端点的 $a$ 值至多为 $C a_l\le2^J$。这正是该文 (7) 在其证明中所需的唯一用途。若其中一个端点的卷积权大，可在最后一个这样的端点用该文 (5) 从 $2^{-3J}$ 重新起算。因而按该文余下论证，$\max_{i\le l}\log_2 a_i\le C J$，常数不依赖 $\delta$，起始尺度可依赖。先固定 $\delta$ 再让它趋零，证得 (6)。

由[折叠下界的局部形式 (3)](weight.md)，(6) 给出 $|\log_2 h_i|=o(l)$ 对 $0\le i\le l$ 一致成立。故 $[l/2,l]$ 内必有下降纪录。事实上到 $3l/4$ 前 $2^i h_i$ 必再创新高，此后若不出现下降纪录，$h_i$ 每步增加至少 $2^{1/5}$ 倍，不可能保持该上界。取 $s_k$ 为该段的一枚下降纪录，对此前 $P_k$ 的求和式立即与 (6) 矛盾。故若 (1) 失败，必有 $\liminf_R\log X_R/\log R>3/2$。一般整数半径与二进半径的等价由固定倍率比较得到。
