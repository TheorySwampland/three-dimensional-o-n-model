# 镜像源倾斜下过根的平衡方向闭迹有一致半径幂尾

**研究推导，待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$。不假设磁场全格距极限。令 $x$ 在过格点反射 $\vartheta$ 的一侧，$b=\vartheta x$，到镜面距离为 $n$。可取坐标面或面对角面，距离用最大范数。先在对称自由穷竭图取[单份折叠](seam.md)的两套定向，$\alpha$ 在镜面不配对，$\eta$ 连镜面也平衡。在 $x$ 对 $\alpha$ 要求净出二，其余照旧。这是原物理流的 $x-b$ 源，按总量 $G(x,b)=\langle z_x\bar z_b\rangle$ 归一，记律为 $\mathbb P_*^x$。等价地，折叠真空重数按[放开后的方向比](balance.md) $r_x$ 倾斜，归一后 $\eta$ 在给定重数下仍为均匀平衡方向。

在 $\eta$ 方向逐点独立均匀配对入出半边。记 $E_l$ 为经过 $x$ 的**全部** $\eta$ 闭迹都留在 $x+Q_{l-1}$ 的事件。则存在 $c,C>0$，使
$$
 \boxed{\qquad
       \limsup_{\rm box}\mathbb P_*^x(E_l^c)\le C l^{-c}
           \qquad(1\le l\le n/8).
       \qquad}                                                       \tag{1}
$$
这里限制的是保留镜面平衡的 $\eta$ 方向，不能直接当作 $\alpha$ 方向在同一重数下的结论。

## 把近处闭迹放到两份独立流

对某个远点 $v$，在同一张未折叠图上取两份独立的 $x-v$ 物理流，均按各自总量归一。在合并的差方向 $\delta$ 上作均匀配对，记律为 $\mathbb P_v^\otimes$。仍用 $E_l$ 表差方向过 $x$ 的全部闭迹留在 $x+Q_{l-1}$。在任一含两侧邻域的有限反射图中有
$$
                 \mathbb P_*^x(E_l)\ge\mathbb P_b^\otimes(E_l).
                                                                         \tag{2}
$$
比的是**留在近侧**的闭迹概率，所以反射正性给的是所需的方向。

具体按[真空删环](../../ising-i/trace.md)披露过 $x$ 的所有闭迹，保留它们在另一方向的取向。对留在小盒中的每份披露记录 $\omega$，记在另一方向的净出量为 $2q$。令 $p_x=0$，在其余点按已读接合数作 Beta 削弱，未动点振幅为一。记
$$
     F_\omega=z^{x-q}
        \exp\!\left(\sum_{ij} J_{ij}(p_i p_j-1)
                                      \cos(\theta_i-\theta_j)\right).
$$
它只读严格近侧；$p_x=0$ 表示没有未披露副本再到 $x$。写 $d\rho(\omega)$ 为这些已读副本权、配对权及削弱积分的共同正测度，不含余图配分比。则
$$
 \begin{aligned}
   \mathbb P_*^x(E_l)&=\int_{E_l}
        \frac{\langle F_\omega\,\overline{\vartheta F_\omega}\rangle}
                        {G(x,b)}\,d\rho,\\
   \mathbb P_b^\otimes(E_l)&=\int_{E_l}
        \frac{|\langle F_\omega\,\bar z_b\rangle|^2}
                        {G(x,b)^2}\,d\rho .
 \end{aligned}
$$
确实折叠时近侧两套方向中，$\eta$ 的已读部分平衡，$\alpha$ 的已读部分为 $2q$，转回物理源就是近侧 $q$、镜侧 $-\vartheta q$。两侧余图同步削弱。独立双流中差方向的已读部分平衡，和方向为 $2q$，两份都去掉 $q$；各自的 $b$ 不在已读范围。两者的局部副本系数都是 $J_{ij}/2$ 及同一编号阶乘，配对只在一套平衡方向上读出，故 $d\rho$ 相同。还可将两份式子分别理解为合并后剩余边任意配对求和、再变回原物理方向。以 $z_x$ 为比较向量的反射 Cauchy 给 (2)。

