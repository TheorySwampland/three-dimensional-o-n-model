# 平方根密度的角动能与真面条件协方差的幂尾

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。设 $X$ 是时间零整面，$Y_i$ 是切向位置 $i\in\mathbb Z^2$ 的时间一自旋，$m_i=E[Y_i\mid X]$，$C_{ij}=\operatorname{Cov}(Y_i,Y_j\mid X)$ 为实二阶块。记 $\epsilon\in(0,1)$ 是[普通磁幂](../../large-charge/magneticpower.md)中的一个增益，即
$$
              G(x)=E[s_x\cdot s_0]\lesssim (1+|x|)^{-1-\epsilon}.
$$
以下不设柱曲率、磁场极限或条件混合上界。

## 结论

任取 $0<\eta<\epsilon$，有
$$
   \boxed{\quad
       \sum_{j:\,|j-i|_\infty\ge r}
                      E\|C_{ij}\|_{\rm HS}^2 \ \le\ C_\eta r^{-\eta},
                          \qquad r\ge1 .
      \quad}                                                         \tag{1}
$$
这是[整层平方和](../smoothing/square.md)在紧贴镜面一层的定量尾估计。还可将第一处 $Y_i$ 放在任意正高度，常数相同。第二处保留时间一。

对时间 $\ge R$ 的任何二阶可积读数 $F$，置 $u=E[F\mid X]$。对时间零任意预定的 $O(R^2)$ 个点组成的 $I$，有
$$
       \boxed{\quad \|\,|\nabla_I u|\,\|_s
                    \le C_{s,\delta} R^{-\delta}\|F\|_2,
      \quad 1\le s<2,\qquad
      0<\delta<\frac{\epsilon}{4+\epsilon}
                  \min\left(\tfrac12,\tfrac2s-1\right).
       \quad}                                                        \tag{2}
$$
特别是 $I$ 可以覆盖整个同尺度面片。先证明平方根态上的插值，再在同一侧的一点预测上使用。

## 任意有界上侧插入的动能

