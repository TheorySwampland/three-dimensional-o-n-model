# 小开角的两项误差同时求和

**原格定理，研究推导待复核。** 对自由 XY 的 $\beta_\chi$，把[单个角段的远臂不等式](arm.md)接到 Ising II 的[单肩误差](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Loop/ForceSolo.lean)与[开角加倍的差](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Selection/PotentialAdvance.lean)。保留角带内的上确界，一起求和，无须先对时间作无穷卷积。

## 误差

令 $A_c$ 表示[支撑角在 $[0,c]$ 的肩](column.md#量和界)，取 $0<\lambda\le\lambda_0=10^{-6},\ r=e^t$，记
$$
 \begin{aligned}
    W_c(t,\theta)&=r^2\sin\theta\,[h(D_r,z_\theta)-p(A_c,z_\theta)],\\
    U_\lambda(t)&=\int_0^{\lambda/4}
           [W_{\lambda/2}(t,\theta)-J_\infty(r,\theta)/2]\,d\theta,\\
    D_\lambda(t)&=\int_0^{\lambda/4}
           [W_{\lambda/2}(t,\theta)-W_{\lambda}(t,\theta)]\,d\theta .
 \end{aligned}
$$
有 $0\le D_\lambda\le U_\lambda$。事实上 $A_{\lambda/2}\supset A_\lambda\supset T_{r,\infty}$，其中[直臂](sweep.md#直臂)向负水平延长。$p$ 反单调，且 $p(A_\lambda,z)\le h(A_\lambda,z)\le h(T_{r,\infty},z)$。此处不必对无限区域假设单侧和双侧的熵增量相等。

以 $I_k=[2^{-k-1}\lambda_0,2^{-k}\lambda_0]$，$\ell=\log2$，$F_\lambda$ 为[远处读数](arm.md#角段远处与直臂)。则
$$
 \boxed{\qquad \int_0^{N\ell}
       \sum_{k\ge0}\sup_{\lambda\in I_k}
                   [U_\lambda(t)+F_\lambda(t)]\,dt
                  \ \lesssim\ P_N\qquad (N\ge1). \qquad}            \tag{1}
$$
代价 $P_N$ 沿用[平均矩形](mean.md#共同的尺度代价)。同一上界包括 $D_\lambda$。这些上确界可测。对任意带内角度，沿较小的角度逼近时，公共积分区间内的 $W_{\lambda/2}$ 只会增大，遗漏的小段由单点界控制。$F_\lambda$ 对 $\lambda>0$ 连续。故可仅取可数稠密集和端点。

## 平均选择角段的下端

写 $U_{\lambda,\xi}$ 为将 $U_\lambda$ 的积分上端改为 $\xi\lambda$，$1/4\le\xi\le1/3$。同样修改 $L_{\lambda,b}$，将其角段改为 $(b,\min(2b,\xi\lambda)]$，记为 $L_{\lambda,b,\xi}$。对 $b\le\xi\lambda$，[远臂局部式 (4)](arm.md#对数时间)及[双臂估计 (1)](column.md#量和界)都保持。前沿只用弧在 $[0,\lambda/2]$ 内、$b\le\lambda/3$。在选择向前的直臂时仍有 $w-\theta\ge\lambda/24>\lambda/128$。

有逐个半径的不等式
$$
     U_{\lambda,\xi}(t)\le
         2\int_0^{\xi\lambda} L_{\lambda,b,\xi}(t)\,\frac{db}b
               +C\int_0^{\xi\lambda}\theta^{1/12}J_\infty(r,\theta)\,d\theta .
                                                                    \tag{2}
$$
给定 $\theta$，对 $\tau\in(1/2,1)$ 均匀取 $b=\tau\theta$。将 $W_{\lambda/2}$ 在 $P$ 处分成两项。含 $h(P)-p(A_{\lambda/2})$ 的部分取正部后用 $\sin\theta\le\theta$。换序后因 $d\tau=db/\theta\le db/b$，给出第一项。另一项是
$$
          r^2\sin\theta\,[h(D_r,z_\theta)-h(P,z_\theta)]
          \le\frac{\sin\theta}{\sin\phi}\,J_\infty(r,\phi)/2,
      \qquad \phi=\theta-(\tau\theta)^{13/12}/100 .
$$
固定 $\tau$ 后作 $\theta\mapsto\phi$ 的变量替换。$\phi\ge0.99\theta$，$\phi'$ 与 $\sin\phi/\sin\theta$ 都在 $[1-C\theta^{1/12},1]$ 内并远离零，且上端只会减小。扣除原来的 $J_\infty/2$ 后即得 (2)。不要求角密度的连续性。

因此在[时间卷积](arm.md#角段远处与直臂)有限时，$0<\alpha\le1/8$，有
$$
 \bar U_\lambda
     \lesssim \lambda^{1/4-3\alpha/4}\bar V+\lambda^{2/3}\bar E
          +\bar F_\lambda
          +K_\alpha*\left(t\mapsto
             \int_0^{\lambda/4}\theta^{1/12}J_\infty(e^t,\theta)\,d\theta\right).
                                                                    \tag{3}
$$
可直接将这一式用于 $\bar D_\lambda$。

## 移到角带内的上确界

先细分每个 $I_k$ 为三个相同对数长度的区间 $[a,2^{1/3}a]$。对其中所有 $\lambda$，
$$
         U_\lambda\le U_{a,1/3},\qquad F_\lambda\le2^{1/3} F_a .
$$
第一项用 $W_{\lambda/2}\le W_{a/2}$，大角的积分区间仍包含在 $[0,a/3]$ 内，补入的被积函数非负。每个 $a$ 的 (2) 中第二项对固定 $\theta$ 最多出现 $O(1+|\log\theta|)$ 次，与 $\theta^{1/12}$ 相乘有界。所有 $F_a$ 对固定 $\theta$ 的权之和至多为 $\sum_{a\le128\theta}a/\theta\lesssim1$。这两项因此都可以用[直臂积分 (1)–(2)](sweep.md#直臂)统一处理。

最后用[远臂局部式 (4)](arm.md#对数时间)，沿 $-\ell\le x\le N\ell$ 积分，从而覆盖 $[0,N\ell]$ 中每一点整段长 $\ell$ 的平移。每个 $a$ 引入的 $F_a$ 的系数按 $b$ 积分后仍有界，且有
$$
 \int_0^{N\ell}\!\!\int_0^{a/3} L_{a,b,1/3}(t)\frac{db}b\,dt
  \lesssim\left(a^{2/3}+a^{1/4}\right)P_{N+1}
          +\int_{-\ell}^{(N+1)\ell} F_a(t)\,dt .
$$
这里单位臂用 $\int_0^{(N+1)\ell} E(t)\,dt\lesssim P_{N+1}$，双臂一项用[小半径及其余尺度的和 (2)](column.md#量和界)，再负一层由单点界吸收。按 $a$ 求和，$P_{N+1}\lesssim P_N$，即得 (1)。
