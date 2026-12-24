# 不齐次鞍点的临界内估计

研究推导，待复核。把[有限图的约束鞍点](../../../ising-to-o-n/work/dimer-hit/cubic/saddle.md)用于三维内点问题。这里不限制边界数据同向，也不要求解的平移不变性。[球面模型的应用](boundary.md)不用固定图的渐近展开。

写 $U=\mathcal L^{-1}$，$\mathcal L=6I-A$，$A$ 为三维最近邻邻接阵，$G_0=U(0)$。$Q_R$ 是最大范数盒，$|\cdot|$ 是欧氏范数。常数可依赖 $b$ 所在的固定正紧区间，假设该区间含 $G_0$。

## 工具

有限集上固定正对角 $r_i$ 和对称耦合 $J_{ij}\ge0$，$J_{ii}=0$。存在唯一的正定阵 $T$ 使
$$
               T_{ii}=r_i,\qquad T^{-1}=D-J
$$
对某个对角阵 $D$ 成立。取 $\log\det T+\operatorname{tr}(JT)$ 的唯一最大点即得。**各 $T_{ij}$ 逐项随 $r,J$ 不减。**

确实 $T\ge0$（逐项），写 $P=(T^{\circ2})^{-1}$，$q_{uv}(i)=T_{iu}T_{iv}$。由[逐项平方保逆 $M$ 矩阵](../../../ising-to-o-n/work/dimer-hit/cubic/saddle.md#逐项平方保逆-m-矩阵)及其中的几何平均论证有 $Pq_{uv}\ge0$。微分逆阵，再用 $T^{\circ2}$ 可逆消去 $D$ 的导数，得到
$$
 \partial_{r_i}T_{uv}=(P q_{uv})_i,\qquad
 \partial_{J_{ab}}T_{uv}
 = T_{ua}T_{vb}+T_{ub}T_{va}-2q_{uv}^{\mathsf T}P q_{ab}.
$$
第二式按无向边微分。以非负权 $Pq_{uv}$ 对 $T_{ia}T_{ib}$ 用 Cauchy，因 $q_{aa},q_{bb}$ 是 $P^{-1}$ 的列，最后的内积不超过 $\sqrt{T_{ua}T_{va}T_{ub}T_{vb}}$，即证。

特别在三维有限诱导子图上 $J=bA$，$\sup r_i\le 1+\delta$，$\delta\ge0$ 时，有
$$
       0\le T_{ij}\le
       \frac{U(i-j)}{G_0}+C\big(\delta+(b-G_0)_+\big).             \tag{1}
$$
将各对角增至 $1+\delta$，补无边点后增边到任意大周期盒，并把 $b$ 增至 $b'=\max(b,G_0)$。由唯一性，新阵为 $(b'\mathcal L_{\rm per}+t I)^{-1}$，$t>0$ 使其对角为 $1+\delta$。盒趋于无穷时 $t\to0$，否则对角的子列极限严格小于 $G_0/b'\le1$。除去零模，傅里叶和趋于 $U(i-j)/b'$，原点附近半径 $\epsilon$ 内的非零模总贡献一致为 $O(\epsilon)$。用对角求出零模的贡献即得 (1)。

反向只需在某个内盒 $Q_\ell$ 上 $r_i\ge1-\epsilon$。若 $\epsilon+|b-G_0|$ 足够小，删去出盒边，在盒内比较
$$
                T^-=\frac1b(\mathcal L_{Q_\ell}+t I)^{-1},
      \qquad \sqrt t=C_1(\epsilon+|b-G_0|)
$$
的 Dirichlet 逆。它的耦合相同，对角至多为 $U_t(0)/b$，这里 $U_t=(\mathcal L+t I)^{-1}$。用 $G_0-U_t(0)\asymp \sqrt t$（傅里叶积分）取足够大的 $C_1$，则各对角至多 $1-\epsilon$。$U-U_t$ 是正定核，故一致为 $O(\sqrt t)$。从距离边界至少 $\ell/2$ 的点出发，出盒时格林核至多为 $C/\ell$，由最大值原理得
$$
       T_{ij}\ge U(i-j)/G_0-C(\epsilon+|b-G_0|+1/\ell)
            \qquad(i,j\in Q_{\ell/2}).                              \tag{2}
$$
若 $\epsilon+|b-G_0|$ 不小则增大常数即可。

## 带误差的向量解

