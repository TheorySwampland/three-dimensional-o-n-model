# 一端附近任一批环带的实际占用有指数集中

**研究推导，待复核。** 使用[给定切口的比较](convex.md)的三维牛顿平台、W 及可积纪录。下面的估计适用于格距极限中真实占用的每一份聚点。常数只依赖 $N,\alpha$，按该页允许的维数，有固定实纵场时也与磁源的强度及形状无关。没有要求二荷余核消失。

## 结论

取 $m<d$，因此零场允许 $1\le m\le N-1$，有一根纵轴时允许 $1\le m\le N-2$。按实际时间先后取 $m-1$ 枚切口，在[给定位置](convex.md#给定位置)的条件概率下，取任意一段。记作从 $x$ 到 $y$，实际占用为 $L$，也可反读。令
$$
  r_j=r_1 4^{1-j},\quad 0<r_1\le |x-y|/8,\quad
  u_j(z)=r_j^{-2}\psi_j((z-x)/r_j)\qquad(1\le j\le n),
$$
其中 $\psi_j$ 是支于 $1<|z|<2$ 的任意实光滑函数，$|\psi_j|\le1$。置
$$
    b_j=\frac{\alpha}{G(x-y)}
            \int G(x-z)u_j(z)G(z-y)\,dz,\qquad
                    Z_j=L(u_j)-b_j .
$$
$b_j$ 是参考段均值，也是真实段均值。存在 $C,c>0$，使任意实 $a_j$ 有
$$
 \boxed{\quad
       \mathbb E\left[\exp\!\left(\sum_j a_j Z_j\right)
                               \ \middle|\ \mathbf x\right]
                   \le e^{C\sum_j a_j^2}
                      \qquad\big(\max_j|a_j|\le c\big).
       \quad}                                                        \tag{1}
$$
允许任意多环带，位置表和环带可一起选择，条件式在共同满测位置集上成立。这里的 $Z_j$ 没有假设独立。特别在 $N=3$ 零场时，按实际时刻取一点后，它前后的两段各自都成立；没有先把这点当作已经给定的确定时刻。

由正负参数分别优化，对任意不全零实数 $b'_j$ 及 $s>0$，
$$
   \Pr\left\{\left|\sum_j b'_j Z_j\right|\ge s
                            \ \middle|\ \mathbf x\right\}
     \le 2\exp\left[-c_1\min\left\{
                 \frac{s^2}{\sum_j |b'_j|^2},
                 \frac{s}{\max_j|b'_j|}\right\}\right].             \tag{2}
$$
只取单一终端的有场比较涵盖原有的[单侧终端](../scalar/cone.md)，将多尺度低尾从倒尺度数提高到指数阶。

## 只需参考段的估计

写 $u=\sum a_j u_j$。在所读段的轴上放 $u$，未用的一根横轴上放 $-u$。用[凸序 (3)](convex.md#给定位置)及右端的独立性，(1) 左端至多为
$$
              \mathbb E e^{D(A)}
                       \cdot\mathbb E e^{B(u)-\sum_j a_j b_j} ,
$$
$B$ 是参考段。第一项至多 $\exp(C\sum_j a_j^2)$。确实按[多尺度的张量指数](../thickness/point.md#振幅场在对数多个尺度上的指数界)的证明，在全部偶次矩中将测试放大为 $V=\sum_j |a_j| r_j^{-2}\mathbf1_{\{r_j<|z-x|<2r_j\}}$。这一步由平面平方差的正偶圈展开，或由平面二荷的配对正性。Hardy 不等式和两两环带积分给
$$
       \|\sqrt V G\sqrt V\|_{\rm op}\lesssim\max_j |a_j|,\qquad
       \|\sqrt V G\sqrt V\|_{\rm HS}^2
          \lesssim\sum_{i,j}|a_i a_j|4^{-|i-j|}
          \lesssim\sum_j a_j^2 .
$$
采用该页的高斯偶次上界即可。指标可用稍大光滑包络替代。

## 参考段的逐层估计

令 $p(z)=G(z-y)$，在环带及中心用级数
$$
              q=p+\alpha G(uq).
$$
要证
$$
      \left|\log\frac{q(x)}{p(x)}-\sum_j a_j b_j\right|
                                          \le C\sum_j a_j^2 .        \tag{3}
$$
事实上 $q(x)/p(x)$ 正是 $\mathbb E e^{B(u)}$。交换有号级数和积分时，对每个固定的 $n$ 先用 $V$ 作绝对上界。首尾的 $\sqrt V G(x-\cdot)$ 和 $\sqrt V p$ 都在 $L^2$，中间算子范数乘 $\alpha$ 小于 $1/2$。以下证明 (3) 的常数与这两端范数和 $n$ 均无关。

记 $S_j=\{r_j\le |z-x|\le2r_j\}$，定义
$$
 \begin{aligned}
        H_j&=p(x)+\alpha\sum_{k<j} a_k
                          \int G(x-z)u_k(z)q(z)\,dz,\\
        q(z)&=H_j\frac{p(z)}{p(x)}+E_j(z)\qquad(z\in S_j).
 \end{aligned}
$$
有 $H_1=p(x)$，$H_{n+1}=q(x)$。下面的两个估计都是绝对常数倍
$$
 \begin{aligned}
    |H_{j+1}-H_j|&\lesssim |a_j|\sup_{S_j}|q|,\\
    \sup_{S_j}|E_j|&\lesssim\sum_{k=1}^n
                        4^{-|j-k|}|a_k|\sup_{S_k}|q| .             \tag{4}
 \end{aligned}
$$
对外层 $k<j$，在 $S_j\times S_k$ 上，将 $G(z-w)$ 减去
$G(x-w)p(z)/p(x)$，误差至多 $C(r_j/r_k)G(x-w)$，因 $p$ 的相对变化至多 $C r_j/|x-y|$。对内层 $k>j$，直接积分 $G(z-w)|u_k(w)|$ 至多 $C r_k/r_j$。相同一层由缩放和局部可积给常数。这样得到第二式，第一式更直接。

将 $a_j$ 同时从零沿线性插值增加至终值。只要 $H_j>0$ 且
$\sup_{S_j}|q|/H_j\le3$，第一式使 $H_{j+1}/H_j$ 落在 $[2/3,3/2]$ 内，第二式于是给出
$$
          \sup_{S_j}\frac{|E_j|}{H_j}
                    \lesssim\sum_k 2^{-|j-k|}|a_k|.
$$
取 $c$ 充分小，右端至多 $1/3$，而 $p(z)/p(x)\le4/3$。由连续性两个启动条件在整个区间保持。这里连续性也可直接在各个固定 $n$ 下由上述 $L^2$ 级数及 $G$ 的局部平方可积取得。代回 $H_{j+1}-H_j$，得到
$$
             H_{j+1}/H_j=1+a_j b_j+
                  O\left(|a_j|\sum_k2^{-|j-k|}|a_k|\right).
$$
取对数求和，用卷积的二阶范数界即证 (3)，从而有 (1)。

## 实际路径的多尺度结论

固定非负非零 $\psi$，满足上述支撑和上界，令每个 $\psi_j=\psi$，置
$b=\alpha\int\psi(z)|z|^{-1}dz>0$。则 $b_j=b+O(r_j/|x-y|)$，并有 $b_j\ge4b/5$。在任意确定的 $n$ 层中，$\sum_j L(u_j)\le bn/2$ 的条件概率至多 $2e^{-c_\psi n}$。这里可以跳过任意层，在 (2) 中令相应权为零即可。还有常数 $\delta_\psi>0$ 使
$$
   \Pr\left\{\#\{j\le n:L(u_j)\ge b/4\}<\delta_\psi n
                            \ \middle|\ \mathbf x\right\}
                                 \le C_\psi e^{-c'_\psi n}.          \tag{5}
$$
事实上若总和大于 $bn/2$ 而发生左侧事件，占用较多的那组至多 $\delta_\psi n$ 层的和至少为 $bn/4$。取 $\delta_\psi$ 小，使该组均值至多 $bn/8$。对每组用 (2) 付 $2e^{-c''_\psi n}$，再使二元熵小于 $c''_\psi/2$，对各组求和即可。

因此几乎处处在每个这样的端点，从这一段读到的对数平均趋于 $b$，达到 $b/4$ 的尺度还有严格正的下密度。对每个开锥可取一枚支在其中的窗，利用可数锥基同时成立。在零场用一枚切口，按实际时间积分，再以紧区穷竭，得到普通桥几乎每一时刻的前段和后段分别有此性质。段内包括离开后回访的时间；没有把 (5) 解释成首次离开以前的频率。

若 $x$ 在平面 $S$ 的一侧，距面为 $s$，取锥指向对侧，$\psi$ 支撑的法向坐标朝对侧且至少为 $1/2$。在 $r_j>2s$ 的全部这些层上，若此段占用没有进入对侧，就有 $L(u_j)=0$。取 $r_1=|x-y|/8$ 得到
$$
    \Pr\{\text{该段占用在开对侧为零}\mid\mathbf x\}
               \le C\min\{1,(s/|x-y|)^\eta\}                      \tag{6}
$$
对某个 $\eta>0$。反向时用另一个端点。对实走格步严格留侧，取联合聚点时其极限子测度也受 (6) 上控，因为任何对侧紧区占用都是零。由此只要两端的距离有固定正下界，靠面的终端层给出统一正幂。若两端都趋近同一点，应保留 (6) 里的距离比。

## 已用满全部横色时的低尾

若 $m=d$，仍可在第 $i$ 段的端点 $x$ 使用 (5)，只须另有一段 $l$ 与 $x$ 不相接。此时第一层半径取不大于
$$
       \tfrac18\min\big\{
                  |x-y|, |x-x_{l-1}|, |x-x_l|\big\} .
$$
零场 $N\ge3$ 时总能找到这样的段。即使只有两根横轴，在起点或终点也可以。这里还可直接证明一个对稀疏层组的低尾形式。令 $u=\sum a_j u_j$、$a_j\in[0,c]$、$\psi_j\ge0$，则
$$
    \mathbb E\left[
                e^{-\sum_j a_j Z_j}\mid\mathbf x\right]
                    \le \exp\!\left(C\sum_j a_j^2+
                                C\sum_j a_j 4^{-j}\right).           \tag{7}
$$
只在第 $i,l$ 段的横色分别取 $-u,u$。因 $L_l(u)\ge0$，在指数内加上这份非负项得到上界。这就可以用[联合凸序](convex.md#给定位置)，除去前面的估计只多付一份 $\mathbb E\exp(B_l(u))$。令
$D=\min\{|x-x_{l-1}|,|x-x_l|\}$，则
$$
    \sup_{z\in\operatorname{supp}u}
       \frac{G(x_{l-1}-z)}{G(x_{l-1}-x)}\le2
$$
且另一端同理。由[参考段的级数](#参考段的逐层估计)，首尾以 $L^2$ 范数估计，中间算子范数乘 $\alpha$ 至多 $1/2$，故
$$
     \mathbb E\exp(B_l(u))-1
        \le C \frac{|x_l-x_{l-1}|}{|x-x_l||x-x_{l-1}|}
                                  \sum_j a_j r_j
        \le C\sum_j a_j4^{-j}.
$$
这就给出 (7)。

证明 (5) 时，$m=d$ 只有低尾估计，改为在所有少于 $\delta_\psi n$ 枚的例外层的**补集**上用 (7)。若补集上每层都不到 $b/4$，则其和不到补集层数的 $b/4$ 倍。取补集上各 $a_j$ 为同一充分小正数，(7) 与 $b_j\ge 4b/5$ 给出 $C_\psi e^{-c_\psi(1-\delta_\psi)n}$ 的上界。再选 $\delta_\psi$ 使二元熵足够小即可。于是 (6) 也成立，但分母须换成上述三个距离的最小值。没有把 (7) 用于正指数或有号窗。
