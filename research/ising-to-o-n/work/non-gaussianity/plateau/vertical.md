# 任意二荷比下的协方差全迹

**研究推导，待复核。** 在[单轴白噪声](white.md#结论)的三维最近邻零场铁磁单位球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 与牛顿平台的可积二荷纪录上工作。这里去掉该页的 $b_R/g_R\to0$ 假设。仍用该页的盒、$U,V,A,t,H_t=A(I+tA)^{-1},M(y),D(y),\nu_p$ 和牛顿算子 $\mathcal G$。令
$$
                  c_R=\frac{b_R}{\sqrt2\,g_R}.
$$
[单点球谐比较 (1)](site.md#结论)的 $H_2\le H_1^2$ 给 $c_R\le\sqrt{N/(N+2)}<1$。

## 结论

在 $\nu_p$ 下，任意固定 $p\le1$，
$$
      \boxed{\qquad
        \operatorname{tr}D(y)
           =c_R\operatorname{tr}(tA H_t)+(1-c_R)\|M(y)\|^2+o(1)
       \qquad}                                                       \tag{1}
$$
余项趋零于各固定有限阶矩。因而[全迹与有限秩之差](white.md#有限秩与全迹)的负谱下界变为
$$
 \boxed{\quad
   \liminf_R\frac{\operatorname{tr}(\mathbb E_{\nu_p}D)_-}{1-c_R}
       \ \ge\ (1-p)t^2\operatorname{tr}
                 \frac{\mathcal G^3}{(I+t\mathcal G)(I+(1-p)t\mathcal G)} .
         \quad}                                                       \tag{2}
$$
取 $p<1$ 即得严格正下界。即便在真报告律 $p=1$ 下，也有
$$
                \liminf_R\mathbb E_{\nu_1}\operatorname{tr}D_- >0 .   \tag{3}
$$
这里先取负部再平均。先平均则 $\mathbb E_{\nu_1}D=\mathbb E_{\nu_1}MM^{\mathsf T}\succeq0$，由全协方差公式和未观测色反演即得。

## 先取固定秩

取一列光滑紧支实函数构成 $L^2(Q)$ 的规范正交基，前 $k$ 枚的格元取样或格元平均按 $\ell^2$ 正交归一后，投影记为 $\Pi_{R,k}$。按[牛顿平台余核消失](selector.md#牛顿平台上的二荷余核消失)和[无迹张量的磁平方](../frequency/residual.md#等式)，有
$$
 \lim_{k\to\infty}\limsup_R
     \left\|\sum_i(V_i^2-U_i^2)
           -c_R\big(V^{\mathsf T}\Pi_{R,k}V-U^{\mathsf T}\Pi_{R,k}U\big)
                                                        \right\|_2=0 .\tag{4}
$$
确实先取共同子列且令 $c_R\to c$。用 $T$ 取第二轴减第一轴的投影之差，左边第一项为该页 $D_T(\mathbf1_Q)$ 的格点版本乘上 $2b_R/g_R$。因为 $\alpha=1/\sqrt2$，其极限在同一份磁场中恰为
$$
                   c\int_Q {:X_2^2-X_1^2:}\,dx .
$$
这里使用混合矩收敛。盒指示可用光滑窗逼近，因为[二荷矩上界](../../large-charge/tensorhardy.md#结论)及二荷纪录控制边缘窄带的误差。对固定 $k$ 的第二项是同一 Wick 二次型取 $k$ 维投影，两色定值相消。若 $\Pi_k$ 为极限投影，剩余方差为
$$
         4c^2\| (I-\Pi_k)\mathcal G(I-\Pi_k)\|_{\rm HS}^2\to0 ,
$$
因 $\mathcal G$ 平方可和。这就给 (4)。对更高固定阶同样成立，先固定 $k$ 用混合矩，极限剩余是二次高斯多项式的二阶极限，其高矩按标准高斯平方减一的独立带权和估计即可。

先在真报告下对 (4) 取条件均值，用 Jensen 保留误差，再按[负次密度矩 (2)](white.md#负次密度矩)换到 $\nu_p$。对固定秩项使用[后验矩逼近](../replica/noise.md#结论)，得到
$$
  \left\langle V^{\mathsf T}\Pi_{R,k}V-U^{\mathsf T}\Pi_{R,k}U\right\rangle_y
      =\operatorname{tr}(\Pi_{R,k}t A H_t)-\|\Pi_{R,k} M(y)\|^2+o(1).
$$
让 $k$ 趋于无穷，第一项的尾由 $A$ 在 Hilbert–Schmidt 范数的收敛控制。第二项在真报告下，$M$ 可换成 $\sqrt t H_t y$，后者在 $(I-\Pi_{R,k})$ 上的期望平方即为 $\operatorname{tr}[(I-\Pi_{R,k})t A H_t]$。由[线性预测的高矩](white.md#有限秩与全迹)及插值再得 $\nu_p$ 下各固定阶的尾控制。由 $\operatorname{tr} D=\|M\|^2+\langle\sum_i(V_i^2-U_i^2)\rangle_y$ 即得 (1)。

## 真报告下的负谱

设 $\lambda_j$ 是 $\mathcal G$ 的特征值。真报告下 $\|M\|^2$ 依分布趋于
$$
             S=\sum_j \frac{t\lambda_j^2}{1+t\lambda_j} Z_j^2 ,
$$
$Z_j$ 独立标准实高斯。用[整盒报告](../replica/noise.md#结论)把真报告换成匹配高斯报告，再按平方可和取固定秩即可。$\mathbb E S=\lim_R\operatorname{tr}(t A H_t)>0$，且 $S$ 非常数。对任一正交投影 $\Pi$，
$$
           \operatorname{tr}D_-\ge
                          (\operatorname{tr}(\Pi D)-\operatorname{tr}D)_+ .
$$
令 $\Pi=\Pi_{R,k}$。先按固定秩用后验逼近，再令 $k\to\infty$，由 (1) 得
$$
    \liminf_R\mathbb E_{\nu_1}\operatorname{tr}D_-
           \ge (1-\sqrt{N/(N+2)})\,\mathbb E(\mathbb E S-S)_+>0 .
$$
这证明 (3)。
