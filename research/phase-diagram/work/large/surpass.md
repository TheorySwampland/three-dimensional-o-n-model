# 比较超过一次幂半径的远端

研究推导，待复核。$|\beta-NG_0|\le C_0,\ \beta\in\mathcal D_N,\ m_*=0$。取
$$
            \gamma=10^{-12},\qquad L=N^{1+\gamma}.
$$
有
$$
  \boxed{\qquad
      |\beta\mathcal Lg(x)/g(x)|\lesssim_\circ
                  \langle x\rangle^{-2}+L^{-2}\qquad(x\ne0).
  \qquad}                                                          \tag{1}
$$
这里 $\lesssim_\circ$ 允许乘任意小的固定正幂 $N^\epsilon$。这是[旧的远端方程](half.md#证明)在零磁化不可和点的改进，$L$ 已严格大于 $N$。没有分母下限。

## 更宽的窗口

取 $N\le H\le L$，两个远标签均至少距离 $H$，$z$ 是内点。按[分层](reflect.md#双窗口界在两个核上的使用)以半径 $r=c H/\log^5(2N)$ 的测试作用于[反射差方程](reflect.md#允许稍微偏心的对称源)。两指标到 $z$ 的较大距离 $t$，间距 $s$，层质量 $O(s^2/t)$。对 $s\le N$ 用[双窗 (1)](excess.md#越过一次幂半径所需的双窗口)。

对 $s\ge N$，将两个窗口各细分至宽 $N$。即使两个新窗中心相距至多 $C H$ 而非 $C N$，仍有 $O_\circ(N^{-2-\omega})$ 的双窗界。为此在[双窗证明](excess.md)取宽度 $N$，给出调整。

* $r$ 在该页指 $\Delta R_{pq}$，绝对值平均直接用两个单源的 $O_\circ(1/N)$。$\mathbf1_{p=0}r$ 用粗界给 $O(N^{-3})$。分部、换核及带 $N^{-1}$ 的项只用该页大窗的计算，所有[局部参考](reference.md#结论)和[活动核](cluster.md#宽插入窗中的活动窗)的证明均不要求 $p$ 接近 $q$。$H_Q\Delta R$ 只需 $t_{\rm in}\le N$ 一种情形，不改变费用。
* $i=q$ 行中 $|p-j|$ 和 $|p-q|$ 可用 $C H$ 代替，$i=0$ 行也只将 $s^2$ 改为 $C H^2$ 于 (3) 的 $\Delta R$ 大小估计。行和及各个 $\phi$ 仍在宽 $N$ 的盒平均。因此这两行的费用至多 $O_\circ(N^{-3}(H/N)^2)$。$i=p$ 行最后的偶平移用 $\Delta R$ 的单源绝对值平均 $O_\circ(N^{-1})$，对所有 $|v|\le C N^{69/100}$ 都成立。这也满足要求。

每次细分使用光滑单位分解，以各小盒的相对质量加权。若内插的支撑需要再内缩固定倍数，则宽 $N$ 取固定小倍数即可。由此
$$
   \left|\sum_{i,j}T^z_{ij}\Delta E_{ij}/N\right|
       \lesssim_\circ N^{-2-\omega}+H N^{-3-\omega}
                          \lesssim_\circ H^{-2}
$$
因为 $3\gamma\le\omega=10^{-11}$。

## 外测试与相对值

换核直接按[新换核 (2)](reach.md#近区)及该页 $\Delta D$ 的旧界，花费 $O_\circ((N^{-1}+H N^{-3/2})N^{-2})$。分部用[两活动窗](reflect.md#允许稍微偏心的对称源)及同一个远端的反射内插至宽 $C r$，花费 $O_*(r^{-2})$。原点行用 $\Delta w_j=O_*(|j|^2/H^2)$ 及行的二次矩。因此
$$
       |\Delta D_z|\lesssim_\circ H^{-2}.
$$
在 $z=0$ 两个单源各自反射并不改变值。由[原点恒等式](../../../ising-to-o-n/work/phase-diagram/leg.md#二允许插入长边的局部方程)得到两处 $\beta\mathcal Lg/g$ 的差也是 $O_\circ(H^{-2})$。

取 $H=L$。不能在外区有 $\mathcal Lg\ge c g$ 且 $c>0$，否则乘以完全位于外区的充分大立方盒的第一 Dirichlet 特征向量求和，边界项非正，而第一特征值可小于 $c$。也不能有 $\mathcal Lg\le-c g$，否则在外区每一步都能用邻点均值的 $6/(6+c)$ 倍控制 $g$。迭代到距内盒的步数，利用 $g\le1$ 即得指数可和，违背 $\beta\in\mathcal D_N$。处处正性见[全格下界](length.md#一个全空间下界)。故外区相对值各为 $O_\circ(L^{-2})$。再取 $H=|x|_\infty$ 于 $N\le|x|_\infty\le L$ 即得 (1)。更小距离直接用[旧半径归纳](propagate.md#再做反射差)与[无分母限制](length.md#归一化的内插)，将旧指数任意取近一。
