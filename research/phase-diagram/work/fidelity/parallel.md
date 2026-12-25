# 平方行和很小的匹配仍可能有无界的负混合响应

研究推导，待复核。最后尝试把[平行键判据 (2)](matching.md#结论)从小的非对角平方点积行和直接推出。若忘掉三维几何，单靠这个小量做不到，甚至匹配中所有边等强、去掉测试扰动后整图只用两种固定的弱耦合也不行。下例的两个公共端度数发散，不能用来否定该判据中真正需要的三维格子情形。

## 图及结论

固定 $1/20<s<\beta<1/2$，以
$$
     r(t)=I_1(t)/I_0(t),\qquad \rho=r(\beta),\qquad \eta=r(s)
$$
记单键点积。$I_n(t)$ 是 $e^{t\cos\theta}$ 的第 $n$ 个 Fourier 系数。$0<\eta<\rho<1$，严格性由单键余弦的方差得到。

取两点 $a,b$，用 $n$ 条内部不交的等长链并接，每链长度 $L$。令 $k=\lfloor\sqrt L\rfloor$，在每链的中间五分之一均匀排放 $2k$ 条标记键，使键间距至少 $c\sqrt L$。前 $k$ 条归第一组，后 $k$ 条归第二组。所有标记键用 $s$，其余用 $\beta$。写 $E_1,E_2$ 为两组，$E=E_1\cup E_2$，
$$
     t_L=\rho^{L-2k}\eta^{2k},\qquad
          n=\left\lfloor\frac{z}{2t_L}\right\rfloor ,
$$
其中 $z>0$ 固定且充分大。令 $F=G(a,b)$，$D_H=\sum_{e\in H}\partial_{J_e}$。则
$$
 \boxed{\begin{aligned}
    F&>1/2,\qquad D_E F>0,\qquad
                  \frac{-D_{E_1}D_{E_2}F}{D_E F}\ge c_s k,\\
   \sup_{e\in E}\sum_{f\in E\setminus\{e\}}\sum_{u\in e,v\in f}
                 G(u,v)^2 &\longrightarrow0 .
 \end{aligned}}                                                     \tag{1}
$$
常数也可依赖所取 $z$。因点积至多为一，第一式也保证仍在全图恢复为 $\beta$ 后点积的一半以上。若要求 $F$ 本身趋零，在 $a,b$ 外面各接一段只有一端与原图相连的长链，取两链末端为测点即可。原内部边缘不变，$F$ 和各阶测试导数同时乘两段单链点积的乘积。

## 两点响应

先将两组标记强度分别改为 $s+\xi/k,s+\zeta/k$。记 $b_j(t)=I_j(t)/I_0(t)$，在固定紧区间内有 $b_j(t)\le r(t)^j$，由[整数荷的对数凹](../../../ising-to-o-n/work/os/terminal.md#两个方向的比较)用于单键即得。积分一条链的全部内点，略去只依赖于强度的因子，对两端角差 $u$ 给权
$$
 H_L(u)=1+2\sum_{j\ge1}B_j\cos(ju),\qquad
 B_j=b_j(\beta)^{L-2k} b_j(s+\xi/k)^k b_j(s+\zeta/k)^k .
$$
在 $|\xi|,|\zeta|\le1$，$B_j\le B_1^j$，且 $B_1=O(t_L)$。以下收敛都允许对 $\xi,\zeta$ 各取至多一次导数。确实 $|\partial_t\log b_j(t)|\le C_s(1+j)$，由 $I_j'=j I_j/t+I_{j+1}$ 和系数比不超过一。故 $j\ge2$ 的级数及所需导数均为 $O(t_L^2)$。令 $c=r'(s)/r(s)>0$，就有
$$
   2n B_1\longrightarrow z e^{c(\xi+\zeta)},\qquad
           H_L(u)^n\longrightarrow
                    \exp\{z e^{c(\xi+\zeta)}\cos u\}
$$
一致于角差。由积分比，改动后的 $F$ 趋于 $r(z e^{c(\xi+\zeta)})$。在 $\xi=\zeta=0$，因此
$$
 \frac{D_E F}k\to 2c z r'(z),\qquad
 \frac{D_{E_1}D_{E_2} F}{k^2}
      \to c^2(z r'(z)+z^2r''(z)).
$$
右边第二项为负，只须取 $z$ 充分大。具体地，在密度正比于 $e^{z\cos u}$、$-\pi\le u\le\pi$ 的角下，$r'$ 和 $r''$ 分别是 $\cos u$ 的方差和三阶中心矩。令 $v=\sqrt z\,u$，由 $2u^2/\pi^2\le1-\cos u\le u^2/2$ 及支配收敛，$z(1-\cos u)$ 的前三阶矩趋于标准正态平方除以二的相应矩。故 $r(z)\to1$，$z^2r'(z)\to1/2$，$z^3r''(z)\to-1$，得到所需严格符号。

## 非对角平方行和

给定 $a,b$ 的角后，各条链独立。一段长 $l$ 的链在归一掉逐边常数后给端角差的密度是 $1+O(\rho^l)$，由 $b_j\le\rho^j$ 即得，常数与端角无关。故标记键任一端的条件自旋均值模至多 $C\rho^{2L/5-2}$。同一条链上两处相距 $l$ 的标记端点，用三段密度相乘再归一，条件点积绝对值至多 $C(\rho^l+\rho^{2L/5-2})$。不同链上用一次条件独立。于是 (1) 末行至多
$$
           Ck\rho^{c\sqrt L}+C n k \rho^{8L/5-8}=o(1).
$$
即使上界一律用整图强度 $\beta$，同一计算仍然适用。这里有大量内部几乎不相关的平行通道。公共两端的有效作用已进入单键点积接近一的范围，两组测试同时改变它，产生负的混合导数。在三维实心盒中是否能排除相同量级的负贡献仍待解。
