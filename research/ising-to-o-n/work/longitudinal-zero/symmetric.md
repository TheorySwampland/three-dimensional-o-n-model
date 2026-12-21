# 只测两端同强实场的纵向反射协方差

三维最近邻单位球面铁磁，固定 $N\ge4$ 及 $0<\beta<\infty$。沿用[自由柱](../ising-ii/center.md)的矩形截面、转移 $T$、首值 $\lambda$、单位正首向量 $\Omega$、自由端向量 $b$，截面积记为 $S$。本文中 $n\to\infty$，$S\le C_0n^2$，允许截面随 $n$ 变化。写
$$
   P_j=\log\langle b,T^j b\rangle,\qquad
   d_j=\log\lambda-(P_{j+1}-P_j),\qquad D=S/n .
$$
$d_j$ 非负不增。

在长度为 $j$ 的柱两端 $L,R$ 分别加同轴、同强的实场 $tX$。$X,Y$ 为相互正交的自旋坐标，附加集合下标表示在该集合求和。在两端同时选自由边界 $a=0$，或同时选无限长自由延伸 $a=1$。后者指每个固定截面先令两边的延伸长度趋于无穷。测量
$$
 \begin{aligned}
 H_a(j,t)&=t^2\operatorname{Cov}(X_L,X_R),&
 B_a(j,t)&=t^2\langle Y_LY_R\rangle,\\
 \overline H_a(t)&=\frac1n\sum_{\lceil n/2\rceil\le j\le n} H_a(j,t),&
 \overline B_a(t)&=\frac1n\sum_{\lceil n/2\rceil\le j\le n} B_a(j,t).
 \end{aligned}
$$

## 两个判据

有统一估计
$$
 \boxed{\quad
       n d_n\le C\left[
          \sqrt D+
          \sum_{a=0,1}\int_{1/n}^1
                    \sqrt{\overline H_a(t)}\,\frac{dt}{t}
                    \right]^2 .
 \quad}                                                               \tag{1}
$$
特别地，取 $n=L_0$ 及截面 $[-L_0,L_0]^2$，下述任一条件足以推出普通自由立方体精确中心的每个聚点平移不变。

* 方括号中两积分的和为 $o(\sqrt{D\log n})$。
* 对 $a=0,1$ 分别有
  $$
             \int_{1/n}^1\overline H_a(t)\,\frac{dt}{t}=o(D).           \tag{2}
  $$

