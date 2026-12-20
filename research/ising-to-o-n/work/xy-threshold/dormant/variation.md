# 远区正交不变读数的一荷变差无界

取[单轴振幅互奇](axis.md)的三维最近邻 XY 自由态。对任意 $\beta_\chi\le\beta\le\beta_m$，记 $s_j=(X_j,Y_j)^{\mathsf T}$，$G(b)=\langle s_0\cdot s_b\rangle$。对有界连续实或复柱函数 $F$，按分量定义
$$
                 \mathcal M(F)=\lim_{|b|\to\infty}
                       \frac{2\langle s_0s_b^{\mathsf T}F\rangle}{G(b)} .
$$
其存在性也见下文。$\mathcal M(1)=I$。若 $F$ 在共同正交变换下不变，则 $\mathcal M(F)$ 是标量阵，写作 $L(F)I$。此时 $L(F)=\lim_b\langle C_{0-b}F\rangle/G(b)$。

## 结论

记 $\mathcal D_R$ 为只依赖 $Q_R$ 外各点无向直线 $s_j s_j^{\mathsf T}$、在共同正交变换下不变的连续实柱函数的集合。则对每个固定 $R$，
$$
                 \boxed{\qquad
   \sup_{F\in\mathcal D_R,\ 0\le F\le1} L(F)=+\infty,\qquad
   \inf_{F\in\mathcal D_R,\ 0\le F\le1} L(F)=-\infty .
                 \qquad}                                           \tag{1}
