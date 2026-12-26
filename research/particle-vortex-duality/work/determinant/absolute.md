# 逐点乘法定标的单点大荷核

**研究推导，待复核。** 在[任意格距和大荷联动](../match/pointlaw.md)中去掉全部参考点对。使用原 GG 的[逐荷乘子](../lattice/monopole.md#定标和分离关联)。通过[压缩中性表](compact.md)和[缩小点簇的变分公式](../localcost/collapse.md)校准常数。本证明不需在未定的单点内球测度上直接求积分，也不要求临界小源幂律。

## 结论

沿用[单点实验](../match/pointlaw.md#取极限的次序)的 $N,L,q,p_i,n_i,z_i,b_i,\rho,Y_L$ 及固定参数。具体地，$n_i/L^2\to b_i\ne0$，逐表精确中性，物理位置除以 $L$ 趋于互异的 $z_i$。每个 $N,L$ 先取任意无偏正方偶周期热力学聚点，再使 $N,L\to\infty$，相对速度任意。允许实物理质量平方增量 $t_N\to t$。取 $C=e^2/(4\pi^2)$，$c_N=C\epsilon$，$\epsilon=d5^{-N}$。真实磁通的乘法定标有限测度为
$$
 \begin{aligned}
      \mathcal Z_{n,N}
         &=\exp\left(\frac{n^2G(0)}{2c_N}+b[n]\right)\epsilon^{-\Delta_n},\\
      \widehat z_N(q)&=\Big(\prod_i\mathcal Z_{n_i,N}\Big)z_N(q),\\
      \widehat\Xi_{N,L}&=\widehat z_N(q)\,\operatorname{Law}_q(Y_L),
            \qquad Y_L(F)=L^{-3}J_N(F(\cdot/L)).
 \end{aligned}
$$
$G$ 是单位格步 Green 核。$b[n],\Delta_n$ 一律用[准确整数荷的常数](../lattice/fusion.md#逐点常数和全表公式)，包括取整。特别不能预先在 $\log(1/\epsilon)$ 的系数中用大荷首项代替 $\Delta_n$。

记 $\alpha=\eta(3/2)/(4\pi)$，其中 $\eta$ 为 Dirichlet eta 函数。$c(b)$ 取[布朗桥的时长减除常数](field.md#结论)，$j_t(b),\Theta_t(b)$ 按[逐点费用 (2)](excision.md#换到原格点乘子)。在 $\operatorname{div}v=\rho$ 上，取
$$
 \begin{aligned}
      \mathcal E_{\rho,t}(v)
       &=\mathcal I_{\rho,t}(v)+\sum_i\Theta_t(b_i)\\
       &=\lim_{u\downarrow0}\left[
           \int_{\min_i |y-z_i|>u}A(t,v(y))\,dy
               -\sum_i\left(\frac{b_i^2}{8\pi C u}
                          +\alpha|b_i|^{3/2}\log(1/u)\right)\right]
                          +\sum_i c(b_i),\\
      \Theta_t(b)&=j_t(b)+c(b)-\frac{b^2}{8\pi C}.
 \end{aligned}                                                       \tag{1}
$$
其它分布的值为无穷。定义域及两式相等由[单点有限部分](../match/part.md#单点减除)和[径向常数](../localcost/radial.md#结论)直接得到。$u$ 用欧氏半径。$\mathcal E_{\rho,t}$ 有紧下水平集，绝对费用允许为负。

在强缓增分布空间，对任意实 Schwartz 一形式 $F$、闭集 $K$ 和开集 $\mathcal O$，有
$$
 \boxed{\begin{aligned}
       \lim L^{-3}\log\int e^{L^3v(F)}d\widehat\Xi_{N,L}(v)
               &=\max_v\{v(F)-\mathcal E_{\rho,t}(v)\},\\
       \limsup L^{-3}\log\widehat\Xi_{N,L}(K)
               &\le-\inf_K\mathcal E_{\rho,t},\\
       \liminf L^{-3}\log\widehat\Xi_{N,L}(\mathcal O)
               &\ge-\inf_{\mathcal O}\mathcal E_{\rho,t}.
 \end{aligned}}                                                      \tag{2}
$$
因此 $\lim -L^{-3}\log\widehat z_N(q)=D_{\rho,t}+\sum_i\Theta_t(b_i)$，$D_{\rho,t}=\min\mathcal I_{\rho,t}$。以 $e^{L^3v(F)}$ 倾斜并按自身归一时，率为 $\mathcal E_{\rho,t}(v)-v(F)$ 减其最小值。先对各个固定 $L$ 去格距，再把实际连续单极荷送大也成立，沿[可微点或单侧](../current/unique.md#结论)及其余有逐表极限的实现列均可用。

## 压缩对的校准

对任意一个标签，令 $b=|b_i|$。取 $0<r<1$，在 $0,r e_1$ 对应的两枚细胞内放 $|n_i|,-|n_i|$，这里物理间距为 $Lr+O(\epsilon)$，所得参考点表记 $q_r$。极限表 $\rho_r=b(\delta_0-\delta_{r e_1})$，$V_r=g_b-g_b(\cdot-r e_1)$，$g_b(y)=b y/(4\pi|y|^3)$。令 $P(V_r)$ 为[线性 Coulomb 场的空间有限部分](field.md#结论)，$\lambda=\sqrt{4\pi}\alpha$。

**原格一侧。** 先固定 $r$，格 Green 交叉项除以 $L^3$ 后趋于 $-b^2/(4\pi C r)$。由[压缩中性表 (1)](compact.md#结论)取 $\delta=2r$，并用[无质量行列式的绝对式 (2)](field.md#结论)，
$$
 \limsup_{N,L\to\infty}
  \left|
       -L^{-3}\log\widehat z_N(q_r)
          -\left(-\frac{b^2}{4\pi C r}+
                              \lambda P(V_r)+2c(b)\right)
  \right|\le C_1 r^{1/60}.                                         \tag{3}
$$
这一步只在完整扣掉 Maxwell 项时用压缩表。恢复点乘子只消去对角项，故必须写出上述交叉项。

**连续变分一侧。** 由[小间隔点簇 (1)](../localcost/collapse.md#结论)，
$$
      D_{\rho_r,t}
          =-\frac{b^2}{4\pi C r}+\frac{b^2}{4\pi C}
                    +\lambda P(V_r)-2 j_t(b)+o_{r\downarrow0}(1).
$$
两式相减，得
$$
    \lim_{r\downarrow0}\limsup_{N,L\to\infty}
       \left|-L^{-3}\log\widehat z_N(q_r)
                              -D_{\rho_r,t}-2\Theta_t(b)\right|=0.   \tag{4}
$$
两次计算都保留相同的 $P(V_r)$，因此不必把线性 Coulomb 场认作三半次泛函的极小场。

## 回到任意点表

对每个 $i$ 取上述 $q_{i,r}$。由[参考对归一的联合极限](../match/pointlaw.md#取极限的次序)，对每个**固定** $r$，
$$
 \frac{\widehat\Xi_{N,L}}{\prod_i\widehat z_N(q_{i,r})^{1/2}}
$$
满足 (2) 的三式，其中费用是 $\mathcal I_{\rho,t}-\tfrac12\sum_i D_{\rho_{i,r},t}$。真实点乘子已逐项精确约去。把分母放回并用 (4)，最后送 $r\downarrow0$，即得 (2)。此时左边的原始目标量与 $r$ 无关。对于强缓增分布空间上的指数紧性，只需取一个充分小而固定的 $r$，(3) 已保证有限体积率。逐表先去格距的读法沿用[同一传递](../match/pointlaw.md#去除辅助量)。

这一步有两个独立的辅助高度。压缩表在 $r$ 决定后取 $a_h\asymp r^{1/10}$。调用参考对定理时允许另取任意细的辅助高度以分开两点。没有让相距 $rL$ 的两点承受半径大于 $rL$ 的两只互离球条件，也没有要求参考对定理中的误差关于 $r$ 一致。
