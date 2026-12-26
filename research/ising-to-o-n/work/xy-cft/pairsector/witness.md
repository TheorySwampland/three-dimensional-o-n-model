# 一枚实磁向量见证局部时间片

**实空间判据，研究推导待复核。** 只用[强局域磁代数](../modular/local.md)及其上游的谱、局域性。允许任意所述磁聚点。对开集 $S$，记
$$
        E(S)=\overline{M(S)_{\rm sa}\Omega}^{\ \mathbb R}.
$$
它也是 $S$ 内全体形式自伴磁多项式作用真空的实闭包。本文中的距离用原 Hilbert 范数，不需要磁词长度的一致上界。

## 只看一次向量已经足够

取实 Gevrey 磁窗，$X=\phi^a(f)$ 采用其自伴实现。假设 $S$ 和 $\operatorname{supp} f$ 有一只共同的严格类空外球 $D$，例如二者都有界。则
$$
         \boxed{\quad X\Omega\in E(S)
                      \quad\Longleftrightarrow\quad
                     X\text{ 从属于 }M(S).\quad}                   \tag{1}
$$
特别不必先知道 $X$ 的高次幂作用于真空有怎样的实投影。

反向由有界谱截断。正向对任意 $V\in M(S)'$ 有
$$
                \langle X\Omega,V\Omega\rangle
                                     =\langle\Omega,V X\Omega\rangle .
$$
由实逼近可直接取极限。对 $A,B\in M(D)$，把 $A^*V B$ 代入。因 $X$ 与 $A,B$ 强交换，就有
$$
             \langle X A\Omega,V B\Omega\rangle
                                    =\langle A\Omega,V X B\Omega\rangle .
                                                                    \tag{2}
$$
$M(D)\Omega$ 是 $X$ 的图核心。确实先在稍小球中用真空循环性作 Hilbert 范数逼近，再对平移时间作共同的小光滑平均。因支持余量，这些平均仍为 $M(D)$ 的有界算子作用真空。固定平均核得到各能量图范数的收敛，然后撤去平均即能在这些图范数中逼近 $\mathcal D_\infty$ 的每个向量。[磁场的图界与本质自伴性](../modular/local.md#两端留白)给所称核心。故由 (2) 先读伴随域，得 $VB\Omega\in\operatorname{Dom}X$ 及 $XVB\Omega=VXB\Omega$，再用核心传至整个域。对 $V^*$ 同理，得 (1)。

## 仅在一点缩窗

固定 $\epsilon>0$，令 $S=\{|t|<1,\ |x|<4\}$，$p=(1+\epsilon,0)$。取任一实紧支 Gevrey 近似恒等 $f_n$，积分一，支撑趋于原点，$L^1$ 范数有界。若
$$
 \boxed{\qquad
          \liminf_n\operatorname{dist}
              \big(\phi^1(f_n(\,\cdot-p))\Omega,E(S)\big)=0 ,
       \qquad}                                                      \tag{3}
$$
则 $M(S')$ 包含 $p$ 的一个开邻域的磁代数，其中
$S'=\{|t|<1+c,\ |x|<4(1+c)\}$，$0<c<\epsilon$ 任取。确实选实现下极限的实向量逼近。将两边同时平移 $a$，$|a|<c/2$，误差不变，近似向量落在 $E(S')$。对 $a$ 作任意实光滑紧支权积分，误差至多乘权的一阶绝对范数。左端在原 Hilbert 空间收敛到以该权为窗、在 $p$ 附近的一枚磁向量，因为卷积在测试拓扑收敛。对实 Gevrey 权用 (1)，再用内部旋转取得第二个颜色，故得所称包含。这里要求 (3) 的**绝对**误差趋零。除以集中窗的磁范数后趋零尚不足以作上述传递。

因此在有伸缩律时，只要一枚位于顶面以外的点满足 (3)，就能用[第一接触点](advance.md#一个加长量足够)取得全部双锥时间片。无伸缩律时，可在每个趋零的小柱尺度要求同一个相对位置和同一个 $c$；只要有一列这样的尺度即可，因为第一接触点只需一只足够小的柱。反过来，若已有全部双锥时间片，则每个 $0<\epsilon<3$ 和每一尺度都有 (3)，且充分大 $n$ 时距离严格为零。确实在 $1+\epsilon$ 与 $4$ 之间取双锥半径即可。

## 距离的两种实读法

以实内积看，$\operatorname{dist}(\xi,E(S))$ 可用 $S$ 内自伴磁词与 $\xi$ 的全体实 Gram 矩阵求得。若用对易代数，则同一数值为
$$
     \sup_{\substack{V\in M(S)'_{\rm sa}\\ \|V\Omega\|\le1}}
                                   |\Im\langle\xi,V\Omega\rangle| .
$$
这里 $S$ 有非空内部和严格类空外球，所以真空循环且分离。由 Tomita 算子的图，两个自伴真空向量空间互为辛补。具体地，$E(S)$ 是 Tomita 算子 $\mathcal S$ 的固定实空间，$E(S)+i E(S)=\operatorname{Dom}\mathcal S$。与 $E(S)$ 配对为实等价于属于 $\mathcal S^*$ 的固定空间，后者由对易代数的 Tomita 算子给出。再乘 $i$ 即为普通实正交补。故这两种读法都能直接用于 (3)。
