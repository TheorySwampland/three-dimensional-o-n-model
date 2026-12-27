# 两处二荷的逐壳估计与单点响应

研究推导，待复核。保持[两端包络](double.md)的 $N=3,4$、实际有限周期、$q,h\ge0$ 及记号。令 $V=L^3$，$\chi_2=\sum_x p_x$。对任一允许的 $R$，
$$
 \boxed{\begin{aligned}
   \sum_x k_x^2(r_x^2+t_x^2)
     &\le C R^{240}+C\theta_R^2\sum_x k_x^2 ,\\
   \chi_2+\sum_x w_x^2/S^2
     &\le C\Theta(u)^2\left(\sqrt S+S^2/V\right).
 \end{aligned}}                                                    \tag{1}
$$
第一行可将 $240$ 换成较小的固定数，这里只用于与第二行的 $\sqrt S$ 比较，下面直接给出压低近处的办法。第二行余下的 $S^2/V$ 在有序图上不能随意丢弃。

## 局部化

只看 $R$ 大、$m/X_*=\theta_R\le1$。令 $D_*=R^{80}$，$n\ge D_*$，记
$$
    E_n=\{x:n\le|x|<2n\},\qquad
       S_n=\sum_{n/2\le|x|\le 3n}k_x .
$$
沿用[两端包络](double.md)的 $F_x,J_x,K_x$，有
$$
 \begin{aligned}
  \sum_{E_n} F_x&\le C m S_n,\qquad
       \sum_{E_n}J_x\le C m^2 S_n,\\
  \sum_{E_n}F_x^2/K_x&\le C m^2 S_n+C R^{30}/n .
 \end{aligned}                                                     \tag{2}
$$
确实在该页 (4) 平移平均根时，外窗可只按距胞在 $n+O(R)$ 到 $2n+O(R)$ 之间的点求和。该页 (9) 中，三路全跨窗的贡献同样用 $S_n$。其余项接回 $i,j$ 链后仍有 $n-O(R)\le|i-j|\le2n+O(R)$，所以对 $i$ 分格后的 $j$ 外窗只需保留上述范围。$T_{i+Q_R}^2$ 和 $T_{j+Q_R}^2$ 两项对称，于是得到 (2) 第一行。

在[四阶平移](smooth.md)中只将起始点限制到 $E_n$，则 $A$ 可改在 $E_n$ 的 $O(b+R)$ 邻域求和，另一项中的 $D$ 换成 $n$。取 $b=R^{10}$，仍有足够余量把这些邻域放在 $S_n$ 的范围。照[两端包络 (5)](double.md#一枚近端)，(2) 第二行的额外误差至多
$$
 C X_* R^2 b^2 (R^3+m)/n\le C R^{28}/n.
$$
其余项以 (2) 第一行支付，得到所写的稍粗形式。回到换端和六点交换即有
$$
       \sum_{E_n}k_x(r_x^2+t_x^2)
                  \le C\theta_R^2 S_n+C R^{30}/n .                 \tag{3}
$$
换端中的 $\sum_y F_y$ 仍用整图 $C m S$，因为它已乘上局部的 $K_x$。

## 从壳和到平方

逐个二进 $n\ge D_*$，令 $d_n=\max_{E_n}k_x$，略去空壳。需要
$$
                      \sum_n d_n S_n\le C\sum_x k_x^2 .             \tag{4}
$$
给出有限周期的细节。轴向反射给 $d_n\le k_{n e_1}$，且轴值随距离不增。在 $n e_1$ 附近沿[局部基](smooth.md#局部基)的任一方向 $v$ 平移一步 $2v$，变化至多 $C k_{\lfloor c_1n\rfloor e_1}/n$。事实上将该页反射 Cauchy 用一次前差与不作差的测试。反射平方的上界可用 $k_{\lfloor c_1n\rfloor e_1}$，因为向镜面移动 $c' n$ 步后，各自与镜像的距离仍至少 $c_1 n$。一次前差的平方是反射内积的中心二差，由四差非负及大步二差公式压低到该上界的 $C/n^2$ 倍。于是可对基坐标中宽 $\delta n$ 的偶点窗作平均，
$$
       k_{n e_1}
         \le C\delta^{-3} n^{-3}
               \sum_{n/2\le |x|\le 3n/2}k_x
                           + C\delta k_{\lfloor c_1n\rfloor e_1}.
$$
对从一开始的二进 $n\le L/2$，乘 $n^{3/2}$，取序列二范数。选择 $\delta$ 充分小，末项以轴向单调及向下有限档吸收，有限小 $n$ 直接用 $k_0$。主项用 Cauchy 及壳重叠，得 $\sum_n n^3 d_n^2\le C\sum_x k_x^2$。再对 $S_n$ 用 Cauchy 即得 (4)。若 $D_*$ 不是二的幂，从不小于它的首个二进数开始，少去的点并入近处。

将 (3) 乘 $d_n$ 求和，误差至多 $C R^{30}/D_*$。近处用 $r_x,t_x\le2$ 及点数，得 (1) 第一行。为证第二行，先由非零频率红外 $0\le\widehat k(p)\le C/|p|^2$ 及 $\widehat k(p)\le S$ 得
$$
                 \sum_x k_x^2\le C\sqrt S+S^2/V .
$$
这里在 $|p|=S^{-1/2}$ 处分开两部分即可。对近处也可再缩小[两端包络](double.md)的 $\eta$，把其 (3) 中 $S\ge c R^{260}$ 改成 $S\ge c R^{520}$，只须把局部输运的适用范围放到 $R^{520}$，误差取 $R^{-3000}$。由 $\theta_R\ge c R^{-3}$，$R^{240}\le C \theta_R^2\sqrt S$，故第二行成立。$R$ 有界时用平凡界及同一平方和估计。

## 对三分量宽度测试的作用

用[场路宽度](width.md)中的 $Q_L,L_*,b$，该处各向同性 $S$ 写作 $S_0$。若 $0\le q\le Q_L$、$\chi_q\le2S_0$、$V\ge S_0^{3/2}$，且全段都在上面的 $u$ 邻域，则本页 (1) 给出
$$
       \chi_2(q)\le C \Theta(u)^2\sqrt{S_0}.
$$
故在三分量，若
$$
             Q_L\Theta(u)^2\sqrt{S_0}\le C_0 b ,
$$
则[宽度条件 (4)](width.md#若相界比平均步数倒数还窄)自动成立。例如 $Q_L L_*\to0$、$b L_*\ge c\Theta(u)^2\sqrt{S_0}$ 时便必须出现该页 (3) 的长尾。这个充分条件尚未在任意趋近临界的正场序列上证明。
