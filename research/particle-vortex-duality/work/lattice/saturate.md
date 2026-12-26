# 大质量单极的全部热斜率集中于各端

**研究推导，待复核。** 用[局部热响应](../gauge/dose.md#结论)、[一端响应](../gauge/plateau.md#一端的响应)及[微观热场](cloud.md#联合概率律)。这里的导数为质量平方方向。固定 $\lambda$ 的紧区间 $I=[\lambda_0,\lambda_1]\subset(0,\infty)$，$m\to\infty$，每份物理质量平方增量为 $t=\lambda m^2$。时间与空间均用物理长度，真实电荷 $e$ 固定。

## 两种响应

分别取以下两种 $A(t)$ 及 $D_t$，均取右连续值。

* 互异固定物理点 $y_j$，整数荷 $1\le|d_j|\le8$，总和零。$A(t)$ 为定标后的无源真实配分比 $\mathcal M_{\boldsymbol d,t}(\boldsymbol y;0,0)$，$D_t=D_{t,q}$。
* 单个 $y_1=0$ 和 $1\le |d_1|\le8$。$A(t)=a_{d_1}(t)$ 为[平台的平方根](plateau.md#结论)，$D_t=D^\infty_{d_1,t}$ 按[另一端已经送走](../gauge/leg.md#热窗的一端值)的归一热律读取。$t$ 足够大时平台严格正。

两种情况下 $D_t$ 均为
$$
             D_t(f)=\frac1{2e}
                 (E_{t,0}T(f)-E_{t,\mathrm{charge}}T(f)).
$$
记 $\sigma=\sum_j p_{d_j}$，$p_d=\Delta_d$。令
$$
       B_m(\lambda)=\log A(\lambda m^2),\qquad
             \mu_{m,\lambda}(dx)=m^2 D_{\lambda m^2}(dx).
$$


## 结论

作为 $I$ 上有限测度，以总变差范数有
$$
  \boxed{\quad
       0\le\mu_{m,\lambda}(\mathbb R^3)\,d\lambda\le dB_m,
       \qquad
       \left\|dB_m-\frac{\sigma}{2\lambda}\,d\lambda\right\|_{\rm TV}
       +\int_I\left|\mu_{m,\lambda}(\mathbb R^3)
                         -\frac{\sigma}{2\lambda}\right|d\lambda
                                                      \to0 .
       \quad}                                                       \tag{1}
$$
因而奇异部分的总量趋零，质量轴上可能有的原子也包括在内。此式没有在每个单独的 $\lambda$ 保证全空间热响应有限。

把物理空间按最近的 $y_j$ 分为 $E_j$，等距处任意分配，令 $\mu_{m,\lambda}^j$ 为 $\mu_{m,\lambda}|_{E_j}$ 按 $x\mapsto m(x-y_j)$ 推前。对任意有界连续 $f$，有
$$
   \boxed{\quad
       \int_I\left|\mu_{m,\lambda}^j(f)
              -\tfrac12\int f(z)H_{d_j,\lambda}(z)\,dz\right|
                                                d\lambda\to0 .
         \quad}                                                     \tag{2}
$$
紧支连续 $f$ 时直接在 $\lambda$ 上一致收敛。这里 $H$ 是[单荷造成的额外减少量 (3)](cloud.md#局部热场)。故每一端的总贡献为 $p_{d_j}/(2\lambda)$。例如
$$
 \lim_{m\to\infty}\int_I
      \mu_{m,\lambda}\{x:\min_j|x-y_j|>R/m\}\,d\lambda
       =\frac{\sum_j d_j^2}{96 R}
               \int_I\lambda^{-3/2}\,d\lambda+O_I(R^{-3})            \tag{3}
$$
在 $R\to\infty$ 时成立。


## 一端和两端的局部极限

在多点情况下，直接由[真实点表的热律 (1)](cloud.md#联合概率律)得到每个固定紧支光滑 $f$ 的
$$
           \mu_{m,\lambda}^j(f)
                      \ \longrightarrow\
                  \tfrac12\int f(z)H_{d_j,\lambda}(z)\,dz .          \tag{4}
$$
左侧 $m^2/(2e)$ 的系数即 $U_{j,m}/2$ 的尺度。证明容许 $\lambda$ 随 $m$ 趋于 $I$ 中任一点，右端连续，故一致。局部质量由非负光滑截断上界，得紧支连续测试。

一端情况下，先说明[紧支质量改变公式 (5)–(7)](surround.md#先把质量改变限在各点附近)对于一对反荷在 $0,y$、$|y|\ge1$ 仍有一致结论。对任意移动列取一根坐标使相应投影间隔至少 $1/\sqrt3$。在分布极限中[远隔两窗](separated.md#结论)不要求上界，$D(q_{\boldsymbol z})$ 的各导数也有共同界。整组平移时只需在两点之间作一次切分，镜射距离可取固定正数，两端的反射平方只用一对这样固定距离的点及两份热改权，平移不变与齐次上界即可。由此近反射比较与 (7) 对 $|y|$ 不用上界。将真实热改权公式先用实参数取在足够小的一个区间内，按正常族提取一次导数，得 (4) 的两点版本对所有 $|y|\ge1$ 成立。


现在先在各自固定 $m,\lambda$ 送 $|y|\to\infty$，按[一端热场 (1)–(2)](../gauge/leg.md#热窗的一端值)正得到 $D^\infty_{d_1,\lambda m^2}$。一致性遂给 (4)。同一证明给一端上热场的[特征函数 (1)](cloud.md#联合概率律)中对应单个中心的因子，含全部固定阶混合矩。这一步是先送平台、再送质量的结果。

## 正测度饱和

在 $A(t)$ 可微的点，对于任一紧支光滑 $0\le f\le1$，局部升质量 $uf$ 的配分增益不超过全空间升 $u$ 的增益。多点用[真实配分序](../current/unique.md#真实磁通倾斜的质量序)，一端用[平台的导数测度](../gauge/plateau.md#振幅的导数测度)。取右导数并用可数个递增光滑盒，即有
$$
                \mu_{m,\lambda}(\mathbb R^3)\,d\lambda\le dB_m.
$$
$D_t\ge0$ 来自[热场随机序](../gauge/dose.md#热场的随机序)。一端的正序由远端极限传来。即使另有奇异增量，上界作为测度也成立。

由[多点首项 (1)](maximal.md#结论)或[单端首项 (2)](plateau.md#结论)，对 $\lambda\in I$ 及其两侧小余量，
$$
        B_m(\lambda)=\sigma\log m+C+\tfrac{\sigma}2\log\lambda+o(1)
$$
一致成立，故 $dB_m(I)\to\int_I \sigma/(2\lambda)\,d\lambda$，两端可能的原子均为 $o(1)$。

另一方面 (4) 用固定 $0\le\chi_R\le1$，在半径 $R$ 球上一，给总量的下界。由[单端总量 (4)](cloud.md#局部热场)，令 $R\to\infty$ 即得
$$
       \sup_{\lambda\in I}
             \left(\frac{\sigma}{2\lambda}
                         -\mu_{m,\lambda}(\mathbb R^3)\right)_+
                                                           \to0.
$$
确实 $\lambda\in I$ 的各个尾部都受 $H_{d_j,\lambda_0}$ 这一可积函数控制。负差的一致消失及两端积分的夹逼给 (1) 第二项。$dB_m$ 多出的部分非负且总量趋于零，给第一项。再由 (4) 可知删去各个半径 $R/m$ 球后的实际总量按 $\lambda$ 积分一致紧，故 (2) 也成立。极限在球面上无质量，可以用开球、闭球逼近，最后代入[远端展开](cloud.md#远端首项)取得 (3)。