先在时间反射对称的大自由盒内计算。$J$ 为时间零的 $l$ 个位置，$l\ge1$，所有角用概率 Haar 测度。写 $\pi$ 为整层密度，$\Omega=\sqrt\pi$。设 $F$ 只用**开**正半盒，$|F|\le1$，$f=E[F\mid X]$。以下也允许 $F$ 依赖 $X$ 中 $J$ 以外的角。用[半图表示](../screen/boundary.md#半图归一化)，
$$
      \Omega f = Z^{-1/2}\int e^{B}F\,d\sigma_+ ,
$$
其中 $B$ 为上半盒的指数，时间零层内边只计一半，$Z$ 为全图配分。令
$$
  W_j=-\partial_j^2 B-(\partial_j B)^2,\quad
  D=\sum_{j\in J}(-\partial_j^2-EW_j),\qquad
  W=\sum_{j\in J}(W_j-EW_j) .
$$
$\partial_j$ 是对 $X_j$ 的角导数，$EW_j$ 总在**原图**计算。任意整数 $k\ge1$ 及固定 $1\le p<\infty$，有
$$
   \left\|\frac{D^k(\Omega f)}{\Omega}\right\|_{L^p(\pi)}
           \le C_{k,p} l^{k/2}.                                    \tag{3}
$$
事实上 $D(\Omega f)/\Omega=E[WF\mid X]$。逐次微分给
$$
  D^k(\Omega f)/\Omega=E[P_k F\mid X],\quad P_0=1,\qquad
  P_{k+1}=W P_k-\sum_{j\in J}
              (\partial_j^2 P_k+2\partial_j B\,\partial_j P_k).
$$
$W_j$ 是有界系数、至多四腿、支于半径一的偶磁多项式。按[中心化偶词和 (3)](../concentration/parity.md#以二点矩阵控制中心化和)，$\|W\|_p\le C_p\sqrt l$。确实可用 $C(1+|i-j|)^{-1-\epsilon}$ 上盖组间二点，其在切向平面上的平方行和有限，普通行和在 $l$ 个点上由 Cauchy 至多 $C\sqrt l$。

为核对其余项的计数，$P_k$ 为有界数量的下式之和，
$$
        W^a \prod_{\nu=1}^b \Big(\sum_{j\in J} V_{\nu,j}\Big),
        \qquad a+2b\le k .
$$
$V_{\nu,j}$ 支在 $j$ 的有界邻域且系数、次数、直径只依赖 $k,\beta_\chi$，可依赖附近位置是否在 $J$。实则一次微分落到 $W$ 或一个括号上，对固定微分位置只余有界多个近邻项。两次微分落在不同因子时，两者同时落在该位置的有界邻域内；对微分位置求和仅生成**一个**新括号。所微分的因子至少带一个单位的计数，故总计数最多增加一。另乘 $W$ 时亦只增一。这样由归纳得到该形式。每个括号直接付 $C_k l$，余下 $W^a$ 用上述高矩，条件 Jensen 给 (3)。

## 预测损失的插值

取 $f_0$ 为模至多一、只读零层 $J$ 以外位置的函数。设 $h=f-f_0$，$b=E|h|^2$。对任意 $0<\alpha<1$，
$$
        \boxed{\quad E|\nabla_J f|^2
                  \le C_\alpha\sqrt l\, b^\alpha .\quad}           \tag{4}
$$
确实 $D$ 在平面 Haar 空间自伴，故以任意大整数 $k$ 作谱插值，由 (3) 对 $f,f_0$ 都成立得到
$$
   |\langle\Omega h,D\Omega h\rangle|
       \le b^{1-1/(2k)}\|D^k(\Omega h)\|_2^{1/k}
       \le C_k b^{1-1/(2k)}\sqrt l .
$$
地态变换仅需在 $J$ 上分部积分，
$$
 E|\nabla_J h|^2=\langle\Omega h,D\Omega h\rangle
                     - E\!\left[ |h|^2\,\frac{D\Omega}{\Omega}\right].
$$
最后一项对 $F=1$ 用 (3)，取任意大 $p$，由 $|h|\le2$ 至多付 $C_p b^{1-1/p}\sqrt l$。$f_0$ 不随 $J$ 变，就有 (4)。

## 只读附近的面

令 $a=(n,i)$，$n\ge1$，$\vartheta a=(-n,i)$。在上节取 $F$ 为 $s_a$ 的一个实分量，$f_0$ 是给定 $|j-i|_\infty<r$ 那一片零层后的预测，记这片为 $S_r$。由反射及[任意真角表下的条件协方差](aperture.md#条件比较中的桥)，
$$
  b=E\operatorname{Cov}(F,\vartheta F\mid s_{S_r})
    \le \tfrac12\mu_{a,\vartheta a}(\gamma\cap S_r=\varnothing)
    \lesssim r^{-1-\epsilon}.                                       \tag{5}
$$
这里记 $\mu$ 为总质量 $G$ 的普通桥，最后一步取全格。事实上路径要经时间零面，若未命中 $S_r$，必先到达四张切向远面之一。关于任一该面另取反射，按[单面触及 (2)](../drift/image.md#不损失的方向)付两点，其中第二端关于该面另作镜像。镜像后切向间距为 $2r$，即有 (5)。有限图证明 (4) 时只需把 $b$ 取自由穷竭上极限，桥的紧性由同一处给出。

取 $J=\{j:r\le|j-i|_\infty<2r\}$，则 $\sqrt l\lesssim r$，故
$$
      \sum_{j\in J} E|\partial_j E[s_a\mid X]|^2
             \le C_\alpha r^{1-\alpha(1+\epsilon)} .               \tag{6}
$$
这里已合并两分量。取 $\alpha$ 充分接近一可令幂次低于 $-\eta$。这一步的余量来自严格磁幂及**居中后**动能的各阶矩；仅用边数估计动能会付出 $r^2$。

对固定的 $n,r$，各式从有限反射盒传到全格。说明条件微分一项。对任一固定的有界连续正侧局部测试 $U$，给定整面的预测二阶范数平方等于 $E[U\overline{\vartheta U}]$。有限盒和全格都如此，后者用[整面 Markov 性](../../ising-ii/plane.md)。因而可用同一个连续面柱函数在全格和最终所有大盒上同时逼近该预测至任意二阶精度，只须展开误差平方。对 $s_a,Y_j,s_a\otimes Y_j$ 分别使用，条件协方差的连续有界函数的期望也收敛。[一步角微分](../smoothing/slit.md#一步条件波动)正由这些量给出。

## 从切向分量取回整块

给定 $X$ 中第 $j$ 个角以外的全部数据。单点角记 $x$，$Y_j$ 的角记 $y$。给定 $x$ 后的正侧律由一份基准概率乘 $e^{\beta_\chi\cos(x-y)}$ 再归一。在有限盒可去掉该竖边取得基准律。因而对上述单分量 $F$，有
$$
      f(x)=\frac{\int F e^{\beta_\chi\cos(x-y)}d\nu}
                        {Q(x)},\qquad
      Q(x)=\int e^{\beta_\chi\cos(x-y)}d\nu .
$$
取 $c$ 为 $f$ 的 Haar 均值，$g=Q(f-c)$。$Q,Q^{-1},Q'$ 有一致上界，由圆的 Poincaré，
$$
                    \|g\|_{H^1}\le C\|f'\|_2 .
$$
在 $g$ 的积分中多插入 $e^{iy}$，则第 $k$ 个 Fourier 系数成为原来第 $k-1$ 个系数乘 $I_k(\beta_\chi)/I_{k-1}(\beta_\chi)$。此比至多 $C(1+|k|)$，直接比较第一类修正 Bessel 函数的正项级数和首项，见[转移估计](../../ward/flux/generator.md#一步逆转移)。由 Parseval，所得积分的二阶范数至多 $C\|f'\|_2$。除回 $Q$ 并减去 $(f-c)E[e^{iy}\mid X]$，便有
$$
       E\|\operatorname{Cov}(F,Y_j\mid X)\|^2\le C E|\partial_j f|^2 .
$$
这里先逐一固定其余角，以第 $j$ 个角对 Haar 密度的统一上下界转回真实律，再平均其余角。对 $F$ 的两个分量在 (6) 应用，按二进环带求和即得 (1)。逆向直接在条件协方差上取切向分量乘 $\beta_\chi$。

## 整张面片

还记 $\Gamma_I$ 为 $C_{ij}$ 在 $I$ 上组成的矩阵。令 $L=\max(2,\sqrt{|I|})$，把距离至多 $r$ 的部分用绝对行和，其余用 (1) 的平方和，则
$$
     \|\,\|\Gamma_I\|_{\rm op}\,\|_2
                    \lesssim_\eta r^2+ L r^{-\eta/2}
                    \lesssim_\eta L^{4/(4+\eta)},
            \qquad r=\lceil L^{2/(4+\eta)}\rceil .                 \tag{7}
$$
另一方面，[条件协方差高矩 (1)](plane-gradient.md)给任意固定 $p$ 阶的 $C_p L$ 上界。故任取 $1\le p<\infty$，有
$$
       \|\,\|\Gamma_I\|_{\rm op}\,\|_p\lesssim_{p,\delta'}
                   L^{1-\delta'},\qquad
       0<\delta'<\frac{\epsilon}{4+\epsilon}
                            \min\left(1,\frac2p\right).
$$
用二阶界同任意充分高的固定阶矩插值即可。由[一步角微分 (3)](../smoothing/slit.md#一步条件波动)，有
$$
  |\nabla_I u|^2\le C\|\Gamma_I\|_{\rm op}V,\qquad
  V=\operatorname{Var}((A^{R-1}q)(X_1)\mid X),\qquad
  EV\lesssim R^{-1}\|F\|_2^2 .
$$
这里 $A$ 为平稳正转移，$q$ 是 $F$ 给定第 $R$ 层后的预测移到第零层。取 $p=s/(2-s)$，对 $|\nabla_I u|^s$ 用 Hölder 即得 (2)。不能直接取 $s=2$，即使 $F$ 有界时 $V$ 取值在有界区间内，仍需排除 $V$ 集中在条件协方差算子很大的稀有事件上。[最大特征值的指数尾](maximum.md)已另由有限实场平移解决此问题，给出任意 $L^p$ 输入、$p>2$ 的二阶估计。