$$
这是[二次谐波检测](../../embedding/association/harmonic-readout.md)的机制在本温带的一个用法。该文和[对齐盒判据](../box.md)使用正质量的有序分支，这里直接用[两色振幅的互奇性](axis.md#结论)，无需先判定任何冻结符号的有序分支。以下推导待复核。

## 对远端外腿统一估计

令 $t_j=Y_j^2$，$\sigma_j$ 是第一色 $X_j$ 的符号。设 $F$ 只读固定有限集 $B$，且 $0\in B$。对 $b\notin B$，$T$ 为任意连续振幅柱函数，有
$$
 \left|\frac{2\langle s_{0,k} X_b F T(t)\rangle}{G(b)}\right|
 \le C_B\|F\|_\infty
              \sum_{j\in B}\eta^X_{jb}\!\left[
                            \frac{|T|}{\sqrt{1-t_j}}\right].        \tag{2}
$$
事实上给定振幅后把 $s_{0,k} F$ 在两套有限符号表上展开为 Walsh 和，各系数至多 $\|F\|_\infty$。第二色的符号矩至多一。第一色的 $b$ 处符号必须与 $B$ 内某枚相连，故相应符号矩至多为
$\sum_{j\in B}\langle\sigma_j\sigma_b\rangle_t^X$。这个上界可在自由有限图按 Ising 开簇表示对 $b$ 所在簇作并集估计，再取极限。乘 $X_b$ 的振幅后转回 $\eta_{jb}^X$，用固定平移下 $G(j-b)/G(b)$ 有界即得 (2)。

在 $\eta^X_{jb}$ 下，$t_j$ 的单点密度相对于先验至多 $C(1-t_j)$。确实，[单窗比较 (3)](axis.md#振幅上的局部事实)的上界可保留一根第一色外腿及至少一条第一色入选边的振幅。于是 (2) 右端的倒数一致可积，$T=1$ 时给关于 $b$ 的一致有界泛函。对第二色交换坐标同理。故三角多项式的[远端极限](../separation.md#结论)由一致逼近推广到连续 $F$。对每个固定 $T$ 可在 (2) 中送 $b$ 远去，将 $\eta^X_{jb}$ 换成 $\eta^X_j$。

## 单个振幅检测器实现的矩阵

由[互奇检测](axis.md#结论)，在越来越远的有限窗内可选取连续 $D_n(t)\in[-1,1]$，使对每个固定 $j$ 都有
$$
   \eta^X_j(|D_n-1|)+\eta^Y_j(|D_n+1|)\longrightarrow0 .
$$
具体地，对有限多个第一色根各取一个递减检测事件，再取并集，利用每个第二色律对真空的随机支配，得到共同检测。有限窗的连续逼近只需相对于这有限多份概率，最后对 $j$ 作对角选取即可。

取 $t_j^\alpha=(Y_j\cos\alpha-X_j\sin\alpha)^2$，$D_n^\alpha=D_n(t^\alpha)$，以 $R_\alpha$ 记标准逆时针旋转矩阵。对每个固定 $F$，
$$
 \mathcal M(F D_n^\alpha)
       =\mathcal M(F) R_\alpha
             \begin{pmatrix}1&0\\0&-1\end{pmatrix}
                  R_\alpha^{\mathsf T}+o(1).                         \tag{3}
$$
只须在转过 $\alpha$ 的坐标中沿两列分别对 $T=D_n-1,D_n+1$ 用 (2)。误差对 $\alpha$ 一致，因为 $F$ 的支撑及上界不变，(2) 中的振幅分布在共同旋转后相同，倒数一致可积。

置
$$
 Z_n=\int_0^{2\pi} e^{2{\rm i}\alpha}D_n^\alpha\,
                          \frac{d\alpha}{2\pi},\qquad
 B=\frac12\begin{pmatrix}1&{\rm i}\\ {\rm i}&-1\end{pmatrix}.
$$
以 $Z_n$ 的相位取实部给 $|Z_n|\le2/\pi$。它只读无向直线，整体旋转 $\phi$ 使其乘 $e^{2{\rm i}\phi}$，关于第一轴反射使其共轭。由 (3)
$$
        \lim_n\mathcal M(F Z_n)=\mathcal M(F) B,\qquad
        \lim_n\mathcal M(F \bar Z_n)=\mathcal M(F) \bar B .
$$
每个固定 $n$ 时对角度积分与远端极限交换只用 (2) 给出的该有限窗上的一致上界。

## 交替使用

固定 $q\ge1$，选取 $2q$ 个支撑互相分离的远窗，置
$$
 W=\left(\frac\pi2\right)^{2q}
           \operatorname{Re}\!\left(
                   Z_{n_1}\bar Z_{n_2}\cdots
                   Z_{n_{2q-1}}\bar Z_{n_{2q}}\right).
$$
有 $W\in\mathcal D_R$ 且 $|W|\le1$。先送最外窗远去，依次向内取极限，得到
$$
        \lim_{n_1\to\infty}\cdots\lim_{n_{2q}\to\infty} L(W)
               =\frac12\left(\frac\pi2\right)^{2q}.
$$
因为 $B\bar B$ 是秩一正交投影，其实部等于 $I/2$。因此对每个 $q$ 可实际选出有限个窗使得 $L(W)$ 至少为该极限的一半，窗间距离可预定任意有限下界。取 $(1+W)/2$ 与 $(1-W)/2$ 就得到 (1)。

给定 $R$，同一论证表明对 $Q_R$ 外全部无向直线在共同正交群下的轨道记录 $\mathcal F$，
$$
 \lim_{|b|\to\infty}
       \frac{\mathbb E\left|\mathbb E[C_{0-b}\mid\mathcal F]\right|}
            {G(b)}=\infty .
$$
只需对每个预定下界先选取固定的 $W$，再送 $b$ 远去。若一开始把记录限于外部最近邻边的**无噪声点积**，仍有同一发散。事实上每个固定 $W$ 涉及的有限组点可在外部用有限片共边相接的单位方格连成一体。可沿外部格路铺方格，必要时将原始 $W$ 的支撑置于 $Q_{R+3}$ 以外。由[方格定角](../../infrared/sharpness/extension.md#方格确定角差)，这些点积几乎处处确定 $W$。

有噪观测下，条件均值保持非负，归一化后的一阶绝对矩恒等于一。上述论证不提供对噪声强度一致的反演；特别不能用逐个固定窗的逼近代替无穷多窗所需的统一估计。
