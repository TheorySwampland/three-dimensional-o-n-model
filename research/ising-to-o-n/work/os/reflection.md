# 反射下界的尺度后果

采用 [镜面折叠](../sector/fold.md)、[滑动红外](../infrared/scale.md)和[磁化阈值的谱扩展](../infrared/sharpness/extension.md) 的三维自由 XY 记号，固定 $\beta\in[\beta_\chi,\beta_m]$。写 $g(n)=G(ne_1)$、$X_n=\sum_{Q_n}G$、$B_n=\sum_{Q_n}G^2$，均为点积归一化。以下只需位置比较

$$
 g(|x|_1)\le G(x)\le g(|x|_\infty),\qquad
 g(n)\le C X_n/n^3,\qquad X_R/R^2\le C X_r/r^2\quad(1\le r\le R)
$$

和 [Duminil-Copin–Panis 定理 1.3](https://arxiv.org/pdf/2404.05700#page=5) 型输入

$$
 g(n)\gtrsim \left[X_{4n}+n\sum_{k=1}^{4n} k g(k)\right]^{-1}.
 \tag{1}
$$

将 $4$ 换成任一固定更大常数或把大括号中 $k$ 换成 $k+2$ 均不影响推导。XY 的输入由[折叠公式](../sector/fold.md)给出，不能直接把 Ising 定理当作 XY 结论。

## 核心尺度关系

记

$$
 Y_n=\sum_{k=1}^n k g(k),\qquad
 D_n=X_n^2/n^3,\qquad M_n=\max_{1\le r\le n}D_r.
$$

因 $g$ 递减，$Y_{4n}\lesssim Y_n$，而 $X_{4n}\lesssim 1+\sum_{k\le4n}k^2g(k)\lesssim nY_n$。有限小尺度由 $g(1)>0$ 吸收。因此

$$
 n g(n) Y_n\gtrsim1,\qquad X_n Y_n\gtrsim n^2,\qquad
 Y_n^2-Y_m^2\gtrsim n-m\quad (0\le m\le n).
 \tag{2}
$$

最后一步用每个 $k$ 的 $Y_k(Y_k-Y_{k-1})\gtrsim1$，令 $Y_0=0$。以下均从 (2) 得出。

## 易感率和平方泡图

对整数 $k\ge0$ 令 $d_k=2^{3k/2}g(2^k)$，$y_k=2^{-k/2}Y_{2^k}$。二进分壳和 MMS 给

$$
 y_k\asymp\sum_{j=0}^k 2^{-(k-j)/2}d_j,\qquad
 B_{2^K}\asymp 1+\sum_{j=0}^K d_j^2.
$$

第一式按二进区间对 $r g(r)$ 取端点界。第二式下界可直接在彼此不交的 $\ell^1$ 环带 $2^{j-1}<|x|_1\le2^j$ 上求和，上界用立方壳。因此 $d_k y_k\gtrsim1$，且

$$
 K+1\lesssim \sum_{k=0}^K d_k y_k\lesssim\sum_{k=0}^K d_k^2.
$$

第二个不等式只用几何核的可和性和 $2d_k d_j\le d_k^2+d_j^2$。又由 $d_j\lesssim\sqrt{D_{2^j}}$ 及同样的分壳，$Y_n\lesssim\sqrt{n M_n}$，而 Cauchy–Schwarz 给 $M_n\lesssim B_n$。于是

$$
 \boxed{\displaystyle
 B_n\gtrsim \log(2+n),\qquad
 D_n M_n\gtrsim1,\qquad
 g(n)\gtrsim\frac1{n^{3/2}\sqrt{M_n}},\qquad
 X_n\gtrsim\frac{n^{3/2}}{\sqrt{M_n}} .
 }
 \tag{3}
$$

这里的对数来自对相邻尺度卷积求和，直接用 $B_n$ 代替 $M_n$ 再对 $n$ 求和通常只给 $B_n^2\gtrsim\log n$。

若 $M_n$ 有界，则 $X_n\asymp n^{3/2}$、$g(n)\asymp n^{-3/2}$ 及 $B_n\asymp\log(2+n)$ 在所有尺度成立。否则 $D_n$ 有任意大的严格纪录。两种情况统一得到**同一列半径** $n\to\infty$，使

$$
 X_n\gtrsim n^{3/2},\qquad X_r/X_n\le C(r/n)^{3/2}\quad(1\le r\le n).
 \tag{4}
$$

真纪录时第二式可取 $C=1$。按[反射块论证](../infrared/scale.md)使用轴向对数凸性，在这列上任意固定 $L$ 均有 $G(x)\gtrsim_L X_n/n^3$（$|x|_\infty\le Ln$）。格点二点函数按 $X_n/n^3$ 归一后，令 $t=(1+|x|_\infty)/n$，小距离上界从 $Ct^{-2}$ 提升至 $Ct^{-3/2}$，远距为 $Ct^{-1}$。因此这列的反射二点配对为正，任意收敛子列的二点密度在紧集上有弱 $L^2$ 上界。该临界幂允许平方和有对数损失，未推出强 $L^2$。

## 所有尺度的幂次

若有 $X_r\le C r^p$ 对某 $1<p\le2$ 和所有 $r$ 成立，则

$$
 Y_n\lesssim\sum_{2^j\le n}\frac{\min(C2^{pj},X_n)}{2^j}
 \lesssim X_n^{1-1/p}.
$$

第一步用 $g(2^j)\lesssim X_{2^j}/2^{3j}$，第二步按 $2^j\approx X_n^{1/p}$ 分开。代入 (2) 得

$$
 X_n\gtrsim n^{2p/(2p-1)},\qquad
 g(n)\gtrsim n^{-p}.
 \tag{5}
$$

后一式也可直接由 $Y_n\lesssim n^{p-1}$ 得到。特别地，$p=2$ 给出 $X_n\gtrsim n^{4/3}$。若 $X_r/r^2\to0$，对任意 $\epsilon>0$ 把上式的 $C$ 对充分大 $r$ 换为 $\epsilon$，分界改为 $\sqrt{X_n/\epsilon}$，有 $Y_n\le C_\epsilon+C'\sqrt{\epsilon X_n}$。由 $X_n\to\infty$ 得 $Y_n=o(\sqrt{X_n})$，从而 $X_n/n^{4/3}\to\infty$。若 $X_r/r^2$ 不趋零，则由滑动红外不等式其下极限为正，结论同样成立。

对于 $\beta<\beta_m$，由[加权温度和](temperature.md) 有 $X_r=o_\beta(r^2/\log r)$。在 $r<X_n^{1/4}$ 先用粗界给 $O(X_n^{1/4})$，其余同上，把 $\epsilon$ 换成 $4\epsilon/\log X_n$，得

$$
 Y_n=o_\beta(\sqrt{X_n/\log X_n}),\qquad
 \frac{X_n}{n^{4/3}(\log n)^{1/3}}\longrightarrow\infty,\qquad
 \frac{n^2 g(n)}{\log n}\longrightarrow\infty.
 \tag{6}
$$

最后一式使用 $Y_n=o(n/\log n)$。此处 $\beta\ge\beta_\chi$ 仍为必要条件。

## 指数和纪录的二分

记 $p_+=\limsup_n\log X_n/\log n$，$p_-$ 类似。上面给出

$$
 \frac32\le p_+\le 2,\qquad p_-\ge\frac{2p_+}{2p_+-1},\qquad
 \limsup_{n\to\infty}\frac{\log B_n}{\log n}=2p_+-3.
 \tag{7}
$$

对 $p_+<2$ 从上方取 $p\downarrow p_+$ 用 (5)，$p_+=2$ 时直接取二。末式的下界由 $B_n\gtrsim D_n$ 给出，上界由分壳 $B_n\lesssim1+\sum_{2^j\le n}D_{2^j}$ 得到。因此若 $p_+=3/2$，则 $X_n=n^{3/2+o(1)}$，由 (5) 和 MMS 又有 $g(n)=n^{-3/2+o(1)}$。更一般地，若轴向 $g(n)=n^{-1-\eta+o(1)}$，则 $0\le\eta\le1/2$，这与 Duminil-Copin–Panis 的 Ising 指数推论一致。

若 $p_+>3/2$，固定 $0<\delta<2p_+-3$，沿 $D_n/n^\delta$ 的任意大纪录有 $X_r/X_n\le(r/n)^{(3+\delta)/2}$。分壳即给 $B_n\lesssim_\delta D_n$，还给 $B_{\lfloor\epsilon n\rfloor}\lesssim_\delta \epsilon^\delta D_n$。沿这列可用反射块下界、平方泡图无集中及强于临界弱 $L^2$ 的控制。尚未证明这个分支必然发生。

以上结论都没有把一次纪录性质误用于所有半径。[核反例](mixture.md)说明仅靠这些空间二点输入还有明确的限制。
