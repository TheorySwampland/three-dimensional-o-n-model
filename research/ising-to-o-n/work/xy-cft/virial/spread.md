# 高斯聚点处四阶亏损的尺度放大

**研究推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。要求[重叠一阶式](overlap.md)的 (1) 两项历史同时成立且同窗方差单位亏损 $D_R\to0$。沿该文的子列记单色协方差极限为 $G$，正交色四阶亏损除以 $D_R$ 后的非零测度极限为 $\mathcal A$。本页要把[共同质量的正性](mass.md)转回**较小格点窗的相对亏损**。

## 一个正测度的四条普通腿

任取紧集 $K\subset\mathbb R^3$。有稍大的紧集 $L$ 和 $L^4$ 上的一份有限正测度 $\mu$，使对所有支撑在 $K$ 内的光滑实测试，
$$
 \boxed{\quad
       \mathcal A(f_1,f_2;f_3,f_4)
           =\int_{L^4}\prod_{i=1}^4 (G f_i)(z_i)\,d\mu(\mathbf z).
 \quad}                                                              \tag{1}
$$
这里不要求 $\mu$ 支在完全对角线。测度总质量在固定 $K$ 上有界，常数只依赖数据上界和一个稍大窗的普通方差下界。

取光滑非负紧支 $v$ 在 $K$ 的邻域上一，令 $L$ 为其支撑。以
$$
        \mathcal A_m(f_1,f_2;f_3,f_4)
               =\mathcal A(R_{mv} f_1,R_{mv} f_2;
                              R_{mv} f_3,R_{mv} f_4)
$$
定义四线性泛函，其中 $m>0$，$R_{mv}=(1+mv G)^{-1}$ 在每个固定紧支上对一致范数有界，常数可以依赖 $m$。由[共同质量正性 (1)](mass.md#结论)，$\mathcal A_m$ 在非负乘积测试上非负，因而是局部有限正测度。具体地，在一个大紧盒内用越来越细的连续非负分割统一近似有限和 $\sum_j\prod_i f_{ji}$。按标量函数在分格中心的取值作系数，误差对这个有限和逐项趋零。由非负与分割和为一，四线性读数的模至多为该有限和的一致范数乘公共紧支截断的四重读数，故可连续延拓。

在 $L$ 上选一枚固定非负光滑大窗 $F$，使 $G F\ge c>0$。例如令 $F$ 在 $L+Q_2$ 上至少为一，使用单位盒协方差质量的正下界。由正性，
$$
      c^4 \int\prod_{i=1}^4 m v(z_i)\,d\mathcal A_m
            \le \mathcal A_m((F+mv GF)^{\otimes4})
            =\mathcal A(F^{\otimes4}) .
$$
故 $\mu_m=\prod_{i=1}^4 m v(z_i)\,\mathcal A_m$ 在 $L^4$ 上有弱收敛子列。对支在 $K$ 的 $f_i$，展开逆变换得到
$$
           \mathcal A(f_1,f_2;f_3,f_4)
              =\int_{L^4}\prod_i(Gf_i+f_i/m)(z_i)\,d\mu_m .
$$
送 $m\to\infty$ 得 (1)。

## 从大窗到任意小的固定倍率

令 $0<t<1/4$，$h=t^{-3}\mathbf1_{Q_t}/8$，$M(t)=\int_{Q_t}G$。则
$$
          \mathcal A(h^{\otimes4})
                   \lesssim t^3 (M(t)/t^3)^4 .                       \tag{2}
$$
取 $K=Q_2$，以各 $\xi\in Q_1$ 平移 $h$。指示窗可直接用光滑上包络，或由 $\mathcal A$ 不在固定边界上带质量取得。平移不变性、(1) 及四次 Hölder 将左侧上界化到
$$
              C\sup_{z\in L}\int_{Q_1}|(G h)(z-\xi)|^4\,d\xi .
$$
$|z-\xi|\le 2t$ 时按行和至多付 $C M(t)/t^3$ 每腿。外侧半径 $s\ge2t$ 的二进壳上，按位置比较及滑动红外，至多付
$$
               C M(s)/s^3\lesssim (t/s) M(t)/t^3 .
$$
因此外壳相对于小球费用仅须再求和 $\sum_s t/s$，得 (2)。

在原格上，这给出
$$
 \boxed{\qquad
       \limsup_{R\to\infty}
        \frac{D_{\lfloor tR\rfloor}}{D_R}
             \left(\frac{X_R}{X_{\lfloor tR\rfloor}}\right)^2 t^3
             \le C
               \qquad(0<t<1/4).
 \qquad}                                                           \tag{3}
$$
确实 $A_R=G_{\rm lat}(f_R,f_R)$，故 $\mathcal A(h^{\otimes4})$ 为
$(A_{\lfloor tR\rfloor}/A_R)^2 D_{\lfloor tR\rfloor}/D_R$ 的极限，位置边界的取整不影响计算。而 $A_{\lfloor tR\rfloor}/A_R$ 与
$t^{-3}X_{\lfloor tR\rfloor}/X_R$ 可比，后者在极限中与 $M(t)/t^3$ 可比。用 (2) 化简即得。常数只依赖 (1) 的历史常数和固定模型，尤其不依赖 $t$。上极限也可在所有满足这些统一界的列上取，若失败对所给 $t$ 抽取上述共同极限即可。

由普通历史，(3) 特别给出 $D_{\lfloor tR\rfloor}/D_R\lesssim t^{3-2\rho}$ 的上极限。要用它排除高斯列，需保留内端的相对亏损。在任一固定比序列 $t_j\downarrow0$ 上，若 $\liminf_R D_{\lfloor t_jR\rfloor}/D_R$ 有不依赖 $j$ 的严格正下界，就与两项历史下的高斯聚点矛盾。这里的内端下界没有预设其本身达到非高斯量级。
