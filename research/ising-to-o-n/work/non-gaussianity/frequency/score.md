# 将角图差的梯度型改写成平方半径的响应

**研究推导，待复核。** 用[条件角图](conditional.md)的任意有限图。记 $H_A(a)$ 为给定平方半径 $a$ 的圆周图无场配分，$h_{ij}=\partial_i\partial_j\log H_A$，$\partial_i$ 只对 $a_i$ 求导。$Q,D,R,S,r,k$ 等均同前，特别是 $k_{ij}=J_{ij}/2$。对 $i\ne j$ 置
$$
    c_{ij}= k_{ij}E[R_iR_j]
       +E\!\left[S_{ij}\big(R_iR_j h_{ij}
                                  -\partial_j R_i\,\partial_i R_j\big)\right].
                                                                    \tag{1}
$$
这是一张对称表，不假设它逐项非负。所有 $h_{ij}$ 和 $\partial_j R_i$ 在内部各自非负，由[圆周的格条件及单调性](../../os/vector/cluster.md#振幅单调差与正链权)。两项之差仍须保留。对任意实电势 $\phi$ 有
$$
 \boxed{\begin{aligned}
      \sum_i f_i r_i\phi_i^2+
              \tfrac12\sum_{i\ne j} c_{ij}(\phi_i-\phi_j)^2
            &\ge (\phi r)^{\mathsf T}G^{-1}(\phi r),\\
      \tfrac12\sum_{i\ne j}\big(c_{ij}-k_{ij}E Q_{ij}\big)(\phi_i-\phi_j)^2
            &=E\operatorname{tr}(D L_\phi S L_\phi^{\mathsf T})\ge0 .
 \end{aligned}}                                                      \tag{2}
$$
第一式右端用完整球面图上的单色二点逆阵。第二式说明扣去只在原边上的一项以后仍是半正定型。这里不把 $h_{ij}$ 同无条件图上的热容等同。

## 条件预测就是散度

用 $b_i$ 表 $B$ 块所有实际坐标乘 $\sqrt2$ 后的列，其中一项是 $Y_i$。$a_i=1-|b_i|^2/2$。因 $A$ 为二维，$B$ 的边缘在半径 $\sqrt2$ 的球体乘积上相对 Lebesgue 的密度为
$$
     P(b)=\mathrm{const}\cdot H_A(a)
                         \exp\bigg(\sum_{i<j}k_{ij} b_i\cdot b_j\bigg).
$$
记 $\nabla_i^Y$ 为对 $Y_i$ 的偏导。取[两次旋转](conditional.md#有限图)中 $\phi=\mathbf1_i,\ v=0$ 的预测为 $B_i^*$。对任意光滑 $B$ 块函数 $V$，有
$$
       E[B_i^* V]=E[R_i \nabla_i^Y V],\qquad
                   B_i^*=-P^{-1}\nabla_i^Y(P R_i).
                                                                    \tag{3}
$$
第二式也可直接分部积分。$H_A$ 和 $H_A R_i$ 在有限图上为 $a$ 的整函数，后者含 $a_i$ 因子，因为 $i$ 点已插入一条实际磁腿，所有角积分的非零项在每点都给偶总次。$H_A\ge1$，故 (3) 的导数在闭域有界，且 $R_i$ 在相应球面上为零。与直接的 $B_i^*$ 比较还给
$$
             \partial_i(H_A R_i)=H_A(f_i+\sum_j k_{ij}R_j).
$$

当 $i\ne j$，对 (3) 两次分部积分得
$$
 E[B_i^* B_j^*]
    = E\!\left[(\nabla_j^Y R_i)(\nabla_i^Y R_j)
                   -R_i R_j\nabla_i^Y\nabla_j^Y\log P\right]
    =-c_{ij}.
$$
第二次在 $j$ 处分部积分时边界项含 $\nabla_i^Y R_j$，仍有 $a_j$ 因子。最后一步用
$\nabla_i^Y R_j=-Y_i\partial_i R_j$，
$\nabla_i^Y\nabla_j^Y\log P=k_{ij}+Y_iY_j h_{ij}$。
又 $\sum_j B_j^*=Y_f$，故 $E[B_i^*\sum_j B_j^*]=f_i r_i$。由行和及非对角元即得
$$
        E\Big(\sum_i\phi_i B_i^*\Big)^2
               =\sum_i f_i r_i\phi_i^2+
                 \tfrac12\sum_{i\ne j}c_{ij}(\phi_i-\phi_j)^2 .
$$
再用[预测的两种比较 (1)–(3)](conditional.md#有限图)得到 (2)。
