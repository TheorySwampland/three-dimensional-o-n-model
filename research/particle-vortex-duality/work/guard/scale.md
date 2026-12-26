# 用低密度的单个周期读出零动量留数

**研究定理，推导待复核。** 取[原 GG 的三个整数周期](../diagonal/winding.md#有限格结论)，物理边长 $R=n\epsilon$，$c_e=e/(2\pi)$，$g=e\sqrt\epsilon$。记
$$
     z_R(k)=\frac{\Pr(K=k)}{\Pr(K=0)},\qquad
     D_R(k)=-\log z_R(k),\qquad k\in\mathbb Z^3.
$$
各向量均按真实的三个周期读取。$u$ 是任一坐标单位向量。以下 $R\to\infty$ 表**先固定层**送偶边长，允许使用共同容许边长或其中任意子列。记定层物理压强及密度代价为 $G_N,A_N$，恒源平台宽度按格步记 $h_{*,N}$。

## 结论

定义
$$
          B_{N,R}(\delta)
                  =\min_{0<|k|\le\delta R^2}
                            \frac{2R D_R(k)}{|k|^2}.
$$
可以把最小值限于任意一根指定轴。对每层 $N$ 的任意质量 $t$，
$$
 \boxed{\quad
   \lim_{\delta\downarrow0}\liminf_R B_{N,R}(\delta)
     =\lim_{\delta\downarrow0}\limsup_R B_{N,R}(\delta)
     =\frac1{c_e^2 U_{N,t+}} .
 \quad}                                                             \tag{1}
$$
若 $t_N\to t$，先送格距再缩密度区间，
$$
 \boxed{\quad
   \lim_{\delta\downarrow0}\liminf_N\liminf_R B_{N,R}(\delta)
      =\lim_{\delta\downarrow0}\limsup_N\limsup_R B_{N,R}(\delta)
      =\frac1{c_e^2 w_{t+}} .
 \quad}                                                             \tag{2}
$$
右端都允许为正无穷。两式也允许质量在各层有另一个随体积趋零的误差。特别 $w_{t+}=0$ 时，给定任何 $C<\infty$，有共同的 $\delta>0$，使充分细的层及各层充分大环面同时有
$$
                   z_R(k)\le \exp(-C|k|^2/R)
                                   \qquad(|k|\le\delta R^2).
$$
若 $w_{t+}>0$，同一不等式仍对每个 $C<1/(2c_e^2 w_{t+})$ 成立。由[有限质量的严格上界](../current/coulomb.md#先给定质量再送长度)，可严格提高裸 Maxwell 常数 $1/(2c_e^2)$。这是一致于全部低密度周期的最佳数，未称最优周期可以固定为一。

## 不付零周期归一代价

[双副本周期式](../diagonal/winding.md#有限格结论)给
$$
     D_R(l+k)+D_R(l-k)-2D_R(l)\le2D_R(k),\qquad
                          D_R(mk)\le m^2 D_R(k).
                                                                    \tag{3}
$$
对任意实 $a$，把 $\mathbb E e^{a\cdot K}$ 中的指标平移 $k$，再配对 $l,-l$。用几何平均及 (3)，得到
$$
           \mathbb E e^{a\cdot K}\ge e^{a\cdot k-D_R(k)} .
                                                                    \tag{4}
$$
这里用 $\sqrt{z_R(k+l)z_R(k-l)}\ge z_R(k)z_R(l)$。因此无论分母 $\Pr(K=0)$ 是否趋零，$D_R(k)$ 都至少是有限体积对数矩母函数的凸共轭在 $k$ 的值。

设 $0<|k|\le\delta R^2$，在 (4) 取 $a=R s\, k/|k|$，$s=b |k|/R^2$，$b>0$ 固定。以 $G_{N,R}$ 记实际每物理体积恒源增量。得到
$$
      \frac{2R D_R(k)}{|k|^2}
        \ge 2b-b^2\frac{2G_{N,R}(s\,k/|k|)}{s^2} .                 \tag{5}
$$
在 $s$ 很小时压强的绝对误差不能直接除以 $s^2$。对固定 $r>b\delta$，用[整数增幅 (3)](moderate.md#整数增幅)先上界末项中的商，
$$
      \frac{2G_{N,R}(s\,k/|k|)}{s^2}
          \le (1-b\delta/r)^{-2}
                      \frac{2\max_{|v|=1} G_{N,R}(rv)}{r^2}.
$$
固定层压强局部一致收敛，按 (2) 的次序还有[物理恒源局部一致极限](../convex/constant.md#结论)。先送体积，在 (2) 再送格距，随后送 $\delta\downarrow0,r\downarrow0$。由[定层二次项](origin.md#结论)和[物理二次项](equality.md#结论)，下界为 $2b-b^2\sigma$，两种次序分别取 $\sigma=c_e^2 U_{N,t+},c_e^2w_{t+}$。对 $b>0$ 优化，给出 (1)–(2) 的下界。

上界在任一指定坐标轴上取 $k=\lfloor\delta R^2\rfloor u$，固定 $\delta>0$。按[单个原子的热力学代价](../diagonal/magnet.md#结论)有
$$
      \lim_R \frac{2R D_R(k)}{|k|^2}
                             =2 A_N(t,\delta u)/\delta^2 .
$$
两种中心归一的差在送体积时至多是 $O(\log R/R^3)$，由[谐和上界](../diagonal/winding.md#有限格结论)即得。针对 (2) 再送 $N$，按[单个原子的物理极限](../convex/constant.md#周期原子与大偏差)改为 $A$。最后送 $\delta\downarrow0$ 得到所需上界。

## 周期概率的离散导数

有限环面上允许任意实偏置 $a$，记 $p(l)=\Pr_a(K=l)$ 为按 $e^{a\cdot K}$ 归一的分布。固定非零 $k$，$p_k(l)=p(l-k)$。由 (3) 可得
$$
       \operatorname{Ent}(p_k\mid p)+\operatorname{Ent}(p\mid p_k)
                                                     \le 2D_R(k).
                                                                    \tag{6}
$$
确实两项相加即按 $p(l)$ 平均 $\log(p(l)^2/(p(l+k)p(l-k)))$，线性源精确消去。求和绝对收敛由 $D_R(l)\le D_R(u)|l|^2$ 和高斯尾得到。若只保留一条平行于 $k$ 的格线 $l_0+\mathbb Z k$，条件分布也满足 (6)。

对 $s,t>0$ 有 $(s-t)\log(s/t)\ge2(s-t)^2/(s+t)$。将 $\langle v,l\rangle$ 在两份分布的均值中点处中心化，用 Cauchy 及 (6)，得
$$
      (v\cdot k)^2
          \le D_R(k)\left(2\operatorname{Var}_a(v\cdot K)
                                           +(v\cdot k)^2/2\right).
$$
因此对所有偏置同时成立，
$$
      \boxed{\quad
        \operatorname{Var}_a(v\cdot K)
             \ge (v\cdot k)^2\left(\frac1{2D_R(k)}-\frac14\right).
      \quad}                                                        \tag{7}
$$
同样允许给定上述格线。特别可给定其余两个周期，用 $k=u$。偏置无需小，平移间隔可以大于一。

## 逆边长阈值

在固定层按[单位周期的两个阈值](../diagonal/thread.md#结论)定义 $t_{{\rm spread},N}$。由 (1)，若同一质量沿任一环面子列有 $\liminf_R R D_R(u)<\infty$，就有 $U_{N,t+}>0$。结合[定层零动量判据](origin.md#阈值和有限体积零模)和[已知的上端](../diagonal/penetration.md#结论)，有
$$
       \boxed{\qquad
       t_{{\rm M},N}\le t_{{\rm C},N}
                   \le t_{{\rm spread},N}\le t_0
                \qquad(N\ \text{充分大}).
       \qquad}                                                      \tag{8}
$$
若将单位周期条件改成存在一列 $k_R\ne0$，$|k_R|=o(R^2)$ 且 $R D_R(k_R)/|k_R|^2$ 有界，则阈值恰为 $t_{{\rm C},N}$，且周期可以只用指定的一根轴。下界用 (1)，上界先取逐次下降的正密度再选对角列。可以要求 $|k_R|/\sqrt R\to\infty$，甚至使 $|k_R|$ 超过任意预给的 $o(R^2)$ 的非负下限。此判据在共同容许的任意偶周期子列上等价。

在物理次序上，$\liminf_N\liminf_R R D_R(u)<\infty$ 强制 $w_{t+}>0$。在 $w_{t+}=0$ 的区域，不论各层是否恰好已有正响应，逆边长控制所需的常数都必须发散。若 $t$ 固定足够大，[大质量的上界 (1)](../diagonal/penetration.md#结论)给出的常数有共同上界。更精确地，
$$
    \frac1{w_{t+}}\le\liminf_N\liminf_R 2c_e^2 R D_R(u)
           \le\limsup_N\limsup_R 2c_e^2 R D_R(u)\le 1+o_{t\to+\infty}(1)
$$
最后的上界仅用[大质量构造](../diagonal/penetration.md#后果和量词)所取的共同容许边长。先选任意大的 $B$，再选足够大的固定停止高度，最后令 $t$ 超过相应门槛即可。
