# 用小角帽的余量将通量限于三维自旋二

**条件定理，研究推导待复核。** 沿用[双角原点的平移读数](../pairsector/origin.md)中的条件和记号，尤其取 $B=0$，$Q=2q/\pi$，$q=2\Delta\in(1,3/2)$。以下只读三维初级和物理螺旋度二，未要求径向谱和在端点本身绝对收敛。

## 结论

令 $\psi$ 为任意支于 $(1,2)$ 的光滑实函数，$\int\psi=1$。定义
$$
      \mathcal P_{\epsilon}(d)
         =\int_1^2\psi(v)P_{d-2}(1-\epsilon v)\,dv .
$$
对[旋度势的三维首项 $A_{dj}$](polar.md#结论)，有
$$
      \boxed{\quad
           -\frac23\sum_d \frac{d-6}{d}
                 A_{d,2} C_d\,\mathcal P_{\epsilon}(d)
                     = Q+o(\epsilon^{1-q/2}).
           \quad}                                                  \tag{1}
$$
这里 $C_d=2^{d-2}/\operatorname{Beta}(1/2,d-1)$。每个固定 $\epsilon>0$ 充分小时绝对收敛，只需按 $\epsilon\downarrow0$ 的次序取极限。因此即使在 $B=0$ 分支，**必有一份自旋二初级与真实应力的物理螺旋度二非正交，而且维数不等于六**。这比[四点单独给出自旋二谱](../stress/anomaly.md)多出应力交叉配对非零的要求，维数上未给该文的上界。

同页的[全自旋绝对收敛和](../pairsector/origin.md#在双角原点取得平移通量的绝对收敛和)与 (1) 各有用途。该文在 $a=c=0$ 读取一次导数。这里是在 $a=1$ 读取两次导数，小角帽的费用允许把其余全部自旋消去。

## 小角帽

取 $T(c)=1-c^2$，$Y_j(c)=P_j''(c)$，$a=\cos t$，$0<t<1/4$。用
$$
   H_j(a)=\sum_d\alpha_{dj}P_{d-2}(a),\qquad
   W_j=\sum_d\alpha_{dj},\quad U_j=\sum_{\ell\ge j}W_\ell,\qquad
   \alpha_{dj}=A_{dj} C_d/N_{dj}.
$$
各自旋指标只取至少二的偶数。按[开三角上的仿射式 (2)](../pairsector/origin.md#逆积分)，
$$
  \mathcal E(a,c)=
       \sum_j\left[
          H_j(a)-U_j P_{j-2}(a)+U_{j+2}P_{j+2}(a)
                    -\frac Q6(1-a)\mathbf1_{\{j=2\}}
                    \right]Y_j(c)
$$
支在 $|c|\ge a$。这里 $U_2P_0(a)Y_2(c)=3U_2$，已将常数并入同一式。

对任意固定非负整数 $p$，有
$$
 \boxed{\quad
      \int_{|c|\ge a} |\mathcal E(a,c)|\,T(c)^{2+p}\,dc
                     =o(t^{6+2p-q}) .
        \quad}                                                      \tag{2}
$$
以下给出证明，也说明上述级数可按 $L^2(T^2dc)$ 解释。按[单位窗的求和 (6)](../pairsector/slope.md#到轴的两个估计)，记 $\mathcal R_j^2=\sum_d|r_{dj}|^2$，则
$$
       \sum_j\mathcal R_j^2<\infty,\qquad
        \sum_d|\alpha_{dj}|\lesssim j^{q-9/2}\mathcal R_j,\qquad
                       U_j=o(j^{q-4}) .
$$
最后一式由 Cauchy 和平方和尾。对 $t<1/4$，普通 Legendre 的[余弦积分](beta.md#低阶的双余弦)给 $|P_{d-2}(\cos t)|\lesssim1$，因分母的平方根与 $\sqrt{t^2-s^2}$ 可比。对整数次数还可用
$$
   P_l(\cos t)=\frac1\pi\int_0^\pi
               (\cos t+i\sin t\cos u)^l\,du
$$
直接得到 $|P_{j-2}(a)-P_{j+2}(a)|\lesssim t$，被积底的模不超过一且与一相差 $O(t)$。积分公式也可由几何级数求和，得到 Legendre 生成函数。据此将两个相邻项合写成
$$
    U_jP_{j-2}-U_{j+2}P_{j+2}
       =W_jP_{j-2}+U_{j+2}(P_{j-2}-P_{j+2}).
$$
故除去单独的 $Q$ 项，$\mathcal E$ 的第 $j$ 个系数有上盖
$$
                C j^{q-9/2}\mathcal R_j
                                     + t\,o(j^{q-4}) .             \tag{3}
$$
由[球面正交](diamond.md#球面平均只留下相邻项)有 $\|Y_j\|_{L^2(T^2dc)}\asymp j^{3/2}$，并且 $\|Y_j\|_\infty\lesssim j^4$。后一项可用球面平均的乘子 $Y_j(c)/Y_j(1)$ 模至多一，或用 Legendre 多项式两次 Markov 不等式。

将级数在 $j\le1/t$ 截开。此段的上确界至多
$$
         O(1)+C\sum_{j\le1/t}j^{q-1/2}\mathcal R_j
                          +t\sum_{j\le1/t}o(j^q)=o(t^{-q}) .
$$
中间项对有限段及平方和尾分别用 Cauchy。高段的加权二阶范数平方至多
$$
          C\sum_{j>1/t} j^{2q-6}\mathcal R_j^2
                   +t^2\sum_{j>1/t}o(j^{2q-5})
                                   =o(t^{6-2q}).
$$
这些估计也给出固定 $t$ 下的二阶收敛。两个角帽的 $T^2dc$ 体积为 $O(t^6)$，其上 $T^p\lesssim t^{2p}$，故对低段用上确界，对高段用 Cauchy，即得 (2)。

## 逐个自旋的端点展开

对任一固定 $j$，用 $Y_j$ 在 (2) 中测试，得到
$$
 \boxed{\quad
     H_j(a)= U_j P_{j-2}(a)-U_{j+2}P_{j+2}(a)
         +\frac Q6(1-a)\mathbf1_{\{j=2\}}
                           +o_j((1-a)^{3-q/2}).
       \quad}                                                       \tag{4}
$$
若改用 $T^p$ 乘任意固定偶多项式测试，误差可进一步改成 $o((1-a)^{3+p-q/2})$，此时只涉及有限多个 $H_j$ 的线性组合。这里没有把原始级数在 $a=1$ 逐项求导。

取算子 $\mathcal L=\partial_a((1-a^2)\partial_a)$，其在 $P_\nu$ 上为 $-\nu(\nu+1)$。对 (4) 的 $j=2$ 使用 $(\mathcal L^2+20\mathcal L)/6$。常数和 $P_4$ 消失，$\frac Q6(1-a)$ 给 $Qa$。算子按分布移至 $\psi((1-a)/\epsilon)/\epsilon$ 后，其一阶范数即绝对积分至多为 $C_\psi\epsilon^{-2}$。因为每次 $\mathcal L$ 的二阶项系数都为 $O(\epsilon)$，换到 $v$ 坐标每次最多付 $C/\epsilon$。所以余项只为 $o(\epsilon^{1-q/2})$。积分 $Qa$ 与 $Q$ 的差为 $O(\epsilon)$。固定 $\epsilon$ 时，测试离开两端，$P_{d-2}$ 上可任意多次分部使用 $\mathcal L$，故全部谱和绝对收敛。

置 $\lambda=(d-1)(d-2)$。作用于 $H_2$ 后系数为
$$
         \frac{\lambda(\lambda-20)}6 \frac{A_{d,2}C_d}{N_{d,2}}
                       =-\frac{2(d-6)}{3d} A_{d,2} C_d
$$
因为 $N_{d,2}=-d(d-1)(d-2)(d+3)/4$。这给出 (1)。对任意固定 $j\ge4$，用
$$
    \big(\mathcal L+(j-2)(j-1)\big)
                     \big(\mathcal L+(j+2)(j+3)\big)
$$
代替上述二次式，同样得到 $o_j(\epsilon^{1-q/2})$ 的零值。这里所求的只是端点取值，未证明只有 $d=3$ 才能贡献 (1)。
