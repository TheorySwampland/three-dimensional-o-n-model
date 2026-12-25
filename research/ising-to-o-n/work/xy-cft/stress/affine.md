# 共形之前带迹应力的完整磁窗 Ward 等式

**条件定理，研究推导待复核。** 在[带迹应力](trace.md)的前提下，不假设非负常数 $A$ 消失。采用[球对称截断及磁窗记号](residue.md)。设
$$
      T_F^\circ(x)=\lim_{s\downarrow0}
            \left\langle T(x)\prod_i\Phi^{a_i}(\chi_{s,x}f_i)\right\rangle .
$$
该球删极限存在且与截断无关。存在实常数 $\lambda$，使
$$
     T_F^{\rm W}=T_F^\circ+(\lambda+\Delta/3) I Z_F                  \tag{1}
$$
满足对任意光滑紧支速度 $v$ 和任意重叠光滑紧支磁窗，
$$
 \boxed{\quad
   \int \partial_b v_i(x) (T_F^{\rm W}(x))_{ib}\,dx
        = \sum_j E\left[
               \Phi^{a_j}\!\left(-\operatorname{div}(v f_j)+
                              \tfrac\Delta3(\operatorname{div}v)f_j\right)H_j
                  \right].
       \quad}                                                       \tag{2}
$$
所有量可用真场局部报告和磁窗在原格固定表上的极限读取。该结论给的是带指定接触的单应力配对。应力分离处仍可有非零的迹，且仍允许无迹部分的对数混合。

## 球删

