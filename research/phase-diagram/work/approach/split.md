# 把最强两轴分到不同圆周内

研究推导，待复核。$N=3,4$，有限图。最强轴为 $X,Y$，另一块是 $Z$ 或 $Z,W$。每条普通边活动强度 $\gamma_e\ge\kappa_e\ge0$，指数可含
$$
         \sum_i \left[u_i(X_i^2+Y_i^2)+t_i X_i\right],
                       \qquad u_i,t_i\ge0 .
$$
本页**不加被动实场**。条件角图有两种分法，合并 $X,Y$ 时控制主动响应的下侧，分开时控制上侧。

## 交叉的负号

对任意两个位置列表 $A,B$，令 $X_A,Y_B$ 分别是相应轴的乘积。则
$$
                    \operatorname{Cov}(X_A,Y_B)\le0 .             \tag{1}
$$
取 $X,Z$ 为第一块，$Y,W$ 或单独的 $Y$ 为第二块，条件于第一块整个平方半径表。两块的角分布条件独立。任一圆周块以较强轴作余弦轴，在半径 $r$ 给定后，角作用为
$$
    \sum_{ij} r_i r_j\left[
       \frac{\gamma_e+\kappa_e}{2}\cos(\varphi_i-\varphi_j)
       +\frac{\gamma_e-\kappa_e}{2}\cos(\varphi_i+\varphi_j)\right]
       +\frac12\sum_i u_i r_i^2(1+\cos(2\varphi_i))
       +\sum_i t_i r_i\cos\varphi_i .
$$
末项只在第一块。各谐波系数非负，圆周 Ginibre 给出主轴乘积的条件均值非负且随本块半径递增。条件角配分的对数对不同半径的混合导数也非负，由同一 Ginibre 及边项的显式导数。单轴块用 Griffiths 即可。对第一块平方半径变量，第二块的各对混合导数仍非负，故整表满足 FKG。两测试方向相反即得 (1)。这个分法沿用[两块振幅比较](../../../ising-to-o-n/work/os/vector/cluster.md#振幅单调差与正链权)，但各块内允许两根轴不同强。

## 空活动场上的一访上界

现在取 $t_i=0$。对非负窗 $f,g$ 记
$$
      K(f,g)=E X_f X_g,\quad a_i=X_i^2+Y_i^2,\qquad
                      A_i(f,g)=E X_f X_iY_gY_i .
$$
普通边 $e=ij$ 上有
$$
 \boxed{\begin{aligned}
      0\le\partial_{u_i}K(f,g)&\le 2 A_i(f,g),\\
      0\le\partial_{\gamma_e}K(f,g)
                &\le E X_f X_i Y_gY_j+E X_f X_jY_gY_i .
 \end{aligned}}                                                     \tag{2}
$$
第一行是对 $a_i$ 的响应，第二行也允许端点与 $f,g$ 重叠。确实活动平面转动不变，按实配对分解或四阶张量展开，右侧加上 $2\operatorname{Cov}(X_f X_g,Y_iY_j)$ 就是第二行的实际导数。第一行同理取 $i=j$。用 (1) 得上界。下界改按 $X,Y$ 为共同活动块，给定表后普通圆周 Ginibre，半径表 FKG，见[实际平面响应](../stream/cone.md#真响应)。两种分法都不需温区限制。

在[真实易面周期](double.md)的 $u_{\rm site}=0,h=0$，单点参数、普通边改成同种参数在所有点边上一起求导，有
$$
 \begin{aligned}
     0\le \partial_{u_{\rm site}} S+\partial_\gamma S
              &\le C\sum_x w_x\le C S^2\Theta(u),\\
     0\le \partial_{u_{\rm site}} E a_0+\partial_\gamma E a_0
              &\le C\sum_x p_x\le C\Theta(u)^2(\sqrt S+S^2/V).
 \end{aligned}                                                     \tag{3}
$$
第一行取 $f=g=\Sigma$ 后除以 $V$。第二行取 $f=g=e_0$，乘二。普通边的一枚近邻标签按[实标签移动](triangle.md#沿路长度的二阶矩)并回。末步分别用[两端估计](double.md)和[逐壳估计](shell.md)。

## 在最强平面加真实方向场

仍取周期模型，令 $t_i=t\ge0$，$\Delta_t$ 表当前场减去零场，$P(t)$ 为每点增压，$M=E_t X_0$，$z=X+\mathrm iY$。由 (1) 在场强上积分，$\Delta_t E Y_iY_j\le0$，包括 $i=j$。所以
$$
 \begin{aligned}
    0\le \partial_{u_{\rm site}} P(t)
                   &\le E_t z_0^2,\\
    0\le \partial_\gamma P(t)
                   &\le 3 E_t z_0 z_{e_1} .
 \end{aligned}                                                     \tag{4}
$$
下侧用活动块的条件圆周比较。具体地，给定活动平方表，场的配分比递增，且同一表上活动点积随 $t$ 不减。上侧只用活动零场的 $X,Y$ 二点相等。

若
$$
         |\kappa-\beta_*|+q+u_{\rm site}+t+L^{-1}\le u,
                   \qquad q,u_{\rm site},t\ge0 ,
$$
则 (4) 两个上界均至多 $C\Theta(u)M^2$。确实在活动平面添一个半径一的圆周点 $o$，只接活动边 $t$，不带被动坐标。由共同转动，
$$
       E[z_i\bar z_o]=M,\qquad
                E[z_i z_j\bar z_o^2]=E_t z_i z_j .
$$
照[外腿移入](../fieldpower/outer.md)用[真实图弱腿矩](../stream/packet.md#允许两种键强和被动场的外腿估计)。外端换成 $o$ 时，标记窗不含它。标签交换中的线段定位只在原格点使用，$o$ 可取同一定位核的纯圆周极限，因与它相接的被动键为零。$u_{\rm site}$ 在定位时只加入被动坐标的负平方，对数凹性保持。局部无外腿矩用场向平均后的同一熵比较。最后移动原格上的一枚标签时，额外的一条 $t$ 边有界，鬼点的度无需控制。故同一证明确给所述上界。

在真实活动零场的有序图上，不能由 (4) 反向以 $E_t z_0^2$ 控制单点响应。撤场后方向二荷可保留，而活动平面总平方在未选方向时已经有相同的平均值。本页也没有给出增加被动键时的同常数反向比较。
