# 不可和在单轴条件图和实际开簇上的保持

研究推导，待复核。固定三维零场球面铁磁 $N\ge2$，$m_*=0$，$\pi$ 为唯一平移不变态。写 $X_i$ 为一根轴上的坐标，$G(i-j)=N\pi(X_iX_j)$。给定全格的振幅 $r_i=|X_i|$，条件符号为边强 $\beta r_i r_j$ 的无场 Ising。再用通常的独立边变量在同号邻点间以 $1-e^{-2\beta r_i r_j}$ 开边，得开簇 $\mathcal C$。下文也允许用原自旋的其它任意记录，只需所取量是对应的条件二阶矩。

## 概率界

对任意非负有限权 $f\ne0$ 令 $X_f=\sum f_i X_i$，
$V_f=\pi(X_f^2)$。下面三种 $T_f$ 均有同一结论，
$$
  \mathbb E[X_f^2\mid r],\qquad
  \mathbb E[X_f^2\mid\mathscr H],\qquad
               \sum_{C\in\mathcal C}\Big(\sum_{i\in C}f_i r_i\Big)^2 ,
$$
其中 $\mathscr H$ 可为任意子事件域，特别包括给定含此轴的平面半径后的条件圆周。记
$\alpha_N=\min(1/2,(N-1)/4)$，则
$$
      \boxed{\qquad
      \sup_f \mathbb E\left[
         \left(V_f/T_f\right)^\alpha+
           \exp(c T_f/V_f)\right]\le C_{N,\alpha},
          \qquad 0<\alpha<\alpha_N .
      \qquad}                                                         \tag{1}
$$

确实由[平稳半径下的符号唯一](../../../ising-to-o-n/work/ising-ii/quartet.md#一维块也可只取绝对值)，给定 $r$ 的符号几乎处处唯一，开边没有无穷簇。后者也可直接由有限盒全正边界时的接边界概率等于符号磁化、自由 FK 由接线 FK 支配得到。每个有限开簇可单独翻转，所有开簇的符号条件独立公平。故第三个量也是 $X_f^2$ 的条件均值。

由[旋转对称的小球界](../interface/small.md#结论)，整向量 $s_f$ 满足 $\mathbb E[(N V_f)^\alpha/|s_f|^{2\alpha}]\le C$。再乘一个独立单位球面向量第一坐标的 $-2\alpha$ 阶绝对矩，得到 $X_f$ 的相应界。另一端由 Lee–Yang 乘积按系数与 $\exp(V_f z^2/2)$ 比较，得 $\pi(X_f^{2k})\le(2k-1)!!\,V_f^k$。以上两端均可用条件 Jensen，得 (1)。

## 沿所有半径

对 $f=\mathbf1_{Q_R}$，记 $T_R=T_f$。对任意 $b>1/\alpha_N$，几乎必然从某一半径起有
$$
        c (\log R)^{-b} V_f
             \le T_R\le C \log\log R\, V_f .                         \tag{2}
$$
在二进半径上，取 $\alpha<\alpha_N$ 使 $\alpha b>1$，对 (1) 用 Borel–Cantelli 即可。任意半径时，对前三种记录中的第二种，需假设记录固定且其条件二点逐项非负。此时 $T_R$ 不减，另两种也如此。$V_{\mathbf1_{Q_{2R}}}\le C V_{\mathbf1_{Q_R}}$ 由用有界个小盒覆盖、逐项非负性及 Cauchy 即得。因而两边推广至全列。

若 $\beta\in\mathcal D_N$，则 $V_f/|Q_R|\ge c X_{\lfloor R/2\rfloor}$，其中 $X_s=\sum_{Q_s}G$，而 $X_s/s\to\infty$，见[短弦计数 (2)](../../../ising-to-o-n/work/periodic-threshold/chord.md#结论)。故
$$
  \lim_{R\to\infty}\frac{(\log R)^b}{R}\,
                \frac{T_R}{|Q_R|}=\infty
                           \qquad\text{几乎必然}.                   \tag{3}
$$
对实际 FK 开簇，$T_R/|Q_R|$ 至多是一个开簇在 $Q_R$ 内所占的最大点数。这些簇允许从盒外连接。若 $\beta\notin\mathcal D_N$，则 $T_R/|Q_R|$ 对前后两种记录几乎必然有界。事实上它们分别至多为
$$
    \frac1{|Q_R|}\sum_{i\in Q_R}\sum_{j\in\mathbb Z^3}
                  \mathbb E[X_iX_j\mid r],\qquad
    \frac1{|Q_R|}\sum_{i\in Q_R} r_i
                         \sum_{j\in\mathcal C(i)}r_j .
$$
两项均为可积平稳量的盒平均，使用遍历定理。给定平面半径时也有相同结论，因为该记录可由绝对值坐标全表读取，符号在给定其它全部分量后已按 $r$ 唯一，故相应条件二点仍非负。

式 (3) 排除了仅由概率趋零的环境或开边样本支撑盒平均磁化率发散。它没有给固定原点在冻结图上的行和发散，也没有排除质量由空间密度趋零的位置支撑。