在 $Q_R$ 上给定 $B=D-bA>0$（正定），$T=B^{-1}$ 及实 Hilbert 空间值列 $h$。设 $a_j=|h_j|^2\le1$，并且
$$
  T_{jj}\le1-a_j+\delta,\qquad
  |(Bh)_j|\le\eta\quad (j\in Q_{R-1}),\qquad
  0\le\delta\le1,\quad\eta\ge0.                                      \tag{3}
$$
则
$$
 \boxed{\quad
   \sup_{j\in Q_{R/2}}a_j\le C\big(R^{-1}+(b-G_0)_++\delta+
                                           (R\eta)^{2/3}\big).
 \quad}                                                              \tag{4}
$$
若 (3) 的第一式还反向成立（右边改为 $1-a_j-\delta$），由 (1)、(2) 也得到
$$
       \sup_{i,j\in Q_{R/4}}\big|T_{ij}-U(i-j)/G_0\big|
             \le C(R^{-1}+|b-G_0|+\delta+(R\eta)^{2/3}).            \tag{5}
$$

先在以待估点为原点、半径 $L=\lfloor R/2\rfloor$ 的欧氏球内最大化
$$
                    a_i d_i,\qquad d_i=(L^2-|i|^2)/L .
$$
令 $i$ 为最大点，$d=d_i$，$a=a_i$。若 $d$ 有界或 $a=0$ 已得所求。否则取 $r=\lfloor d/16\rfloor$，对 $|z|\le r+1$，
$$
       a_{i+z}\le Ca,\qquad
       (a_{i+z}+a_{i-z})/2\le a(1+C |z|^2/d^2).                    \tag{6}
$$
这是因为 $d_{i\pm z}=d-|z|^2/L\mp2i\cdot z/L$，两分母均可比于 $d$，平均后一次项抵消。

取偶的光滑截断 $\psi$，在单位球外为零，在半球径内为一。置 $\varphi_j=U(j-i)\psi((j-i)/r)/G_0$。由[格林核及差分界](../../../ising-to-o-n/work/phase-diagram/diagonal.md#二未截断的核)，
$$
 \varphi_i=1,\qquad
 \sum_j\varphi_j^2\le Cr,\qquad
 \sum_{jk}(\varphi_j-\varphi_k)^2\le G_0^{-1}+C/r,\qquad
 \sum_{jk}|j-i|^2(\varphi_j-\varphi_k)^2\le Cr.
$$
边和每条无向边计一次，最后一式任选端点均成立。未截断能量为 $1/G_0$，由 $\mathcal L U=\delta_0$ 或 Fourier 公式得到，截断处梯度 $O(r^{-2})$。

用点值的能量不等式和逐边恒等式，
$$
 \begin{aligned}
  a&\le T_{ii}\langle\varphi h,B(\varphi h)\rangle\\
   &=T_{ii}\left[
     b\sum_{jk}(\varphi_j-\varphi_k)^2 h_j\cdot h_k
                  +\sum_j\varphi_j^2 h_j\cdot(Bh)_j\right]\\
   &\le (1-a+\delta)\left[b a(G_0^{-1}+C/d)+C\eta d\sqrt a\right].
 \end{aligned}
$$
首步对 $B^{-1/2}e_i$ 和 $B^{1/2}(\varphi h)$ 用 Cauchy。末步先用 $(a_j+a_k)/2$，再把边关于 $i$ 反射，用 (6) 和带二次权的能量。除去 $a$ 得
$$
         a\le C\left(d^{-1}+(b-G_0)_++\delta+\eta d/\sqrt a\right).
$$
若末项占主导则 $a\le C(\eta d)^{2/3}$。否则只保留前三项即可。原点的 $a_0$ 至多为 $ad/L$，证毕。二次项抵消使此处不损失对数。

## 无穷格点的唯一性

设全格实对称半正定核 $K$ 满足 $K_{ii}=1$ 和
$$
                 (D-G_0 A) K=I
$$
于所有点，$D$ 为任意实对角。则必有 $K_{ij}=U(i-j)/G_0$。特别不需 $K$ 的非负性。为证，取协方差为 $K$ 的同一族中心高斯变量 $Z_j$，记 $Y_i=D_i Z_i-G_0\sum_{j\sim i}Z_j$。于是 $\langle Y_i,Z_j\rangle=\delta_{ij}$，$\langle Y_i,Y_j\rangle=(D-G_0 A)_{ij}$。限制到任意盒时后一 Gram 阵 $B$ 正定。各 $Z_j$ 投影到盒内 $Y$ 的线性张成，所得 Gram 阵为 $B^{-1}$，残差 $h_j$ 在内点满足 $Bh=0$，且 $T_{jj}=1-|h_j|^2$。应用 (4)、(5) 后让盒趋大即可。
