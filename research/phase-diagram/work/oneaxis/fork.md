# 球面弦距的双支与高斯输运的首个修正项

**研究推导，待复核。** 对[真实点场](raw.md)的最优输运，在每个固定有限图上可确定导数代价中整个 $\sqrt a$ 项的系数。这个系数为正，当且仅当某个球面弦距最优计划至少在一个方向上有条件分支。这里送 $a$ 到无穷时先固定图，结论不含随柱增长的误差率。

## 极限系数

令 $X,Y$ 分别有两张物理图在共同区域上的自旋边缘，区域共 $n$ 点。两张边缘均相对于 $(S^{N-1})^n$ 的 Haar 律有密度。记
$$
       W_0=\min\mathbb E|X-Y|^2,\qquad
       \Pi_0=\{\pi:\pi\text{ 达到此最小值}\}.
$$
在每份 $\pi$ 上各附加一份标准实高斯 $G,G'$，维数 $nN$。要求 $G$ 与 $X$ 独立，$G'$ 与 $Y$ 独立。不要求 $G$ 与 $Y$ 或 $G'$ 与 $X$ 独立。定义
$$
        B(\pi)=\max \mathbb E[Y\cdot G+X\cdot G'],\qquad
        B_*=\max_{\pi\in\Pi_0}B(\pi).
$$
这些最大值存在，因 $(X,G)$ 和 $(Y,G')$ 的两边缘固定，联合律集合弱紧，且所用二次以下的量一致可积。保留[点场归一化](raw.md#沿点场参数积分)
$\mathcal W(a)=a^{-2}\mathbb E|H-K|^2$ 和双向导数代价 $\mathcal D(a)$，则
$$
  \boxed{\qquad
        \lim_{a\to\infty}\frac{\mathcal D(a)}{\sqrt a}=B_*,
          \qquad
        \lim_{a\to\infty}\sqrt a[W_0-\mathcal W(a)]=2B_* .
       \qquad}                                                      \tag{1}
$$

置 $\epsilon=a^{-1/2}$，$P=\beta\mathcal A$ 为固定的非对角部分。归一化后的第一份读数为
$$
         H/a=(I+\epsilon^2P)X+
                      \epsilon (I+\epsilon^2P)^{1/2}G ,
$$
第二份同理。对任一扩充计划，把两份读数平方距离的期望记为 $F_\epsilon$。不再限制 $\pi$ 必须最优时，所有允许扩充计划上的 $F_\epsilon$ 最小值恰是 $\mathcal W(a)$。事实上任一读数配对都可按各自给定读数后的条件律补回原变量。对每个扩充计划写 $J=\mathbb E[Y\cdot G+X\cdot G']$。一致于全部计划，
$$
    F_\epsilon=\mathbb E|X-Y|^2-2\epsilon J+O(n\epsilon^2),
      \qquad \partial_\epsilon F_\epsilon=-2J+O(n\epsilon).
$$
由 $\|P\|\le6\beta$ 展开即可。选取任一达到最小值的扩充计划 $\gamma_\epsilon$，与达到 $B_*$ 的扩充计划比较，得到
$$
   0\le\mathbb E_{\gamma_\epsilon}|X-Y|^2-W_0
                  \le 2\epsilon(J_{\gamma_\epsilon}-B_*)+O(n\epsilon^2).
$$
任一弱极限的自旋边缘都达到 $W_0$，故 $J_{\gamma_\epsilon}\to B_*$，且上式左侧为 $o(\epsilon)$。这就证得 (1) 第二式。

由[沿点场参数积分 (8)](raw.md#沿点场参数积分)，$\epsilon>0$ 时最小值可微，因此其导数等于固定任一最小值计划后求得的偏导数。对同一最小值计划分别向左右微扰就得到此等式。又
$$
      \frac{d}{d\epsilon}\mathcal W(\epsilon^{-2})
            = -2\mathcal D(a)/\sqrt a+O(n/\sqrt a).
$$
这里用 $K_a^{-1}=I/a+O(a^{-2})$ 以及 $\mathcal W(a)=O(n)$。代入上一段的导数式证得 (1) 第一式。这一步没有直接将带有 $o(\epsilon)$ 的渐近展开求导。

## 给定一端后的符号

任意 $\pi\in\Pi_0$ 下，给定 $X$ 后有
$$
       Y_i=v_i(X)+\sigma_i b_i(X) X_i,\qquad
       v_i(X)\perp X_i,\qquad b_i(X)=\sqrt{1-|v_i(X)|^2},
                                   \quad \sigma_i\in\{-1,1\}.      \tag{2}
$$
确实，最优计划的支撑对最大化 $X\cdot Y$ 是循环单调的。若某条有限循环违反该性，取各点邻域内的等质量小块，在循环上重配第二坐标即严格改进。固定支撑上一对 $(x_0,y_0)$，以
$$
     (x-x_k)\cdot y_k+\sum_{j<k}(x_{j+1}-x_j)\cdot y_j
$$
对所有从固定对出发的有限支撑点列取上确界，得到凸函数。在 $x_0$ 处值为零，且每个斜率长度为 $\sqrt n$，故全空间 Lipschitz。在点列末端再接一对支撑点，说明第二个坐标是该凸函数在第一个坐标处的次梯度。将函数限制到球面乘积，几乎处处有切微分，沿切方向的正反曲线即知该次梯度的切投影由第一坐标唯一决定。由球面边缘绝对连续性得到 (2)。交换两图同理。

记 $p_i(X)=\Pr_\pi(\sigma_i=-1\mid X)$，若 $b_i=0$ 可固定取正号。按任意事先给定的点序，另记 $p_i^{<}$ 为还给定先前符号时的条件概率。令 $\varphi,\Phi$ 为一维标准高斯的密度及分布函数，
$g(p)=2\varphi(\Phi^{-1}(p))$，两端取零。写
$B_+(\pi)=\max\mathbb E[Y\cdot G]$。则
$$
     \boxed{\qquad
       \mathbb E\sum_i b_i g(p_i^{<})
             \le B_+(\pi)\le\mathbb E\sum_i b_i g(p_i).
         \qquad}                                                    \tag{3}
$$
切向项给定 $X$ 后与 $G$ 的内积平均为零。各 $Z_i=X_i\cdot G_i$ 给定 $X$ 后是独立标准高斯。单独考虑一个点，给负号的事件以取 $Z_i$ 的最低 $p_i$ 分位为最优，积分给上界。反过来用 $Z_i$ 逐个按 $p_i^{<}$ 的最低分位给负号，即生成完整的条件符号律，给下界。对另一方向相同。给定 $(X,Y)$ 可把这两次优化所得的高斯条件律独立取样，故 $B(\pi)$ 恰为两方向最优值之和。

由 (3)，$B_*=0$ 当且仅当每份最优自旋配对在给定任一端后都几乎处处确定。若某一坐标有真正的径向分支，把该点排在首位即得严格正的下界。特别地，若所有最优计划都满足 $X_i\cdot Y_i\ge0$ 对每点几乎处处成立，则 $B_*=0$。钝角可出现在单值分支，出现钝角本身不一定有正的修正项。

还可设 $b(\pi)=\mathbb E_\pi\sum_i(-X_i\cdot Y_i)_+$，则
$$
        B(\pi)\le C b(\pi)\sqrt{\log(\mathrm e n/b(\pi))}.
$$
零值按连续性理解。确实，一个概率为 $p$ 的事件上标准高斯的一次矩绝对值至多 $C p\sqrt{\log(\mathrm e/p)}$，由高斯尾积分得到。故 $g(p)$ 也有此界。按权 $b_i$ 使用凹性并补零至总权 $n$，用 $b(\pi)=\mathbb E\sum_i b_i p_i$ 即得。
