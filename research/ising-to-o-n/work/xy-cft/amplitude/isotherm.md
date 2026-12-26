# 只保留二阶矩半径内的实际场端

**研究推导，待复核。** 三维最近邻临界自由 XY，假设[非零全格距磁场极限](../normalization.md)。用[真二荷指数](../pole/exponent.md)的记号
$$
       q=2\Delta,\quad D=D_2,\qquad
           1<q<D\le3/2,\qquad \kappa=D/\Delta .
$$
在全格齐次正纵场 $h>0$ 下，$M=M(h)$ 为磁化，$K_h$ 为横向二点，$\chi=\sum_y K_h(0,y)=M/h$，
$$
       \xi^2=\frac1{2\chi}\sum_y y_1^2 K_h(0,y),\qquad
                 \rho=hM\,\xi^2 .
$$
$\rho$ 即[正场刚度](../../infrared/stiffness.md#与正场的对接)。不把 $\xi$ 与指数质量互为倒数当成输入。令 $T_R$ 为[标准柱](../../large-charge/frequency.md)角曲率。

## 结果

记
$$
      A=\frac{\kappa(q-1)}q,\qquad
      d_*=\kappa-1+\frac{(3-D)\kappa}{q(D-1)},\qquad
      a_*=\frac A{d_*}.
$$
则对每个 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
   M(h)&\lesssim_\epsilon h^{1/d_*-\epsilon},\\
   \rho(h)&\lesssim_\epsilon h^{a_*-\epsilon},
                          &&(0<h\le1),\\
   T_R&\lesssim_\epsilon R^{\,1-3a_* /(2-a_*)+\epsilon}
                          &&(R\ge1).
 \end{aligned}}                                                      \tag{1}
$$
若等温线指数 $\delta$ 存在，即 $M(h)=h^{1/\delta+o(1)}$，则[二荷下限](natural.md)与 (1) 合给
$$
                          1+\kappa\le\delta\le d_* .
$$
这里尚未得到 $\delta=(3-\Delta)/\Delta$。在 $D$ 严格大于 $q$ 时，$d_*$ 严格小于只用 $\chi\lesssim \xi^{3-q+o(1)}$ 所得的
$$
                   1+\frac{(3-q)(2-A)}{q-1}.
$$

## 以截断磁化替换裸行和

取 $r=\lceil4\xi\rceil$。由立方对称，$Q_r$ 外的横向行和至多 $6\chi\xi^2/r^2$。保持原来普通边，只把外场改成 $\tilde h=h\mathbf1_{Q_r}$。横向核随场不增，故
$$
       M/2\le \sum_{Q_r} h K_h(0,y)
               \le \sum_{Q_r} h K_{\tilde h}(0,y)
                      = m_{\tilde h}(0) .
$$
等式是共同转角 Ward 恒等式。令 $a_r=G_\infty(0,r e_1)^{1/2}$ 为零场磁化单位，对任一 $2<p<\kappa$ 用[正磁窗的逐点上界 (2)](../arm/spread.md#结论)，得到
$$
        M\lesssim_p a_r(h r^3 a_r)^{1/(p-1)},\qquad
        M^{p-1}\lesssim_p h r^3 a_r^p .
$$
因此
$$
            \chi \lesssim_p r^3 a_r^2 (a_r/M)^{p-2}.              \tag{2}
$$
若 $M/a_r$ 发散，这比撤场后的行和多保留了严格负幂。取 $p$ 充分接近 $\kappa$，用 $a_r=r^{-\Delta+o(1)}$ 及临界 $\xi\to\infty$，得
$$
            M^{\kappa-1}\lesssim_\epsilon
                                h \xi^{3-D+\epsilon}.              \tag{3}
$$

## 使用两次刚度等式

由[正场二荷截断 (6)](../arm/orientation.md#在临界谱中的改进)及 $U(h)\lesssim_\epsilon M(h)^{\kappa-\epsilon}$，
$$
    \rho\lesssim_\epsilon
             M^{A-\epsilon}+(hM)^{(q-1)/(q+1)-\epsilon}.             \tag{4}
$$
这里普通二点幂取任意略小于 $q$ 的数。设 $0<\epsilon'<1$ 固定。若已经有 $h\ge M^{d_*+\epsilon'}$，即得所需的磁化上界。否则
$$
     (d_*+1)\frac{q-1}{q+1}>A
$$
使 (4) 的第二项可被第一项吸收；这一严格不等式只要求 $(3-D)/(D-1)>1$。故 $\xi^2=\rho/(hM)\lesssim_\epsilon M^{A-1-\epsilon}/h$。代入 (3) 后
$$
          M^{2(\kappa-1)+(1-A+\epsilon)(3-D+\epsilon)}
                       \lesssim_\epsilon h^{D-1-\epsilon}.
$$
当 $\epsilon\downarrow0$ 左边指数除以右边指数趋于
$$
      \frac{2(\kappa-1)+(1-A)(3-D)}{D-1}
           =\kappa-1+\frac{(3-D)(\kappa-A)}{D-1}=d_*.
$$
先选 $\epsilon'$，再令 $\epsilon$ 充分小，得到 (1) 第一行。回代 (4)，用同一严格不等式得到第二行。若用原来的裸行和代替 (2)，即把 (3) 左边的 $\kappa-1$ 换成一、右边的 $D$ 换成 $q$。所得商减去 $d_*$ 等于
$$
             \frac{(D-q)[\,2(2-A)-2(q-1)/\Delta\,]}
                        {(q-1)(D-1)}  .
$$
严格性也可直接看：在 $\xi=M^{-(\kappa-A)/(D-1)+o(1)}$ 处，$a_{\lfloor\xi\rfloor}/M$ 有严格正幂，因为 $\Delta(\kappa-A)/(D-1)=D/[q(D-1)]>1$。

在标准柱曲率历史纪录 $T=T_R$ 处用[单频估计 (2)](../../large-charge/frequency.md#单点估计)，
$$
                T\le C R\rho(\sqrt T/R^2)
                     \lesssim_\epsilon R^{1-2(a_*-\epsilon)}
                                                  T^{(a_*-\epsilon)/2}.
$$
整理后在任意 $R$ 以前取最后纪录得到 (1) 第三行。以上仍是正幂上界。
