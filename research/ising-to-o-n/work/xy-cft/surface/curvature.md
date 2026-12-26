# 两个可见的守恒流迫使每个整数荷的严格凸性

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$ 的一条非高斯共形磁场子列，$1/2<h=\Delta<1$。磁场按 $Z=(\Phi^1+\mathrm i\Phi^2)/\sqrt2$ 归一，$G(z,w)=\langle Z(z)\bar Z(w)\rangle=|z-w|^{-q}$，$q=2h$。假设[应力的自旋二读数](../stress/diagonal.md) $B>0$ 以及[内部流的自旋一读数](../pole/current.md) $B_J>0$。二者各只用四磁腿。

在磁词生成的径向空间，记荷 $k$ 的谱底为 $L_k$，$L_0=0$，$L_1=h$，$L_{-k}=L_k$。则

$$
              \boxed{\qquad
                    0<L_{k+1}+L_{k-1}-2L_k\le1
                             \qquad(k\ge1).\qquad}                  \tag{1}
$$

每荷的最低层都是单重标量初级本征态，且与本荷余谱的间隙至少为上述二阶差。未要求全格距极限、热迹、二点局部平方可积或任何真高荷格点律。两个可见性条件尚未在原模型上无条件证明。

关键是在[实色近对](color.md)给出的单边微分恒等式上再取一次外微分。改从**两枚普通磁腿互相靠近**读数，总能量五的非恒定角项只可能来自自旋二与自旋一的乘积。这绕过了[本荷通道的精确共振](resonance.md)。

## 取等时的一阶形式

由[应力与谱端](atom.md)及[底层单重](simple.md)，所有底层有原子，相邻的单腿转移非零。由[同号点裂消失](../kelvin/one.md)有 $L_2>2h$。若 (1) 的严格下界失败，由[荷凸性](../convex.md)可取第一个等号 $k\ge2$。以 $P,M,T$ 记荷 $k-1,k,k+1$ 的单位底层态，能量依次为
$$
                    p,\quad m=p+d,\quad t=m+d,\qquad d\ge h .
$$
这里只在端态字母中用 $T$，下文的应力写成 $\mathsf T$。两端放在零和无穷远。记

$$
 \begin{aligned}
 F_R(z,w)&=\langle R;Z(z)\bar Z(w);R\rangle \qquad (R=P,M,T),\\
 H_+(z,w)&=\langle P;Z(z)Z(w);T\rangle,\qquad
 H_-(w,z)=\langle T;\bar Z(w)\bar Z(z);P\rangle .
 \end{aligned}
$$

取
$$
 \tau=\log\frac{|z|}{|w|},\qquad b=\frac{z\cdot w}{|z||w|},\qquad
 f_R=\frac{F_R(z,w)}{G(z,w)},\qquad
 A=\frac{H_+(z,w)}{\sqrt2\,G(z,w)(|z||w|)^d}.
$$
各量是 $\tau,b$ 的函数。写 $f^-_R(\tau,b)=f_R(-\tau,b)=F_R(w,z)/G(z,w)$。$A$ 对 $\tau$ 为偶，且
$$
                  A=\frac{H_-(w,z)(|z||w|)^d}{\sqrt2\,G(z,w)} .
$$
这是径向伴随及交换两枚同号磁腿。具体地，先把 $|w|$ 化为一，关于单位球反演将 $|z|$ 变成 $|z|^{-1}$，再交换两腿并共同伸缩以恢复两半径。端能差 $2d$ 正好给所写的因子。

