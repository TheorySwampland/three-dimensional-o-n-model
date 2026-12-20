# Q1　同一参考图上的局部路径律重建

固定有序的 $\alpha$ 和任意目标 $\theta>0$。用[跨温度公式](transfer.md)的盒 $B=[1,n]^3$、$V=n^3$、总副本数 $K_B$ 和无限路径副本数 $I_B$，令 $s=\log(\theta/\alpha)$。取 $t_n\downarrow0$ 且 $nt_n\to\infty$，例如 $n^{-1/2}$。定义
$$
 d\mathbb Q_n^+=
 \frac{\exp(sK_B+t_n I_B)}{\mathbb E_\alpha\exp(sK_B+t_n I_B)}
                  d\mathbb P_\alpha,\qquad
 \mathbb Q_n=\mathbb Q_{n,\theta}
$$
其中 $\mathbb Q_n$ 只用 $sK_B$ 乘权。在无限图每个副本上标明是否属于双向无限路径。对局部有界读数 $G$ 记 $\bar G_B=V^{-1}\sum_{x\in B}G\circ\tau_x$。

**定理。** 只用固定参考图和已知的两温度，便有
$$
 \boxed{\quad \bar G_B\xrightarrow[\mathbb Q_n^+]{\rm prob}
                \mathbb E_\theta G .\quad}                          \tag{1}
$$
允许 $G$ 同时使用局部副本数、局部配对和上述无限标记。右端正是新温度周期局部极限及其实际无限标记。若不用无限标记，则在 $\mathbb Q_n$ 下已经成立，且偏差固定正量的概率至多 $e^{-cV}$。当 $d(\theta)=0$ 时，即使使用无限标记，在 $\mathbb Q_n$ 下也有同样的体积指数集中。各结论说的是经验平均或等价的随机体内根的局部分布，未要求某个确定中心点有相同极限。

## 一　自旋经验测度

先在参考温度齐向纯态上只改盒内键为 $\theta$，记所得自旋律为 $\xi_n$。若 $f$ 是连续有界的局部正交不变读数，$H=L\mathbb Z^3$ 为固定子格，则沿任一剩余类 $B\cap(x+H)$ 的平均以体积指数概率集中于 $\nu_\theta(f)$。这里 $\nu_\theta$ 是目标温度的齐向纯态。

给出证明。剩余类的经验概率的极限必为 $H$ 不变。对任一固定有限窗 $D$ 和局部连续 $g$，记 $r=g-\gamma_D^\theta g$，$\gamma_D^\theta$ 为该温度的 DLR 更新。在远离盒面的各平移点，这个差条件于相应窗外的均值为零。分成固定有限种颜色，使同色的更新窗互不相邻，而且某一差的支撑不碰另一更新窗。给定这些窗的共同外部，同色差独立且均值零。因 $r$ 有界，每个固定正偏差用指数矩法即得 $e^{-cV}$ 的界。盒面带只有 $O(n^2)$ 个点。

任一 $H$ 不变的目标 Gibbs 态 $\zeta$ 在所有剩余类上作平移平均得到全平移不变态 $\eta$。$\zeta$ 相对于 $\eta$ 有界绝对连续且两者有相同 DLR 核，故其密度对每个有限窗外可测。由[球面分类](../continuity/sphere.md)和[纯性](../continuity/glue.md)，在 $\eta$ 的平移遍历分解中，密度几乎处处在每个纯分量上为常数。因此 $\zeta(f)=\nu_\theta(f)$。最后，经验概率空间紧，$H$ 不变性和 DLR 可由可数个连续等式检验。偏离上述 $f$ 均值固定正量的闭集与所有满足这些等式的概率不交，故只需有限个检验及固定精度即可排除。结合前段的指数界得证。

## 二　把未标记的图读数传给自旋

