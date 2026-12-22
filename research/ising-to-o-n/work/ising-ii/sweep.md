# 平移平均的圆周扫掠与尺度平均预算

设热迹和自由内区满足[本页的前提](thermal.md)。沿用[圆盘斜率](disk.md)中的 $\mathscr S$ 和 $\bar\sigma$，写
$$
 D(r)=\mathscr S(D_r),\quad
 H(r)=D(r)-\pi\bar\sigma r,\quad
 F(r)=rD'(r)-D(r),\qquad
 C(r)=D'(r)/\pi-\bar\sigma(2r).
$$
下文不把 $D$ 用作相对熵。可用普通导数。事实上，在正半径处，固定有界微小半径邻域内只有有限多格点能进入切圆盘，任一非零格点落在给定圆盘边界上的法向集合为零测，故[切点公式](disk.md)中的方向积分连续。

## 结论

常数可随固定模型变化。对 $m\ge1$ 有
$$
 \sum_{j=0}^{m-1}\sup_{2^j\le r\le2^{j+1}}
 \left([H(r)]_++[-F(r)]_+\right)\le C_0 m. \tag{1}
$$
并且对 $1\le r\le R$，
$$
\begin{aligned}
 &C(r)\ge0,\qquad H(r)\le C_1(1+\log r),\\
 &H(R)-H(r)\ge -C_2(1+\log R)^2\log(R/r),\\
 &\int_1^R C(s)\,ds\le C_3(1+\log R)^3.
\end{aligned} \tag{2}
$$

这些是 [Ising II 的圆盘余项、导数和接触积分](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/unique-cft-lean/output/UniqueCFT/Lattice/SweepIsing.lean) 的较弱版本。式 (1) 不排除稀疏尺度有大峰值。式 (2) 的积分上界尚比所需的单次对数多两个对数因子。

## 等半径圆盘的运动

令 $n_\theta=(\cos\theta,\sin\theta)$，记
$$
 h(r,n)= S(B_{r,n}\cup\{0\})-S(B_{r,n}),
 \qquad B_{r,n}=(D_r-rn)\cap\mathbb Z^2.
$$
由[切点公式](disk.md)，$D'(r)=r\int_0^{2\pi}h(r,n_\theta)d\theta$。$h$ 对 $n$ 为偶函数，非负性也由相反切圆盘互不相交及弱单调性得到。

半径 $r$ 的开圆盘中心沿光滑曲线 $c(u)$ 运动。已有区域中每个首次进入扫过集合的格点，对熵的贡献至多为以接触法向 $n$ 计算的 $h(r,n)$。因为此刻的切圆盘内部各点在稍早时都已进入，使用条件熵单调性即可。平移平均后，单位参数的新增成本因此至多为
$$
 r\int_0^{2\pi} (c'(u)\cdot n_\theta)_+ h(r,n_\theta)\,d\theta . \tag{3}
$$
具体可把所有进入时刻用 $(u,\theta)\mapsto c(u)+r n_\theta$ 的面积公式计数，取正号速度的 Jacobian。切触、端点和同时进入的事件不妨舍去零测平移。最后一项对本文的线段、圆弧可直接核实，每对格点同时触边时，圆心需在至多两个确定的相对位置上，允许圆心再沿弧滑动仍只有平面零测。因 $h\ge0$，把重复进入也计入右侧没有问题。

沿直线方向 $v$ 走长度 $L$，扫过图形与宽 $2r$ 的长方形只差两个端帽。除以 $L$ 取极限，
$$
 \sigma_v(2r)\le r\int_0^{2\pi} (v\cdot n_\theta)_+ h(r,n_\theta)\,d\theta.
$$
取均匀方向平均，$(v\cdot n)_+$ 的平均为 $1/\pi$，得 $C(r)\ge0$。结合[全角条带率](angle.md)即得 (2) 的余项差下界。

## 一次整圆运动

这里对[三分之四圆扫掠](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Entropy/SweepLoop.lean)作一个定向安排。圆心走半径 $2r$、逆时针的圆。第一个起始短弧取角 $[-\pi/4,\pi/4]$，第二个与之相反。两者都从短弧的终点再向前走半个圆，称短弧和长弧扫过的区域为 $P_1,P_2$ 和 $Q_1,Q_2$。于是
$$
 Q_1\cup Q_2=D_{3r}\setminus D_r,\qquad
 Q_1\cap Q_2=P_1\cup P_2
$$
至多相差零测边界。后一式是因另两段相反的四分之一短弧各自扫出的区域也互不相交。$P_1$ 的水平坐标均大于 $(\sqrt2-1)r$，$P_2$ 的均小于其相反数，故它们在**固定格子方向**上已有直条带间隔。由[局部块估计](thermal.md)，$I(P_1:P_2)\le C_4$，此处取共同平移平均。

两段新增半圆恰走完整圆一次，对 (3) 的法向速度正部沿该圆积分等于 $4r$，与法向无关。故
$$
 \mathscr S(Q_1)+\mathscr S(Q_2)-\mathscr S(P_1)-\mathscr S(P_2)\le 4rD'(r).
$$
次模性及上述交并关系给出
$$
 D(3r)+D(r)\le4r D'(r)+K(r),
 \qquad K(r)=C_4+E(D_r,D_{3r}). \tag{4}
$$
[长条切口估计](rate.md)已给出
$$
 k_j:=\sup_{2^j\le r\le2^{j+1}}K(r),\qquad
 \sum_{j=0}^{m-1} k_j\le C_5 m .
$$
还知 $k_j\le C_6(1+j)$。这里的 $E$ 取共同平移平均，所用上界对平移一致。

## 推向较大尺度

置 $f(x)=D(e^x)/e^x$，$u(x)=f'(x)$。$f$ 有界，$u$ 在 $x\ge0$ 也有界。事实上 $D'(r)/r$ 不增，故 $D'(r)\le2D(r)/r$，而[圆盘面积律](area.md)控制后者。式 (4) 化为
$$
 u(x)\ge\frac34\int_0^{\log3} u(x+t)\,dt-\tfrac14 e^{-x}K(e^x).
$$
取负部迭代，因 $(3/4)\log3<1$，有界余项消失。乘上 $e^x$ 后得
$$
 [-F(e^x)]_+\le\tfrac14\sum_{n\ge0}
     \int K(e^{x+t})\,d\mu^{*n}(t),
 \qquad d\mu(t)=\tfrac34 e^{-t}\mathbf1_{[0,\log3]}(t)\,dt .
$$
$\mu$ 总质量为 $1/2$，$n$ 次卷积支撑在 $[0,n\log3]$。对每个固定 $t\ge0$，将 $x$ 限制在第 $j$ 个二进对数区间，右移后最多触及两个有正长度的区间，其上确界由对应的两个 $k$ 之和支配。按 $0\le j<m$ 求和至多为 $C(1+m+t)$。对卷积和积分即得 (1) 中关于 $F$ 的断言。

由 (2) 所用的[圆盘斜率极限](disk.md)，$f(x)\to\pi\bar\sigma$，所以
$$
 H(e^x)\le\int_0^\infty e^{-t}[-F(e^{x+t})]_+\,dt .
$$
同一求和给 (1) 余下部分和 $H(r)$ 的逐点对数上界。最后
$$
 \pi\int_1^R C(s)\,ds=H(R)-H(1)+\pi\int_1^R[\bar\sigma-\bar\sigma(2s)]\,ds
$$
配合 (1) 和全角条带率即得 (2) 的最后一式。
