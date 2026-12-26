# 四维任意铁磁外接下的有符号投影逐点比较

**研究推导，待复核。** 把[平方模夹逼](../centerstep/sandwich.md)推广到读出第一块的**完整向量**。任意指定的第一块方向会将其余各点的第一块模长向小处推，这里用的是给定第一块方向全对齐后的格条件。再缩进一段，四维模型可读三个指定的正交轴，保留每个点各轴的符号。

## 两块的结论

在任意有限零场铁磁 $O(d)$ 图中，$d=2,3,4$，取公共部分 $D$，所有外接边只触及 $B\subset D$。取 $C\subset D\setminus B$，记
$$
       k=\inf_{f|_B=1,\ f|_C=0}
                        \sum_{ij\in E(D)}J_{ij}(f_i-f_j)^2,
                         \qquad K=\pi^2 k/8 .
$$
取正交分解 $\mathbb R^d=E\oplus E^\perp$，两块维数均为一或二。写
$$
      s_i=(\sqrt{r_i}\,u_i,\sqrt{1-r_i}\,v_i),\qquad
          X_i=\sqrt{r_i}\,u_i .
$$
$u_i,v_i$ 为各块单位方向，一维块用两个符号。对任意零场铁磁外接记 $X_C$ 的边缘密度为 $p$，参考律是各单点球面投影先验之积。取 $e\in E,\ e'\in E^\perp$ 的单位向量。用 $p_e,p_{e'}$ 表只在 $D$ 上取原边、在 $B$ 全体固定相应单位向量后的同一边缘密度。另记 $\bar p_e=(p_e+p_{-e})/2$。则
$$
      \boxed{\qquad
          e^{-2K}\le p/\bar p_e,\ p/p_{e'}\le e^{2K}.
           \qquad}                                                  \tag{1}
$$
事实上将得到更具体的 $p_e\le e^K p$ 及 $p_{e'}\ge e^{-K}p$。所以对任意两种外接及其任意概率混合，$X_C$ 密度比在 $[e^{-3K},e^{3K}]$ 中。各密度在闭球乘积上取连续版本。

## 给定任意方向后外部的平方模

固定全图的 $r$，两块角独立，第一块边强为
$J_{ij}\sqrt{r_i r_j}$，第二块为 $J_{ij}\sqrt{(1-r_i)(1-r_j)}$。给定 $r_C$，再在第一块固定 $u_C=\xi$。用 $\mathbf e$ 表 $C$ 上全体固定为 $e$。令 $H_\xi(r)$ 为第一角图在 $u_C=\xi$ 的边缘密度，按每点单位方向的均匀律计。在任一第一块角边强 $a_{ij}$ 上，
$$
     \partial_{a_{ij}}\log\frac{H_\xi(r)}{H_{\mathbf e}(r)}
       =\langle u_i\cdot u_j\mid u_C=\xi\rangle_r
                 -\langle u_i\cdot u_j\mid u_C=\mathbf e\rangle_r
       \le0 .                                                       \tag{2}
$$
两维用[任意角度与全对齐比较 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)。一维同样可用双副本。在两个符号积分中一份全正钉扎，另一份任意钉扎，把各点的两个符号写成半和 $a_i$ 与半差 $b_i$。给定哪个非零后，未固定的非零量为独立先验符号，固定位置的非零量都是 $+1$。两份作用之和为 $2\sum J_{ij}(a_i a_j+b_i b_j)$，因此两非零量乘积的期望非负。两份边读数之差为 $2(a_i b_j+b_i a_j)$，给出 (2)。同法可将任意额外同向正场写成与一个固定正点之间的边。

给定 $r_C$ 和 $u_C=\mathbf e$ 后，其余 $r$ 仍满足 FKG 格条件。第一块的非固定角受到同向非负场，故对数角配分的各强度一阶及混合二阶导数非负，由 Ginibre 或 Griffiths 得到。第二块是普通零场，按 $r_i,r_j$ 求异点混合偏导时两个负号同时出现。结合逐点 Beta 先验即得格条件。由于从 $\mathbf e$ 改为 $\xi$ 的密度比正比于 $H_\xi/H_{\mathbf e}$，由 (2) 它逐坐标不增。所以
$$
       \mathcal L(r_{C^c}\mid r_C,u_C=\xi)
                 \ \preceq_{\rm st}\
       \mathcal L(r_{C^c}\mid r_C,u_C=\mathbf e).                   \tag{3}
$$
右侧还随固定的 $r_C$ 逐坐标随机不减。确实把 $r_C$ 也作变量，上述全对齐后的格条件仍成立，固定到固定的边则直接给非负混合偏导。对零或一的端点用有限图连续性即可。

## 两个同向场的夹逼

在 $B$ 分别取
$$
               W_e=\exp(t\sum_{i\in B}s_i\cdot e),\qquad
               W_{e'}=\exp(t\sum_{i\in B}s_i\cdot e'),\qquad t\ge0.
$$
给定全图 $r$，由 (2) 同样的比较对场强积分，有
$$
        \mathbb E[W_e\mid r,u_C=\xi]\le
                         \mathbb E[W_e\mid r,u_C=\mathbf e] .
$$
右侧随全部 $r$ 不减，因场强、边强都不减，且同向场下角读数对强度单调。另一方面 $\mathbb E[W_{e'}\mid r,u_C=\xi]$ 不读 $\xi$，随全部 $r$ 不增。对二者分别用 (3)，再令固定的 $r_C$ 全部升至一，得到
$$
    \begin{aligned}
         \mathbb E[W_e\mid X_C]&\le
                           \mathbb E[W_e\mid s_C=\mathbf e],\\
         \mathbb E[W_{e'}\mid X_C]&\ge
                           \mathbb E[W_{e'}\mid s_C=\mathbf e].
    \end{aligned}                                                   \tag{4}
$$

两份 $W$ 的无条件均值相同，记为 $w_t$。由[两组正源的混合压强](../../../ising-to-o-n/work/os/vector/angle.md#两组正源的混合压强)，在 $C$ 给无穷强正场、$B$ 给强度 $t$ 的同向场时，混合增压非负；在正交方向时非正。这两种对数配分之差至多 $K$，因为可取角速度 $f$ 在 $C$ 为零、$B$ 及外部为一，以 $\pm\pi f/2$ 旋转取平均，正弦项相消。故
$$
      1\le \mathbb E[W_e\mid s_C=\mathbf e]/w_t\le e^K,\qquad
      e^{-K}\le \mathbb E[W_{e'}\mid s_C=\mathbf e]/w_t\le1 .
$$
代入 (4)，令 $t\to\infty$，固定 $B$ 后外接与内部断开，得 $p_e\le e^K p$ 和 $p_{e'}\ge e^{-K}p$。

最后，对任意只看 $X_C$ 的非负测试，从 $B=e$ 的积分作上述正反旋转，两个结果相应于 $B=e',-e'$，在 $X_C$ 上同律。分别从 $B=e,-e$ 出发得到
$p_{e'}\ge e^{-K}\max(p_e,p_{-e})$。反过来从 $e'$ 旋到 $\pm e$，得 $\bar p_e\ge e^{-K}p_{e'}$，这里必须保留平均，因为 $p_e,p_{-e}$ 在指定 $X_C$ 上未必相等。又 $p_{-e}\le e^K p$ 与 $p_e$ 同证。故
$$
       e^{-K}\bar p_e\le p_{e'}\le e^K\bar p_e,\qquad
       e^{-K}\bar p_e\le p\le e^K p_{e'} .
$$
遂得 (1) 和两种外接的比较。

## 再读一根轴

在四维模型中取中间区域 $C'$，其中外接只触及 $B'\subset C'\setminus C$，$C\subset C'\subset D\setminus B$。令
$$
       K_1=\tfrac{\pi^2}8\kappa_D(B,C'),\qquad
       K_2=\tfrac{\pi^2}8\kappa_{C'}(B',C).
$$
这里 $\kappa$ 是开头定义的能量下确界。先在 $C'$ 读前两根轴的有符号坐标 $X$，再在 $C$ 读第三根轴的有符号坐标 $Y$。对任两种零场铁磁外接，其联合密度满足
$$
     \boxed{\quad
          e^{-3(K_1+K_2)}
           \le\frac{dP_{X_{C'},Y_C}}{dQ_{X_{C'},Y_C}}
           \le e^{3(K_1+K_2)} .
          \quad}                                                     \tag{5}
$$
先对前两轴应用 (1) 两种外接的结论。给定 $X_{C'}$ 后再固定各自图中其余的前两轴，隐藏部分是普通零场圆周，$C'$ 上的固定边强为 $J_{ij}\sqrt{(1-r_i)(1-r_j)}\le J_{ij}$。在此图上用二维情形的 (1)，读第三轴除以当地余模的值。给定 $X_{C'}$ 后余模已知，可再按两图各自的外部数据积分，因此第二份条件密度比的对数绝对值至多 $3K_2$。两次相乘即得。忘掉 $X_{C'\setminus C}$ 仍成立。三维和二维可分别一次读两轴和一轴。

## 用在更高维的一份记录上

设 $N\ge5$。在公共部分 $D$ 读取前 $N-4$ 根轴的有符号坐标 $z$。对余下四维，分别在 $C'$ 和 $C$ 读两轴和一轴，新增记录记为 $U$。对任意两种零场铁磁外接，
$$
     \boxed{\qquad
       \left|\log\frac{dP_{z_D,U}}{dQ_{z_D,U}}-
              \log\frac{dP_{z_D}}{dQ_{z_D}}\right|\le3(K_1+K_2).
            \qquad}                                                  \tag{6}
$$
确实再固定带外的 $z$，四维图的边强为原值乘两点余模，按 (5) 比较后再平均即可。因而在深处可以同时读到 $N-1$ 根指定的正交轴。该比较也允许对 $U$ 再施加任意同一个概率通道。

(6) 中的两种记录有不同支撑。若更换最先读出的 $N-4$ 根轴，就改变了在外层保留的坐标。本页没有给出读全四个隐藏轴后的同阶密度比，也未估计最后一根轴的逐点符号改动。