## 改用较近的两个相同终点

在未折叠的两份流中，允许远点分别为 $u,v$。按同样的[过根闭迹 Gram 表示](../../embedding/association/difference-line.md#差方向有限圈的-gram-表示)，在全部过根闭迹的共同测度 $\rho$ 上有非负向量 $W_v$，满足
$$
   \|W_v\|_2^2=1,\qquad
   \mathbb P_v^\otimes(E_l)=\int_{E_l} W_v^2\,d\rho,\qquad
   \langle W_u,W_v\rangle
          \ge 1-\frac{C(2x-u-v)}{G(x,u)G(x,v)} .                     \tag{3}
$$
这里 $C(P)=\langle z^P\rangle$。第三式确切的等号须把内积中的两个向量分别乘 $p_u,p_v$。删掉这两个振幅只会增大，因为 $W_v$ 是非负的余荷配分比。右侧减去的正是当两端不同，差方向的 $v\to u$ 开迹经过 $x$ 的概率。各式可在有限图直接使用。

取 $u=x+\lfloor l^\delta\rfloor e_1$，$0<\delta<1$ 待定。对 $v=b$，取有限盒极限时有
$$
                  \frac{C(2x-u-b)}{G(x,u)G(x,b)}
                              \lesssim l^{-\delta\sigma}             \tag{4}
$$
对某个固定 $\sigma>0$。这是[实际两方向的四腿比较 (6)](../virial/signal.md#实际两个方向的版本)取一侧同点、较短腿长 $t\asymp l^\delta$。该文 (1)、(3) 使 $H_t^C/\Theta_t$ 有严格负幂，长腿没有额外损失。若已有全格距磁极限，也可直接用[单远端](../../large-charge/onefar.md)及二荷指数。由 (3) 得
$$
          \mathbb P_b^\otimes(E_l^c)
           \le 2\mathbb P_u^\otimes(E_l^c)
                      +4\frac{C(2x-u-b)}{G(x,u)G(x,b)} .           \tag{5}
$$

## 直接数远壳上的一次访问

对 $|w-x|=l$，给定两份 $x-u$ 的合计重数，差方向在所有点均匀平衡。令 $2m_z$ 为合计入射度，$b_\delta(x-w)$ 为在该底图差方向改为净出 $2x-2w$ 的计数与平衡计数之比。由[闭迹公式 (2)](balance.md#闭迹与连接)，
$$
 \begin{aligned}
    \mathbb P_u^\otimes(\text{有闭迹过 }x,w)
        &\le\tfrac12 \mathbb E_u^\otimes
                     [(1+m_x)(1+m_w)b_\delta(x-w)]\\
        &\lesssim \frac{C(2x-u-w)G(u,w)}{G(x,u)^2}.
 \end{aligned}
$$
第二步把差方向换源，和方向仍为 $2x-2u$，转回两份物理流即 $2x-u-w,w-u$。每个顶点的有界次度数只付常数，由[固定荷重数矩](../../switch/visit/mark.md#余荷固定时的边占用矩)。普通 Wick 给 $C(2x-u-w)\le2G(x,u)G(x,w)$。

用[临界磁二点上界](../../large-charge/magneticpower.md) $G(z)\lesssim(1+|z|)^{-1-\eta_0}$，$\eta_0>0$，及[临界下界 (2)](../../infrared/scale.md#结论与临界点) $G(x,u)\gtrsim l^{-2\delta}$。对 $O(l^2)$ 个 $w$ 求和即有
$$
                  \limsup_{\rm box}\mathbb P_u^\otimes(E_l^c)
                                    \lesssim l^{-2\eta_0+2\delta}.
$$
取 $0<\delta<\eta_0$，结合 (2)、(4)、(5) 即得 (1)。所有换源和反射在有限图上作出，只在使用给定位置的点态界时取自由极限。