确实，第二条由 Cauchy 给第一条。第一条给 $d_{L_0}=o(\log L_0)$，由单调性可用[半整数采样](../ising-ii/prism/sampling.md)，取 $r_{L_0}=\lfloor L_0/4\rfloor$。立方体另两轴相同。与[端场双积分](../ising-ii/cavity.md#柱端双积分只需留下弱场段)相比，既不用测一端延伸而另一端不延伸的图，也不用比较不同强度的两个端场。这一改动用到了柱长可调。

## 移动切口

将转移除以 $\lambda$，记为 $U$。对非负非零端向量 $f$ 置
$$
       p_f(j)=\log\langle f,U^j f\rangle,\qquad
       v_f(j)=U^{j/2}f\,e^{-p_f(j)/2}.
$$
在正整数长度上 $p_f$ 凸且不增，$v_f$ 是单位向量。两个端向量 $f,g$ 之间记
$$
       M_j(f,g)=-2\log\langle v_f(j),v_g(j)\rangle\ge0.
$$
因核严格正，内积严格正。对整数 $1\le k<j$，将 $\langle f,U^j g\rangle$ 的切口放在偏离中点 $k/2$ 的位置，Cauchy 给
$$
       p_f(j)-p_f(j+k)
          \le M_j(f,g)+p_g(j-k)-p_g(j).                               \tag{3}
$$
故任取 $f_0=\Omega,f_1,\ldots,f_K=b$，及长度 $j_i=j_*+ik$，$j_*\ge1$、$j_K+k\le n$，逐次以 $f_i,f_{i-1}$ 为 $f,g$ 得
$$
            k d_n\le \sum_{i=1}^K M_{j_i}(f_i,f_{i-1}).                \tag{4}
$$
这里 $p_\Omega$ 恒为零，左侧用 $p_b$ 的凸性。特别地，不必将 $M_j^{1/2}$ 当作满足三角不等式的距离。

## 同强实场的曲线

记 $b_0=b,b_1=\Omega$，$f_a(t)=e^{tX_L}b_a$，其中 $X_L$ 只按一个截面的构形取值。先沿 $a=1$ 将 $t$ 从零增到无穷，再沿 $a=0$ 将 $t$ 从无穷降回零。对每个正整数 $j$，由平移相同的两端作混合微分，
$$
            \left\|\frac{d v_{f_a(t)}(j)}{d\log t}\right\|^2
                       =H_a(j,t)\ge0 .                               \tag{5}
$$
$t\to\infty$ 时两支的单位向量有同一个极限。事实上 $b_a$ 都连续且严格正，对 $\Omega$ 用首向量方程。以各自的一范数归一，两个端向量乘截面参考测度都弱收敛到全为 $e_X$ 的点质量。两端的内积由 $U^j$ 的连续严格正核计算，故同支或异支在各自 $t\to\infty$ 时的单位向量内积都趋一。这也允许在 (3)、(4) 中取以此点为分点的极限，因为 $M_j,p_f(j)-p_f(j+k)$ 均与端向量的正比例无关。

[同轴协方差界和端场角代价](../ising-ii/center.md#两面加场和自由端的交比)及[强场端点估计](../ising-ii/cavity.md#强场端点的额外衰减)对 $n/2\le j\le n$ 给
$$
  H_a(j,t)\le B_a(j,t)\le \min(St,2\beta D),\qquad
             H_a(j,t)\le C D/t\quad(t\ge1).                           \tag{6}
$$
对无限延伸先施于有限图再取极限即可。

以下在各支用 $\lvert d\log t\rvert$ 作正测度。在 $t<1/n$ 取权 $w_a(t)=\sqrt{S t}$，在 $t>1$ 取 $w_a(t)=\sqrt{D/t}$，在中间取
$$
       w_a(t)=\sqrt{\overline H_a(t)}+\sqrt D/\log n .
$$
则 $W=\sum_a\int w_a(t)\,dt/t$ 不超过 (1) 方括号的常数倍，且 $W\le C\sqrt D\log n$。将整条曲线按此权分为 $K=\lfloor n^{3/4}\rfloor$ 个等长段，以分点为 $f_i$。取
$$
 k=\left\lfloor \frac{n}{8K}\right\rfloor,\qquad
 j_* \text{ 在 } [\lceil n/2\rceil,\lfloor 3n/4\rfloor]\cap\mathbb Z
                                             \text{ 上均匀}.
$$
对充分大 $n$，(4) 的长度条件成立。每段在 $v(j_i)$ 上的实际弧长 $\ell_i$ 由 (5) 积分求得。由 (6)，$\sqrt{H_a(j_i,t)}\le C(\log n)w_a(t)$，从而
$$
       \max_i\ell_i\le C(\log n)W/K
                  \le C n^{-1/4}\log^2 n=o(1).
$$
所以 $M_{j_i}(f_i,f_{i-1})\le C\ell_i^2$，因为单位向量的内积为一减弦长平方的一半。另一方面 $\mathbb E_{j_*}H_a(j_i,t)\le C w_a(t)^2$ 在各段均成立，故
$$
 \left(\mathbb E_{j_*}\ell_i^2\right)^{1/2}
 \le \int_{\text{第 }i\text{ 段}}
          \sqrt{\mathbb E_{j_*}H_a(j_i,t)}\,\lvert d\log t\rvert
 \le C W/K .
$$
将 (4) 取平均，使用 $kK\asymp n$，便证 (1)。

## 同强处的三点式

压强测量时暂让右端强度为独立变量 $s$，左端保持 $t$，令 $K_{AB}=\langle Y_A Y_B\rangle$。整体旋转给 $\langle X_L\rangle=t K_{LL}+s K_{LR}$。对 $s$ 求导后令 $s=t$，用两端对称性得
$$
 \boxed{\quad
     H_a(j,t)=\tfrac12\,\frac{d}{d\log t}B_a(j,t)
                    + t^3\operatorname{Cov}(Y_L^2,X_R).
 \quad}                                                               \tag{7}
$$
因此 (2) 中的积分恰为
$$
 \frac{\overline B_a(1)-\overline B_a(1/n)}2
    +\frac1n\sum_{\lceil n/2\rceil\le j\le n}
                 \int_{1/n}^1 t^2\operatorname{Cov}(Y_L^2,X_R)\,dt .
$$
当 $m_\beta=0$ 且正方截面的边长与 $n$ 同阶时，由[体增压的上界](../center-plane/tilt-cost.md#三同强实场只剩一个三点积分)第一项已为 $o(D)$。在这种情形下，只需将第二项从上控制到 $o(D)$，不用绝对值。对一般 $N\ge5$ 未证此式的所需小量。已有[三点半正定式](../embedding/association/response.md)控制的是 $-\operatorname{Cov}(Y_L Y_R,X_R)$ 以及相应的极化，不能将 $Y_R$ 单独换成 $Y_L$。直接把 (6) 的一致上界用于 (1)，仍只有 $n d_n=O(D\log^2 n)$。
