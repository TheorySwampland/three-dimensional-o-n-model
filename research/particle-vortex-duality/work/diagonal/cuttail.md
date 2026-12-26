# 含首阶规范反项时的全距离行列式

**研究推导，待复核。** 用[含规范场的刚度区间](alloy.md#结论)，本页的余量 $\eta>0$ 固定。取 $\kappa>0,\ \lambda=\kappa g^2,\ g\downarrow0$，每层先使用全部整数扇区取周期热力学极限。记
$$
         \sigma=\nu+(8\kappa+1)G_*g^2\ge\eta g^2,\qquad
         c=g^2/(4\pi^2).
$$
给一份格步整数中性表 $q$，$\|q\|_1\le M$，令 $G=(-\Delta_{\rm lat})^{-1},\ v_q=-DGq,\ E(q)=\|v_q\|^2$，$z(q)$ 为裸配分比。按[单极回路相位](../lattice/fusion.md#逐点常数和全表公式)，写
$$
 \begin{aligned}
    A_l[q]&=\sum_x E_x\left[
             \mathbf1_{\{S_l=x\}}\big(1-\cos(2\pi\langle S_\gamma,v_q\rangle)\big)
                                                  \right],\\
    \mathcal D_\sigma(q)&=\sum_{l\ge1}\frac{A_l[q]}l
                                 \left(\frac3{3+\sigma}\right)^l .
 \end{aligned}
$$
$S_l$ 表从 $x$ 出发的普通最近邻游走，$S_\gamma$ 为闭路的任一有限整数填面。填面选取无关，因为 $q$ 取整数。$\mathcal D_\sigma$ 是有质量的自由复标量相对行列式的对数，参见[零质量的格点公式](../lattice/determinant.md#结论)，另将率三换为 $3+\sigma$。不要求各个点分开。

## 结论

有
$$
 \boxed{\quad
        -\log z(q)-\frac{E(q)}{2c}
          = \mathcal D_\sigma(q)+o\big((1+\sigma)^{-4}\big)
          =(1+o(1))\mathcal D_\sigma(q).
       \quad}                                                       \tag{1}
$$
两种误差都对 $\|q\|_1\le M$ 的**全部**表同时成立，包括各点任意远离、合并或出现多种距离。若 $\mathcal D_\sigma(q)=0$ 则左端也恰为零。在[冻结 GG 的物理质量平方增量](alloy.md#物理增量)
$\liminf_N t_N\epsilon/e^2>0$
的范围，可以将 (1) 的 $\sigma$ 换为 $t_N\epsilon^2/2$。在[较小的幂次门槛](budget.md)下只使用刚度等式，本页没有将其一并推到该范围。

**有界 $\sigma$。** [单极移位 (4)](recoil.md#长树的对称差)、[只留单圈 (1)](modulation.md#结论)和[闭桥公式 (5)](sole.md#一份带速率的闭桥平均)正给第一式。主要输入为实面作用的移位集中、对称站点差与有限磁树的终点反转。先对每个格距取任意给定的格点表，再利用误差的一致性，未以固定体积大小容纳所有距离。

## 裸质量离开零

若 $\sigma\ge\delta>0$，则有更定量的误差 $C_{\delta,M}g^2(3+\sigma)^{-4}$。此时实际 $\nu\ge\delta/2$，直接用[正裸质量的实面作用](hop.md#参数和目标)，无需另分出规范高斯。证明与[格点极化的去随机预解式](broad.md#正裸质量离开零)共用同一绝对收敛估计。令 $K=(3+\sigma)^{-4}$。

以 $Y$ 记零调和真空，$V$ 记此处实面作用。其二阶导数绝对行和至多 $C_\delta K$。因此在[移位估计 (1)](recoil.md#移位后的对数比)中直接用
$\|\nabla[V(Y+v_q)-V(Y)]\|_2\le C_\delta K\|v_q\|_2$
即可将亏损换成作用差的期望，误差 $O_{\delta,M}(g^2K^2)$。这里按定层取无限体积。对每份连通表以反号配对后，期望中的相位差正是
$$
        E\cos(2\pi\langle S,Y\rangle)
                               [1-\cos(2\pi\langle S,v_q\rangle)]
$$
乘对应有号系数，符号按负对数选择。第一项与一的差至多 $C g^2\|S\|^2$。对第二项，所有根平移的和至多 $C\|S\|_1^2\|v_q\|_2^2$。由[有相位圈的四步起始](broad.md#正裸质量离开零)，乘任一固定总步数幂的绝对展开仍为 $C_\delta K$。去掉第一项中的涨落、令 $\lambda=0$ 并换 $\nu$ 为 $\sigma$，合计代价至多 $C_{\delta,M}g^2 K$。最后两项分别用该处的树边和自作用估计、站点率的一阶导数。留下恰为 $\mathcal D_\sigma(q)$。

上述两段合并给 (1) 第一式。按[反项首项](counterterm.md)，在所列物理质量范围内
$\sigma=t_N\epsilon^2/2+O((N+1)g^4)$。
$A_l[q]\le C_M$ 见[定量桥比较](../lattice/fusion.md#逐点常数和全表公式)，单荷允许重合后逐个分开估计。于是
$$
         |\partial_\sigma \mathcal D_\sigma(q)|
           \le C_M
               \begin{cases}
                     \sigma^{-1},& 0<\sigma\le1,\\
                     (3+\sigma)^{-5},& \sigma\ge1 .
               \end{cases}
$$
第二行用有环量闭路至少四步。故替换参数不影响 (1)。

## 零代价与相对式

下列条件等价。

1. $\mathcal D_\sigma(q)=0$。
2. $v_q$ 在每条边为整数。
3. $q$ 是一份有限支撑整数势的格 Laplace，符号任意。

事实上只保留单位方片及两种方向就给出
$$
          \mathcal D_\sigma(q)\ge
            \frac{1}{8(3+\sigma)^4}
                      \sum_e [1-\cos(2\pi v_q(e))].                \tag{2}
$$
整数 $v_q$ 在无穷远为零，因有限能量只能有有限个非零整数项。$Gq$ 在无穷远趋零，各处与有限盒外零值的差亦为整数。反向由 $G(-\Delta_{\rm lat})$ 在有限支撑上为一以及整数穿面直接得到。此时在有限环面直接以整数梯度平移单位实面，散度变为 $q$，不改标量与键角，真空无散使 Maxwell 交叉项严格为零。故 $e^{E(q)/(2c)} z(q)=1$。

在所有不满足这些条件且 $\|q\|_1\le M$ 的表上，(2) 中的三角函数和有只依赖 $M$ 的正下界。若有一列趋零，按点距有界或趋于无穷取子列，合成有限多份内部相对位置和荷均固定的点团。沿每个团平移，$v_q$ 的局部极限是该团自己的 Coulomb 梯度，故也是整数。此处单团暂可非中性，格点 Green 梯度仍在平方和空间，势仍趋零。上节的整数势论证使每团都是有限支撑整数势的 Laplace，尤其各团中性。相加即与原序列的假设矛盾。由此得 (1) 第二式。

特别在 $\sigma\to\infty$，(2) 右边就是首项，剩余有步圈来自至少六步，故绝对误差在自由项内为 $O_M((3+\sigma)^{-6})$。小 $\sigma$ 时的逐点常数和尺度交叉见[移动质量与裸平台](apex.md)。
