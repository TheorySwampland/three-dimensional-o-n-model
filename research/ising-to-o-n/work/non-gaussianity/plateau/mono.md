# 磁二点的单次 Laplace 绝对可和

**研究推导，待复核。** 取[相对磁振幅](../arrival/radial.md#结论)的三维最近邻、固定有限 $N\ge2$、零场铁磁单位球面，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态先送热力学极限。写 $L=-\Delta_{\rm lat}$，$G(x)=\langle z_0\bar z_x\rangle,\ z=s^1+\mathrm i s^2$。保留前引文的 $R_j=2^j,D=L^2G,e_j,F_j,a_j,Q_j,\rho,M_j,\nabla M_j,c_\rho$。全篇不用 W 及磁振幅下界。

## 结论

令
$$
      U_j=\sum_{h\ge0}4^{-|h-j|} e_h^2,\qquad
      H_j=\sum_{h\ge0}\rho^{|h-j|} e_h^2,\qquad m_j=\nabla M_j/M_j .
$$
对任意固定紧环带 $0<c\le |x|/R_j\le C$，有
$$
            \boxed{\quad |LG(x)|\lesssim R_j^{-3}U_j .\quad}         \tag{1}
$$
特别 $\sum_x|LG(x)|<\infty$。还可把相对磁振幅的平方根误差加强成
$$
  \boxed{\begin{aligned}
         \nabla M_j&\asymp H_j ,\\
         |a_j-c_\rho M_j|+|F_j-2\pi a_j|+|Q_j+24\pi a_j|
                       &\lesssim H_j ,\\
         \frac{R_j G(\lfloor R_j y\rfloor)}{M_j}
                  &=\frac{c_\rho}{|y|}+O_{c,C}(m_j),
                                      \qquad c\le |y|\le C .
      \end{aligned}}                                                 \tag{2}
$$
故 $\sum_j|a_{j+1}-a_j|<\infty$。由[反射能量的绝对和](../summable/laplacian.md#结论)推出 (1) 和这个总变差界的部分只需该文的标量二点假设。

## 格点 Green 卷积中的抵消

先有 $\sum_x D(x)=0$。事实上在 $D$ 上插入半径 $r$ 的光滑大截断，恒等于一到半径 $r$，支于半径 $2r$。两次格点 Laplace 都移到截断，其高度 $O(r^{-4})$，与该环带的 $G$ 配对只得 $O(r^{-2})$。左边可用 $D$ 的绝对可和性。取 $K=L^{-1}\delta_0$，有
$$
              LG(x)=\sum_y [K(x-y)-K(x)]D(y).
$$
确实 $K*D$ 与 $LG$ 的差调和且趋零，故为零。用[格点 Green 核的分频](border.md#外点写成体积窗和小反射向量)，将格步差数取 $0\le k\le4$，分部积分七次，便得任意 $k$ 次格步差在 $|x|\asymp r$ 时为 $O(r^{-1-k})$。

对 $|y|\le |x|/8$，将 $K(x-y)$ 按 $y$ 的符号与坐标置换平均，记为 $\operatorname{Av}_y$。则
$$
         \left|\operatorname{Av}_y K(x-y)-K(x)\right|
                                   \lesssim |y|^4 |x|^{-5}.          \tag{3}
$$
为看清格点上的二次消去，记 $D_l$ 为第 $l$ 坐标的一维中心二阶差分，$E_l(t)$ 为沿此坐标正反各移 $t$ 步的平均。则
$$
   E_l(t)K(x)-K(x)
       =\tfrac12\sum_{|k|<t}(t-|k|)D_l K(x+k e_l)
       =\tfrac{t^2}2 D_l K(x)+O(t^4|x|^{-5}).
$$
第二步对 $D_l K$ 再用同一公式。三个方向相乘，两个二次改变量的积也只用四阶格步差，故符号平均的二次项恰为 $\tfrac12\sum_l y_l^2 D_l K(x)$。再对坐标置换平均得到 $-\tfrac16 |y|^2 LK(x)=0$。这证明 (3)。

因 $D$ 立方不变，可在卷积的内球用 (3)。在 $R_h$ 壳上用[离开原点的反射界](../summable/laplacian.md#离开原点的界)，有 $|D|\lesssim R_h^{-5}e_h^2$，允许将 $h$ 换成相差有界的下标，并把有界初段并入常数。故内球的贡献至多
$$
              C R_j^{-5}\sum_{h\le j+O(1)} R_h^2 e_h^2 .
$$
在远于 $2|x|$ 处用 $C/R_j$ 上控核差，得 $C R_j^{-1}\sum_{h\ge j-O(1)}R_h^{-2}e_h^2$。其余壳上对 $K(x-y)$ 的绝对和至多 $C R_j^2$。三项相加即 (1)。各壳再求和得绝对可和。

## 振幅和通量

沿[径向量换成轴值和横向通量](../arrival/radial.md#将径向量换成轴值和横向通量)的证明，用 (1) 替换该页 (7)。具体而言，径向量与紧支通量的差仍是 $O(R_j^{-2})$。比较紧支通量与 $F_j$ 时只需在 $h\ge j-O(1)$ 的壳上把一次范数 $O(R_j R_h^2)$ 的差势与 $LG$ 配对。比较轴值与紧支通量时用一次范数 $O(R_h^3 2^{-|h-j|})$ 的差势。故令
$$
                       T_j'=\sum_{h\ge0} 2^{-|h-j|}e_h^2 ,
$$
得到
$$
       |Q_j+24\pi a_j|+|F_j-2\pi a_j|
              \lesssim R_j^{-1}+\sum_h2^{-|h-j|}U_h\lesssim T_j'.
$$
此处 $e_0=1$ 吸收格点核替换的 $R_j^{-1}$ 误差。由于 $|Q_{j+1}-Q_j|\lesssim e_j^2$，也就有 $|a_{j+1}-a_j|+|F_{j+1}-F_j|\lesssim T_j'$。因此轴值的总变差有限。按[递减列的构造](../arrival/radial.md#递减列)，$M_j=M_j^0+F_j$，$\nabla M_j^0\asymp H_j$，$M_j^0=-(1+\rho)Q_j/(1-\rho)+O(H_j)$。$F_j$ 不增且 $T'_j\le H_j$，给出 (2) 前两行。用同一差势将轴点换到任意固定紧环带见[单步极限](../arrival/radial.md#单步下降趋零时的极限)，误差仍为 $O(T_j')$。这证明末行。

因为 $G=K*(LG)$，还有 $\lim_j a_j=(4\pi)^{-1}\sum_x LG(x)$。可对上面所用的紧支通量 $G(0,v)$ 直接分部，它等于 $\sum_x LG(x)\chi(x/R_j)$，其中 $\chi(0)=1/2$，而 $G(0,v)-2\pi a_j\to0$。特别是振幅趋零时 $LG$ 的绝对和中正负质量相等。