先取一个有限配对规定的指标 $G$，即在有限点集 $D$ 规定全部接触边的副本数和 $D$ 内的配对。对远离盒面的平移，按[局部收缩公式](infinite.md#一加场再撤场)，有相应连续有界正交不变的局部自旋函数 $f$，满足
$$
 \mathbb E_{\mathbb Q_n}\prod_{x\in S}G\circ\tau_x
            =\xi_n\left(\prod_{x\in S} f\circ\tau_x\right)           \tag{2}
$$
只要各个局部规定的支撑连同一格邻域互不相交。事实上在参考温度零场周期图上乘 $e^{sK_B}$，恰为把盒内键改成 $\theta$。在指定点集收缩配对，删去相应指数再乘固定副本权与外部点积。各个规定分离时这些因子相乘。固定 $B$ 先取周期极限，归一化用局部指数矩。所得自旋读数连同改动权都正交不变，参考温度旋转混合可以换成任一齐向态。另有 $\nu_\theta(f)=\mathbb E_\theta G$。

取足够稀疏的上述子格，在单个剩余类的内部点集 $S_0$ 上，由 (2) 展开得到
$$
 \mathbb E_{\mathbb Q_n}\exp\left(t\sum_{x\in S_0}G\circ\tau_x\right)
   =\xi_n\prod_{x\in S_0}\big[1+(e^t-1)f\circ\tau_x\big].
$$
虽然 $f$ 未必非负，$|t|$ 足够小时各因子为正，取对数后逐项为 $tf+O_f(t^2)$。第一节对经验平均的指数界使右端在中心化后至多为
$$
 \exp\big(|S_0|(|t|\epsilon+C_f t^2)\big)
           +\exp(-c_\epsilon V+C_f|t|V).
$$
给定目标偏差先取较小的 $\epsilon$，再取充分小的固定正、负 $t$，由 Chernoff 得到所需指数集中。合并有限个剩余类即可。对一般局部有界函数，可用有限多个相斥的上述规定覆盖目标律中至少 $1-\epsilon$ 的质量。余下部分的频率由一减去这些规定的频率控制，故也得到体积指数集中。

## 三　加上趋零的正源

对任意事件 $A$，由 $0\le I_B\le K_B$，
$$
 \mathbb Q_n^+(A)
 \le\mathbb Q_n(A)^{1/2}
       (\mathbb E_{\mathbb Q_n} e^{2t_n K_B})^{1/2}
 \le\mathbb Q_n(A)^{1/2}e^{O(t_n V)} .
$$
最后一步只需比较 $\theta e^{2t_n}$ 与 $\theta$ 的盒内相互作用。故未标记的指数集中仍成立。同时，[跨温度公式](transfer.md)分别用于 $t_n,t_n/2,2t_n$，给出
$$
 \mathbb Q_n^+\!\left(\left|I_B/V-d(\theta)\right|>\epsilon\right)
       \le 2\exp(-c_\epsilon t_n V).                               \tag{3}
$$
这是用 $t_n/2$ 和 $t_n$ 作两侧 Chernoff 参数。若 $d(\theta)=0$，同一上尾在 $\mathbb Q_n$ 下由该文式 (1) 得到更强的体积指数界。

## 四　长有限环不能冒充无限路径

以每条边的正向起点登记副本，令 $A_x$ 为从 $x$ 登记的无限副本总数，$A_x^{(l)}$ 为其中把条件放宽成沿配对走 $l$ 步还未闭合的副本总数（有限环长度恰为 $l$ 时不计）。$A_x^{(l)}$ 不用无限标记，固定 $l$ 时是局部读数。它随 $l$ 下降至 $A_x$，故
$$
                  \mathbb E_\theta A_0^{(l)}\downarrow d(\theta).
$$
下面说明为什么未标记经验平均的集中对这一无界读数仍有效。令 $K_x$ 为从 $x$ 登记的所有副本数。对 $B$ 加上任意固定厚度边带中的任意点集 $S$，有
$$
     \mathbb E_{\mathbb Q_n}\exp(t\sum_{x\in S}K_x)
             \le\exp(C(e^t-1)|S|)\quad(t>0)
$$
因为这些边的实际强度至多 $\max(\alpha,\theta)$。若 $\sum_x K_x\mathbf1_{K_x>M}>\epsilon V$，则某个子集 $S$ 上的和超过 $(\epsilon V+M|S|)/2$。对所有子集用上界并求和得到
$$
 e^{-t\epsilon V/2}\big[1+\exp(C(e^t-1)-tM/2)\big]^{V+O(n^2)} .
$$
固定 $t$ 后取 $M$ 足够大即指数小。盒面固定厚度带上的全部副本数大于 $\epsilon V$ 同样指数小。由第三节，$\mathbb Q_n^+$ 下也可这样截断。

故 $\sum_{x\in B}A_x^{(l)}/V$ 集中于 $\mathbb E_\theta A_0^{(l)}$，$\sum_{x\in B}A_x/V$ 与 $I_B/V$ 之差趋零。给定精度先取固定大 $l$，再令 $n$ 增大，非负误标数
$$
              V^{-1}\sum_{x\in B}(A_x^{(l)}-A_x)
$$
由 (3) 和未标记集中可压到任意小。每个错误标记只影响固定有限个平移后的局部读数。把 $G$ 内的无限标记全部换成此有限判据后应用第二、三节，再令 $l$ 增大，得 (1)。当 $d(\theta)=0$ 时对 $\mathbb Q_n$ 采用同样论证，误差事件有体积指数界。

## 对 Q1 的含义

若存在重入 $\alpha<\theta$，则从 $\alpha$ 的有序图出发，按目标温度作盒内总数倾斜后，在任意 $\exp(o(V))$ 的概率放大下，典型体内根仍只能看到无无限访问的目标图。相反，若能构造次体积相对熵的改动并保住任一正密度的无限副本，就排除了该重入。精确地，若 $H(P_n\mid\mathbb Q_n)=o(V)$ 且某个 $\delta>0$ 满足 $\limsup_n P_n(I_B\ge\delta V)>0$，则 $d(\theta)\ge\delta$，由二元事件熵界及[体积指数上尾](transfer.md)可知。反向在 $d(\theta)>0$ 时，可用 $\mathbb Q_n^+$ 及 (3)，其相对熵至多 $t_n\mathbb E_{\mathbb Q_n^+} K_B=O(t_nV)$，线性矩界由上述指数矩和第三节的概率比较得到。

更具体地，保留旧温度的总数密度必有严格正的单位体积代价。设 $p(\lambda)$ 是齐次各向同性自旋压强，$u_\alpha=\nu_\alpha(\sigma_0\cdot\sigma_{e_1})$。则
$$
 \begin{aligned}
 \lim_n V^{-1} H(\mathbb P_\alpha\mid\mathbb Q_n)
 &=p(\theta)-p(\alpha)-3s\alpha u_\alpha\\
 &\ge 3\alpha u_\alpha(e^s-1-s)>0 \qquad (s\ne0).
 \end{aligned}                                                     \tag{4}
$$
第一行用[跨温度公式](transfer.md)的配分比及逐边求导 $\mathbb E_\alpha k_d=\alpha u_\alpha$。第二行在压强变分原理中代入 $\nu_\alpha$，且 $3\alpha u_\alpha\ge d(\alpha)>0$。甚至只要 $\mathbb E_{P_n}K_B/V\to 3\alpha u_\alpha$，左端换成 $P_n$ 的下极限仍不低于第一行，因
$$
 H(P_n\mid\mathbb Q_n)=H(P_n\mid\mathbb P_\alpha)
              -s\mathbb E_{P_n}K_B+\log\mathbb E_\alpha e^{sK_B}.
$$

剩下的是在总副本数和局部配对都适应 $\theta$ 的同时，从 $\alpha$ 的有序性构造仍有正密度无限副本的次体积熵改动。