置 $u=(f_P+f_T)/2,\ v=(f_P-f_T)/2$。按[实色近对的单边导数](color.md#从两枚重叠到一层的导数)，[取等核及其第一变量导数](resonance.md)在对角上同时为零，因而

$$
 \begin{aligned}
   f_M f_M^- - u u^- + v v^- &= A^2,\\
   f_M^-\,\mathrm d f_M-u^-\,\mathrm d u+v^-\,\mathrm d v
                         &=A\,\mathrm d A+d A^2\,\mathrm d\tau .
 \end{aligned}                                                       \tag{2}
$$

为见第二行，取 $w$ 固定在单位球，核的两个自变量分别记 $z,z'$。除掉 $2G(z,w)G(z',w)$，因核及偏导同时为零不产生额外项。第一变量中 $H_+ /(\sqrt2 G)$ 是 $e^{d\tau}A$，第二变量中 $H_-/(\sqrt2 G)$ 是 $e^{-d\tau'}A'$。对第一变量求导后令 $z'=z$，便得到 (2)。在非共线处可独立改变 $\tau,b$，故所得确是一阶形式恒等式，可拉回到任意一对点的参数中。

对第二行取外微分，得
$$
       \mathcal W(f_M)-\mathcal W(u)+\mathcal W(v)
                   =d\,\mathrm d(A^2)\wedge\mathrm d\tau,\qquad
          \mathcal W(f)=\mathrm d f^-\wedge\mathrm d f .
                                                                    \tag{3}
$$
其中普通斜体 $d$ 始终是能量差，微分写作 $\mathrm d$。

## 对称短边与有界外向量

取 $e,n$ 为单位向量，$c=n\cdot e$，
$$
                   z=e+\rho n,\qquad w=e-\rho n ,
                 \qquad 0<\rho<1/8,\quad -1<c<1 .
$$
将 (3) 拉回到 $(\log\rho,c)$，$f^-$ 就是把 $c$ 改成 $-c$。也可只取 $-1<c<0$ 并在两点交换后使用谱展开。以下估计对任意固定的 $c$ 开区间内部紧片成立，所有大、小量同时允许一次 $\partial_{\log\rho}$ 或 $\partial_c$。

在 $e$ 附近的固定小球中，短边乘 $(2\rho)^q$ 后直接按 $D$ 的谱展开。两端 $R,R$ 或 $P,T$ 给出该小球外的有界反射向量。对相同端可用[相交两球 (4)](atom.md#两个反演同时换成平面)。说明不同端的情形。用归一化纯正簇及反演共轭近似两端。取小球面上一点为极点作 Möbius 换元，送此球面到平面，使零、无穷远在新图都是有限点且在该平面上的正交投影不同。只须避开穿过两端的轴。每个变形簇宽度为原来的固定倍，去掉线性部分后形状为固定点表加 $O(s)$，$s$ 为原宽度。由[单簇的平面界](congruent.md#单簇的球与平面)及固定形状邻域的[全同四簇界](congruent.md)，在新平面上用[另一垂直切面](buffer.md#两张正交切面)，得到两个端合成的反射范数一致有界。极限配对由两端的普通磁词极限给出，故有界外向量确实存在。

短边的球谐按 $P_\ell(c)$ 展开，$P_\ell(1)=1$。事实上绕 $e$ 的转动不变和磁腿对的轴对称给此展开。对中性非真空和荷二，所有能量至少为 $q>1$，见[中性隙](../pole/band.md#结论)及荷凸性。因此自旋 $\ell\ge1$ 的能量至少为 $\ell+1$，由[初级酉界及逐带后裔分解](../stress/radial.md#截能生成元)可知。真空的平移为零。每个自旋的最低允许幂取其精确能量原子后，余项是该幂的小量，直接用强谱极限，不需要谱隙。径导的能量因子及角导的转动因子可由固定一段空带控制，故同样的余量对上述导数成立。

## 唯一两种临界角项

写 $f_R=f_R^{\rm e}+f_R^{\rm o}$ 为 $c$ 的偶奇分解。以上谱界给出

$$
 \begin{aligned}
    f_R^{\rm e}&=1+g_R(\rho)
                  +\rho^3 C_R P_2(c)+o(\rho^3),&
                        g_R&=O(\rho^q),\\
    f_R^{\rm o}&= j_R(\rho)P_1(c)+O(\rho^4),&
                        j_R&=\rho^2 J_R+o(\rho^2).
 \end{aligned}                                                       \tag{4}
$$

这里 $g_R$ 为扣掉真空后的全部标量，$j_R$ 为全部自旋一，不把 $o(\rho^2)$ 的自旋一余部混进 $O(\rho^4)$。对于 $A$，两枚同号腿只含偶自旋，且
$$
      (|z||w|)^{-d}
            =\big((1+\rho^2)^2-4\rho^2 c^2\big)^{-d/2}
            =1+O(\rho^2).
$$
故有
$$
                A=g_*(\rho)+O(\rho^3),\qquad g_*=O(\rho^q).          \tag{5}
$$

两种非标量系数恰为

$$
                  J_R=4 B_J\, k_R,\qquad
                  C_R=\frac{16B}{3h}\,D_R ,                         \tag{6}
$$

$k_R,D_R$ 分别为该端的内部荷和伸缩能量。说明归一。用[反对称模板及通量 (2)](../pole/current.md#正交投影与通量)，在单位球面 $\langle R;J(e);R\rangle=\mathrm i B_J k_R e$。取 $Z(e+\rho n)\bar Z(e-\rho n)$ 的反对称部乘 $(2\rho)^q$，给 $-\mathrm i(2\rho)^2 n\cdot J(e)$ 的主项，故为第一式。对称部正是 $\Phi(e+\rho n)\cdot\Phi(e-\rho n)/2$。对任意对称无迹 $H$，用[六对模板及 Ward 归一 (1)、(7)](../stress/diagonal.md)，有

$$
 \begin{aligned}
    \langle R; H:\mathsf T(e);R\rangle
        &=-\frac{3D_R}{8\pi}\, H:ee^t,\\
    \langle R;W(H,e);R\rangle
        &=\frac{B D_R}{h}\, H:ee^t
          =\frac{C_R}{8}\sum_n w_n(H)P_2(n\cdot e)
          =\frac{3C_R}{16}\, H:ee^t .
 \end{aligned}
$$

第一行由球上伸缩通量为 $-D_R$ 及旋转、无迹性得到。把普通磁词上的两种通量等式传到 $R$，先用归一化纯荷词逼近，外向量一致界使模板强极限在单位球上可逐片一致传递，见[伸缩通量](atom.md#伸缩通量的矛盾)。伸缩能量均值趋于 $D_R$，内部荷始终为 $k_R$。这一步只用各自的**一次**守恒流插入。

## 外微分的五次项

以下读二形式在 $\mathrm d\log\rho\wedge\mathrm dc$ 前的系数，并将任意只依赖 $\rho$ 的函数记为 $a(\rho)$，各处可以不同。对 (4) 的任一实线性组合 $f$，相应地定义 $C_f,J_f$。因
$\mathcal W(f)=2\,\mathrm d f^{\rm e}\wedge\mathrm d f^{\rm o}$，
全部标量同全部自旋一相乘只出 $a(\rho)$，这是 $P_1'=1$ 的结果。标量余部与自旋三以上的乘积为 $O(\rho^{q+4})=o(\rho^5)$。故

$$
 \begin{aligned}
      \mathcal W(f)
       &=a(\rho)+2 C_fJ_f\rho^5
                   \big(3P_2(c)P_1'(c)-2P_2'(c)P_1(c)\big)
                                                    +o(\rho^5)\\
       &=a(\rho)-3 C_fJ_f\rho^5(1+c^2)+o(\rho^5).
 \end{aligned}                                                       \tag{7}
$$

另一方面，$\tau=2\rho c+O(\rho^3)$，由 (5) 有
$$
         A^2=g_*(\rho)^2+O(\rho^{q+3}).
$$
因此 $\mathrm d(A^2)\wedge\mathrm d\tau$ 的系数为 $a(\rho)+o(\rho^5)$。确实，标量同 $\mathrm d(2\rho c)$ 的乘积不依赖 $c$，余量为 $O(\rho^{2q+3}+\rho^{q+4})$。两处严格余量均只需 $q>1$。

在 (3) 中取两个平方不同的角参数的差，除以 $\rho^5$ 再送 $\rho\to0$。由 (7) 必有
$$
                C_M J_M-C_u J_u+C_v J_v=0 .
$$
然而取等给 $D_M=(D_P+D_T)/2$，内部荷也满足同一平均式，故前两项抵消。最后一项按 (6) 却为
$$
      \frac{16B}{3h}\,4B_J
              \frac{p-t}{2}\frac{(k-1)-(k+1)}{2}
             =\frac{64 B B_J}{3h}\,d>0 .
$$
矛盾。严格凸性得证。上界及余谱间距由[二阶行列式 (3)](determinant.md#谱底与第二个能量)给出。