把 $T$ 分为无迹部分 $T^0$ 及纯迹。纯迹已由[零首项](residue.md#球删极限)处理。对无迹部分，按同页把最近壳与次近壳半径记为 $r\le t$，$t$ 最大为一。若 $r\asymp t$，用[单槽外测界 (3)](trace.md#缩小到一只球的费用)，费用至多
$$
              C\Lambda(r) r^{3-2\Delta},\qquad
              \Lambda(r)=(1+|\log r|)^m .
$$
若 $r\ll t$，将最近窗冻结在 $x$。变化项费用由 (3) 至多
$$
                   C\Lambda(r)r^{1-\Delta}t^{3-\Delta}
                                      \|\nabla f_j\|_\infty .
$$
球对称常数项由[融合 (4)](trace.md#与一条磁腿融合)至多
$$
                   C\Lambda(r)(r/t)^\zeta t^{3-2\Delta},             \tag{3}
$$
因为标量磁窗的系数是单位阵倍数，取无迹后为零。各窗的固定支撑和上确界吸收在常数中。因 $\Delta<1$，这些费用在双倍增壳上可和，故球删极限存在。共同平移把中心微分移给各个 $f_j$，所以 $T_F^\circ$ 光滑。

## 两个通量

将一枚分量 $d$ 的磁点放在 $y$，其余为支在固定距离外的光滑磁窗乘积 $H$。写
$$
    M(y)=\langle\Phi^d(y)H\rangle,\qquad
    K_{ib}(z;y)=\langle T_{ib}(z)\Phi^d(y)H\rangle .
$$
取 $s$ 充分小，记
$$
 \begin{aligned}
    Q_i(s;y)&=\int \partial_b\chi_{s,y}(z) K_{ib}(z;y)\,dz ,\\
    R_{ia}(s;y)&=\int (z-y)_a\partial_b\chi_{s,y}(z)K_{ib}(z;y)\,dz .
 \end{aligned}
$$
由[平移 Ward 式 (3)](../separated/tensor.md)，
$$
                    Q_i(s;y)=-\partial_{y_i} M(y).                  \tag{4}
$$
用速度 $e_i(1-\chi_{s,y})$，先置小磁窗在 $y$，再取点极限即可。符号来自截断的负号。

第二个通量有
$$
                R_{ia}(s;y)=\lambda\,\delta_{ia} M(y)+o(1),         \tag{5}
$$
$\lambda$ 与所有外磁窗及分量无关。为证此式，取 $y=0$，给定一个同色远窗 $G_0$，归一使 $\langle\Phi^d(0)G_0\rangle=1$。由[点腿融合](trace.md#与一条磁腿融合)及空间正交不变性，$R$ 的首项必是 $\lambda_s I M(y)$，余项一致为 $O(\Lambda(s)s^{\zeta'})$，可取某个 $0<\zeta'<\min(1,\zeta)$。这里可让 $T$ 的中心为 $z$，磁腿为 $y$，所得 $M(z)$ 换回 $M(y)$ 只有 $O(s)$ 乘系数界的误差。故可直接取
$$
        \lambda_s=\tfrac13\int z_i\partial_b\chi_{s,0}(z)
                       \langle T_{ib}(z)\Phi^d(0)G_0\rangle\,dz .
                                                                    \tag{6}
$$
由守恒及迹 $-\mathcal U/2$，两个相近半径 $s,s'$ 处的差为
$$
        \lambda_s-\lambda_{s'}
              =\tfrac16\int (\chi_{s,0}-\chi_{s',0})(z)
                         \langle\mathcal U(z)\Phi^d(0)G_0\rangle\,dz .
$$
右侧按[纯迹点腿零首项](residue.md#零首项)是 $O(s^\zeta)$，减小 $\zeta$ 无妨。故 $\lambda_s$ 有共同极限，允许两种不同截断比较。以任意其它远窗再次用 (5) 的首项估计即知独立性。上述各项对 $H$ 的支撑与 $y$ 有共同正距的紧参数族一致。

## 一般速度

先令磁窗支撑互离，在每个窗的位置变量 $y_j$ 周围删去小球。对固定 $s$，球删的测试组合与极限分离核相容，由[多槽收敛](trace.md#取常数项的近似)在互离紧集一致即可通过位置积分。在活动中心 $x$ 对 $v$ 分部积分，守恒消去内域，余下是每个磁点球上的负通量。展开
$$
           v_i(x)=v_i(y_j)+\partial_a v_i(y_j)(x-y_j)_a+O(s^2).
$$
由 (4)、(5)，前两项的总贡献在 $j$ 处是
$$
           v_i(y_j)\partial_i M(y_j)-\lambda\operatorname{div}v(y_j)M(y_j).
$$
余速度代价为 $O(s\Lambda(s))$，由单点融合的 $O(s^{-3}\Lambda(s))$ 界。代入 (1)，散度系数成为 $\Delta/3$。最后在 $y_j$ 上移导数即得 (2)。

## 磁窗重叠

给出足以撤去支撑互离条件的估计。两枚磁窗支在同一个半径 $O(l)$ 的球内，$0<l<1$，一致有界，梯度 $O(l^{-1})$，其余窗固定。则 (2) 右边的费用至多 $C l^{5-2\Delta}$，由单窗各阶范数及导数代价。左边至多
$$
                     C l^{6-2\Delta}(1+|\log l|)^{m+1}.              \tag{7}
$$
事实上，接触项可先将 $\operatorname{div}v$ 乘在对应窗上再取磁矩，给出 (7)。活动点离小球中心距 $d\gg l$ 时，先删至半径 $c d$，用单槽界给 $C d^{-3}\Lambda(d)l^{6-2\Delta}$。若还要恢复更近的其它窗，则这两小窗始终是外词，保留同样的 $l^{6-2\Delta}$。在上述逐壳估计中，若无第二枚其它窗先到，次近半径以 $c d$ 截住，费用只需将 $t^{3-\Delta}$ 换成一，(3) 的 $t^{3-2\Delta}$ 换成 $t^{-\Delta}$，仍不超过 $C d^{-3}\Lambda(d)$。按 $d$ 积分给 (7)。

在中心距 $O(l)$ 的区域，删至宽度 $C l$ 后两小窗都消失。恢复时次近半径至多 $C' l$，因为两枚小窗都在此范围。可比层及 (3) 求和至多 $C\Lambda(l)l^{3-2\Delta}$，冻结变化项也一样，因为 $l^{-1}r^{1-\Delta} t^{3-\Delta}$ 在 $r\le t\lesssim l$ 上可和至 $C l^{3-2\Delta}$。再乘体积 $O(l^3)$，得 (7)。

沿用[逐对小窗分割](../../ising-iii/contact.md#ward-等式的完整测试范围)，每次对一个仍可碰撞的窗对，在宽度 $l$ 的平滑分割中同层展开。支撑互离的项少一个可碰撞对。相交的项只有 $O(l^{-3})$ 个，两侧费用均在 $l\to0$ 时趋零，因 $\Delta<1$。逐对归纳得到全体磁窗上的 (2)。

## 归一化关系

按 (1) 及[纯迹接触 (1)](residue.md)，
$$
            \operatorname{tr}T_F^{\rm W}
                =-\tfrac12 U_F+(d/2+3\lambda+\Delta) Z_F .         \tag{8}
$$
与[局部共形速度的响应](../separated/bracket.md#局部共形速度的带迹-ward-恒等式)对比，得其中的 $c=d+6\lambda+2\Delta$。取两枚同色分离正磁窗及在第一窗旁局部伸缩、在第二窗旁为零的速度即可辨认这个常数，因为两边的无迹部分都只读分离核。这里没有选择 $\lambda=-\Delta/3$，也未假设迹消失。
