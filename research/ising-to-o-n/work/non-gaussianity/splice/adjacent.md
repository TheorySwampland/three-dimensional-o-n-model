# 首穿边与同层相邻边的旋转项

**研究推导，待复核。** 使用[水平作用的割上转移](carry.md)。在整份旋转中以真实首穿位置 $p$ 作公共参照，则首穿边自己以及同层相邻的四条割边，合计的绝对响应趋零。此处没有把原普通桥限制成只穿一次，也未要求首穿测试只看穿边。

## 结论

保留[转移能量式 (4)](carry.md#同时读出两类能量)的全部设置，$h\ge f,g$，$t>0$ 固定。总荷为一的表记为 $n$，置
$$
     q_j^-=n-\mathbf1_{j-},\qquad q_j^+=n+\mathbf1_{j+},
     \qquad B=B_R,\qquad m=m_R .
$$
负指数的整项作零。写
$$
 \begin{aligned}
 A_j^-&=\sqrt{2n_{j-}}\,\partial_j B(q_j^-),&
 A_j^+&=-\sqrt{2(n_{j+}+1)}\,\delta_j B(q_j^+),\\
 G_j&=\sqrt{2n_{j-}}\, B(q_j^-)\partial_jm(q_j^-)
     +\sqrt{2(n_{j+}+1)}\, B(q_j^+)\partial_jm(q_j^+),\\
 E_j&=A_j^-\big[m(q_j^-)-m(q_j^+)\big],\\
 L_{pj}&=(A_j^-+A_j^+)\big[m(q_j^+)-m(q_p^-)\big].
 \end{aligned}
$$
在 $Y_{L,p}\ne0$ 处必有 $n_{p-}\ge1$。这里将两项统一到 $q_j^+$ 上，因而 $L_{pp}$ 本身也计入能量。由 $D B_R=0$，有
$$
         D(B_Rm)(n)=\sum_j(G_j+E_j+L_{pj}).
$$
因此在 W 下，[前文 (5)](carry.md#原桥的配对)为
$$
    M_\chi(f,g)=\int\sum_{p,j}Y_{L,p}^\chi (G_j+E_j+L_{pj})\,
                           d\lambda+o(1)                            \tag{1}
$$
一致于 $0\le v\le v_0$。公共参照只在求和式内更换。

令 $I$ 为任一预定至多 $R^A$ 个位置的集合。记 $j\simeq p$ 为同点或同层最近邻。则不用 W 有
$$
 \boxed{\quad
   \int_0^{v_0}\!\!\int\sum_{p\in I,\, j\simeq p}
      |Y_{L,p}^\chi|\big(|G_j|+|E_j|+|L_{pj}|\big)\,d\lambda\,dv
                      \ \lesssim_{t,A}\ \frac{\log^C(2+R)}{\sqrt R}.
       \quad}                                                       \tag{2}
$$
常数指数 $C$ 可依赖 $N$。在 (1) 先用 $v$ 的均匀平均，便可抹去这些位置。对于前两项 $G_j,E_j$，还可把 $j\simeq p$ 扩大为每个 $p$ 预定至多 $L$ 个位置，所有候选列落在另一预定多项式盒，右侧再乘 $\sqrt L$。

## 截断

记 $K=\log(2+R)$。可在 (2) 中只考虑
$$
             n_{i+}+n_{i-}+|y_i|\le C_0 K,\qquad i=p,j .            \tag{3}
$$
这一步对所有预定多项式多个 $(p,j)$ 同时适用，$C_0$ 按所需负幂取大。说明其正权。由 $h\ge f$，
$$
  \sum_p |Y_{L,p}^\chi|\le T_v^* B_c(z_f)\le t^{-1} H_L .
$$
又 $|m|+|\partial_jm|\lesssim R$，$|\partial_j B|\le c B$。因此所需的尾积分至多是 $R$ 的固定幂乘以
$$
       H_L C_{j-}H_R,\qquad H_L C_{j+}^*H_R                         \tag{4}
$$
两种正权在所述尾集上的积分，附加至多一个 $1+|y_j|$。

每种正权下任一指定 $n_{i+}+n_{i-}$ 及 $|y_i|$ 都有一致指数矩。给出直接计算。用割因子的指数展开，记 $d_{i\pm}=cz_{x_i}^{(\pm)}/\sqrt2$，其中 $z^{(+)}=z,\ z^{(-)}=\bar z$。正常右侧因子在两列中的系数恰为 $d^n/\sqrt{n!}$。乘 $e^{\epsilon(n_{i+}+n_{i-})}$ 相当于将这一个位置的两个 $d$ 同时乘 $e^\epsilon$。$C_{j+}^*$ 直接给系数 $d_{j+}$。若有 $C_{j-}$，先将它与计数指数交换，至多多出 $e^\epsilon$，然后按
$$
           T_v C_{j-}=\left(C_{j-}
                         +v\sum_k S_{kj}C_{k+}^*\right)T_v
$$
移到中心，剩下的 $C_{j-}$ 可转到左半图成为消去。因此在原图积分中只多出有界插入以及指数中有界的改动，改动只涉及指定点的割边和首层邻边。对 $y_i$ 的任意一分量乘 $e^{\pm y_i^\alpha}$，在 $T_v$ 的高斯增量以及中心高斯各积一次，新增指数也一致有界，因为 $S$ 的行绝对和有界。粘回真实自旋后用辅助场的统一指数矩即可。由此得到 (3) 外任意负幂的误差。

在 (3) 内有
$$
   |A_j^-|+|A_j^+|\lesssim K^C H_R(q_j^+).                          \tag{5}
$$
非平凡处是 $n_{j-}>0$。一对反号腿给
$$
    \frac{H_R(q_j^+)}{H_R(q_j^-)}
     =\frac{J}{2\sqrt{(1+n_{j+})n_{j-}}}
           \nu_{q_j^-}(|z_{x_j}|^2).
$$
固定其余可见自旋和全部内部角计数后，$x_j$ 处除可见线性场和有界二次势外，只有 $|z_{x_j}|$ 的非负幂。这个幂只会增大所求均值。对线性场长度 $d$，在可见方向的极点旁取角距离 $\asymp(1+d)^{-1/2}$ 且平面投影长度同阶的球面片，其相对面积至少 $c_N(1+d)^{-(N-1)/2}$，指数权至少为最大值的固定比例。由 $d\lesssim 1+|y_j|$ 得 (5)。

## 同点添对与微分

对每列 $j$ 置 $W_j=\sum_p Y_{c,p}$，求和只取预先选定该列的 $p$。则
$$
         \sum_j W_j^2\le L B_c(z_f)^2 .
$$
左侧转移以后的相应向量为 $T_v^* W_j$。在 $q_j^-$ 处要按权 $H_R/H_L$ 估计其平方，乘 $\sqrt{n_{j-}}$ 后恰为
$$
       C_{j-}^* T_v^* W_j=
         T_v^*\left(C_{j-}^*+v\sum_k S_{kj} C_{k+}\right)W_j .
$$
同样在 $q_j^+$ 处乘 $\sqrt{n_{j+}+1}$ 得 $C_{j+}T_v^*W_j=T_v^*C_{j+}W_j$。对任意向量 $U$ 有
$$
       \int |T_v^*U|^2 H_R/H_L\,d\lambda\le\int |U|^2\,d\lambda      \tag{6}
$$
由核 Jensen 及 (2) 的转移恒等式得到，此处指[前文 (2)](carry.md#割上算子)。上述向量的中心平方和至多
$$
      C L\int \big(1+\max_k(n_{k+}+n_{k-})\big) B_c(z_f)^2\,
                       d\lambda \lesssim_A L K ,
$$
最大值只取候选列及其邻点，用的是[中心计数的尾界](raise.md#可按每份角计数重选位置)。

对 $G_j$ 两项分别在 $q_j^\pm$ 处用 Cauchy，取 $H_LH_R|\partial_jm|^2$ 和上述相应平方权，即由[转移能量 (4)](carry.md#同时读出两类能量)得到结论。对 $E_j$，用 (5) 和 $q_j^+=(q_j^-)^{jj}$。一份取 $H_L(q_j^-)H_R(q_j^+)|m(q_j^-)-m(q_j^+)|^2$。另一份在 $q_j^-$ 处取上述平方权，因 $H_R(q_j^+)\lesssim H_R(q_j^-)$ 且 $n_{j-}\ge1$，仍可使用 (6)。于是两类费用合计至多 $C_{t,A}K^C\sqrt{L/R}$。

## 在真实入点搬运

现在限于 $j\simeq p$。恰有
$$
           q_j^+=(q_p^-)^{jp}.
$$
由 (5) 和
$Y_{L,p}(n)=c\sqrt{n_{p-}/2}\,(T_v^*F_{c,p})(q_p^-)$，对 $L_{pj}$ 用 Cauchy。以 $q=q_p^-$ 记表，第一份取
$$
       H_L(q)H_R(q^{jp})|m(q^{jp})-m(q)|^2 ,
$$
已在 (4) 的转移能量内。每个 $(j,p)$ 固定后，$n\mapsto q$ 为单射。由 (3) 提出固定次的 $K$，第二份只需估
$$
      \int\sum_{p\in I,\,j\simeq p}
                 \frac{|T_v^*F_{c,p}(q)|^2}{H_L(q)}
                       H_R(q^{jp})\,d\lambda .                     \tag{7}
$$
因 $H_R(q^{jp})\le(C_{j+}^* C_{p-}^* H_R)(q)$，这两个消去算子与 $T_v$ 交换，故由核 Jensen，(7) 至多
$$
       \int\sum_{p\in I,\,j\simeq p} F_{c,p}(q)^2
             \frac{(C_{j+}^* C_{p-}^*H_c)(q)}{H_c(q)}\,d\lambda .
$$
若 $j=p$，比值至多 $J/2$。若 $j$ 邻于 $p$，比值恰为中心半图中一向水平边副本的条件期望。由[端点添腿比较 (1)](incident.md#有限图)，它至多
$$
                   C\big(1+\nu_{q+\mathbf1_{p-}}(K_p)\big),
$$
其中 $K_p$ 是接到 $p$ 的内部角边副本总数。故换回 $n=q+\mathbf1_{p-}$，利用
$$
    F_{c,p}(q)^2\lesssim Y_{c,p}(n)^2,\qquad
    \sum_p Y_{c,p}(n)^2\le B_c(z_f;n)^2\le t^{-2}H_c(n)^2 ,
$$
可把 (7) 界为
$$
          C_t\int H_c(n)^2\big(1+\max_{p\in I}\nu_n(K_p)\big)
                         \,d\lambda \lesssim_{t,A} K .
$$
最后一步只需条件 Jensen。对一个给定 $p$，在 $H_c(n)^2$ 下放大该处各角边权固定倍，粘回原图所得额外指数一致有界。于是任一 $K_p$ 有统一指数矩。以上给出 (2)。

由证明可见，真实入点标号 $p$ 在转移后仍携带一枚负腿。这一点用在 (7) 的单射及中心平方估计中。若 $j$ 离 $p$ 更远，$q_j^+=(q_p^-)^{jp}$ 仍成立，但该添对已没有 (4) 中的直接权重。
