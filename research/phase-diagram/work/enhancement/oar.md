# 四分量任意左扭转的半径二阶式

研究推导，待复核。沿用[左右转动](hand.md)，取有限四分量零场普通图，两张圆周平面的平方半径为 $r_i,1-r_i$。这里把[原各向同性键的二阶式](../resample/rotation.md#二阶式)扩到一般有旋度的扭角。记 $v$ 为任意实有向边列，沿各边左乘 $e^{\mathbf i t v_e}$，即两圆周平面都加同一个扭角。表的真边缘记为 $\mu_t$。

## 条件角核

以 $\theta,\phi$ 为两张平面上的角。定义含半径的复二点
$$
 \begin{aligned}
  P_{ij}(t)&=\sqrt{r_i r_j}
                 E_t[e^{\mathrm i(\theta_i-\theta_j)}\mid r],\\
  U_{ij}(t)&=\sqrt{(1-r_i)(1-r_j)}
                 E_t[e^{\mathrm i(\phi_i-\phi_j)}\mid r],\\
  B_{ij}(t)&=\Re[P_{ij}(t)\overline{U_{ij}(t)}].
 \end{aligned}
$$
在 $t=0$ 省去参数。对任意 $t$ 有
$$
       |P_{ij}(t)|\le P_{ij},\qquad |U_{ij}(t)|\le U_{ij}.
$$
事实上给定表，在任一圆周图上另加一根强度从零开始、扭角任意的 $ij$ 测试边。扭转配分除以无扭转配分随该强度不增，见[角流余弦的耦合导数 (5)](../../../ising-to-o-n/work/dimer-hit/angle-current.md#耦合导数)。在零处取导并最大化该测试边的相位，便得所需模的上界。因此
$$
              B_{ij}(t)\le B_{ij},\qquad
              C_{ij}(v)=-B_{ij}''(0)\ge0 ,
                             \quad C_{ii}(v)=0.                       \tag{1}
$$
后式中导数按给定 $r$ 求。

## 半径的检验

对光滑表函数 $h$ 记
$$
           \mathcal L_t h=\sum_i(1-2r_i)h_i
                               +\sum_{i,j}B_{ij}(t) h_{ij}.
$$
有 $\mu_t\mathcal L_t h=0$。$t=0$ 时即为所引[二阶式](../resample/rotation.md#二阶式)在两块各二维时的四倍。一般情形虽左扭转，仍允许全图共同右乘，取平方微分之和的四分之一。写 $s_i=z_i+w_i\mathbf j$，则共同右乘 $e^{u\mathbf j}$、$e^{u\mathbf k}$ 给 $r_i$ 的一阶变化分别为 $-2\Re(z_i\bar w_i)$ 及差一个固定符号的 $2\Im(z_i\bar w_i)$，两份二阶变化都为 $2(1-2r_i)$。右乘 $e^{u\mathbf i}$ 不改变 $r_i$。剩余交叉项按两张条件角图的独立性给出 $B_{ij}(t)$。同样，
$$
      -\mu_t(f\mathcal L_t h)
                    =\mu_t\sum_{i,j}B_{ij}(t)f_i h_j .
$$

若 $h_{ij}\ge0$ 对所有 $i\ne j$ 成立，则任意左扭转下
$$
                         \mu_t[-\mathcal L_0 h]\le0 .
$$
这是因为可加上 $\mu_t \mathcal L_t h$ 再用 (1)。写 $F=M+L$ 为[两份角流协方差之和](hand.md)。在零处，给定半径的扭转配分一阶导数为零，二阶对数导数为 $-v^{\mathsf T}Fv$。故对任意光滑 $h$，
$$
 \boxed{\quad
    \operatorname{Cov}_{\mu_0}(v^{\mathsf T}Fv,-\mathcal L_0 h)
        = \mu_0\sum_{i\ne j} C_{ij}(v)h_{ij}.
              \quad}                                                 \tag{2}
$$
特别是[热时间交叉项](hand.md#径向协方差以外的部分)中的唯一不定号项，若一端换成异点二次偏导非负的 $h$ 所给的 $-\mathcal L_0h$，就有非负号。不能由此假定每个实际测试的 Poisson 方程均有这类解。
