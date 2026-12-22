# 纵向与横向的联合低频公式

沿用[有序相纵向系数](coefficient.md)的 $N,\beta,m,T,z,\rho,A=m^2/\rho,\lambda=A/m$。令 $L_h(x)=\operatorname{Cov}_h(T_0,T_x)$。对每个 $h>0$ 取正场平移不变 Gibbs 态，对 $h=0$ 取沿 $T$ 的零场纯态。以下为研究证明，待复核。

## 结论

在 $h\ge0,\ h+|k|^2\to0,\ h+|k|^2>0$ 时，沿任意比例有
$$
 \boxed{\qquad
       \widehat L_h(k)\sim
          \frac{(N-1)\lambda^2}{8\pi |k|}
                      \arctan\frac{|k|}{2\sqrt{\lambda h}} .
       \qquad}                                                       \tag{1}
$$
$h=0$ 取反正切为 $\pi/2$，$k=0$ 取连续延拓。仅用[正场纵向系数 (1)](coefficient.md)已经给出 $k=0$ 的渐近，但还不能把 $h$ 直接取为零。

令 $R\to\infty,\ R^2h_R\to a\in[0,\infty)$，则在 $x\ne0$ 的紧集局部一致，
$$
 \boxed{\quad
      R^2 L_{h_R}(\lfloor Rx\rfloor)
                    \longrightarrow
      \frac{(N-1)\lambda^2}{32\pi^2}
                     \frac{e^{-2\sqrt{\lambda a}|x|}}{|x|^2}.
       \quad}                                                        \tag{2}
$$
包括任意固定阶缩放差分。特别地 $L_0(x)\sim (N-1)K_0(x)^2/(2m^2)$，其中 $K_0$ 为一个横向坐标的二点。

[纵向 Wick 平方极限 (2)](coefficient.md)有全部混合矩收敛。可同时取任意有限组实表 $f_R,g_R$，一致有界，支撑在同一有界物理盒，按格胞延拓分别弱星趋于 $f,g$。此时
$$
  \begin{aligned}
        R^{-5/2}\sum_i f_{R,i} z_i&\Longrightarrow \Phi(f),\\
        R^{-2}\sum_i g_{R,i}(T_i-M(h_R))
             &\Longrightarrow -\frac1{2m}\sum_{\alpha=1}^{N-1}
                                               :\!(\Phi^\alpha)^2\!:(g).
  \end{aligned}                                                       \tag{3}
$$
$\Phi$ 为协方差 $C_a=A(-\Delta+\lambda a)^{-1}$ 的独立同分量高斯场。也可与[流场的联合极限](../../continuity/crossover.md#联合低频公式)合用，保留该文 $R^{-3/2}$ 流和横向场的联合律，纵向只由此横向场给出。

## 一　固定小块

对通常的 Schwartz 采样，[磁窗矩 (1)](window.md)按单位物理立方体求和，给出纵向 $R^{-2}$ 归一后各阶矩的统一界。横向及角流已有同类界。因而[系数定理 (2)](coefficient.md)已有的联合依律收敛可以传全部混合矩。加入角流时，任一联合子列聚点中纵向在给定横向后是确定的，故同样成立。

下面证明允许快速振荡的 (3)。横向在通常采样下用[联合低频定理](../../continuity/crossover.md)。为传到格胞测试，用 $K_{h_R}(x)$ 的 $C/(1+|x|)$ 界以及离零缩放极限，见该文[谱及位置的局部紧性](../../continuity/crossover.md#一谱的局部紧性)和[自旋的任意频率](../../continuity/crossover.md#二自旋的任意频率)。在固定物理盒内，二点核对应 $R K_{h_R}(i-j)$ 的分片常数延拓在两变量 $L^2$ 中收敛到 $C_a(x,y)$。确实对 $|x-y|<u$ 的平方积分上极限至多 $Cu$，外部局部一致。故协方差的极限对上述弱星测试也成立。将每个极限测试用光滑函数作 $L^2$ 逼近，得横向联合收敛。统一的高阶矩由高斯支配及绝对值权的块估计给出，因此全部混合矩也传递。

取 $0<\epsilon<1/4$，$n$ 为不超过 $\epsilon R$ 的最大二次幂。由[局部二次逼近 (2)](window.md)，纵向量在任一固定阶范数中可以用 $R^{-2}[G_n(g_R)]$ 代替，误差上极限至多 $C_p\sqrt\epsilon$。这里 $[\,\cdot\,]$ 为中心化。取子列使 $n/R\to u\in[\epsilon/2,\epsilon]$。在对齐原点、边长 $u$ 的物理立方块 $B$ 中记 $g_B$ 为 $g$ 的均值。由上一段，近似量的极限是
$$
    -\frac1m\sum_{\alpha,B}\frac1{|B|}
      \left[\Phi^\alpha(g\mathbf1_B)\Phi^\alpha(\mathbf1_B)
                          -\tfrac12 g_B\,\Phi^\alpha(\mathbf1_B)^2\right].
                                                                    \tag{4}
$$
只须取接触固定支撑盒的有界多个块，边界因舍入移动的体积趋零。

## 二　去掉小块

(4) 在 $u\downarrow0$ 时于各固定阶范数趋于 (3) 右边。给出二阶证明，高阶由二次高斯多项式的矩界得到。对一个坐标，乘积中心化后按两种交叉连接计算二点。若两块距离大于 $2u$，块间核由中心距离的倒数乘常数控制；更近时，两块平均核至多 $C/u$。同样，块与一点的平均核至多 $C/(u+\mathrm{dist}(x,B))$。这些估计在每枚腿乘有界权后仍成立。故 (4) 的方差及其与目标 Wick 平方的交矩中，距离至多 $v$ 的部分在 $u<v$ 时绝对值至多 $C(v+u)$，目标自身由核平方可积给 $Cv$。交矩可先在 Wick 平方的定义中作光滑化再送零，使用同样估计。

在距离大于固定 $v$ 的部分，核在各块内的振荡一致趋零，可取一个代表值。每个块的两腿系数之和恰为 $|B|g_B/2$，因而这时方差和交矩都趋向目标的方差在相同区域的积分。送 $v\downarrow0$ 即得二阶收敛。高阶界例如将实二次型对角化为 $\sum_j a_j(G_j^2-1)$，$G_j$ 独立标准高斯，各偶次矩至多为 $C_p(\sum_j a_j^2)^{p/2}$，由展开后没有单重指标可见。以二阶完备化传给一般 Wick 平方。于是 (3) 对全部实尺度成立，包括全部混合矩。

## 三　谱与位置

第一节在任意非零 Schwartz 测试上给出方差取等。[纵向谱 (2)–(5)](../../continuity/longitudinal-spectrum.md#结论)遂在每条 $R^2h_R\to a$ 的序列上给 (2) 及离零的
$$
      R^{-1}\widehat L_{h_R}(p/R)\to
            F_a(p)=\frac{(N-1)\lambda^2}{8\pi |p|}
                           \arctan\frac{|p|}{2\sqrt{\lambda a}},
$$
收敛在离零紧集上光滑成立。这里使用取等论证来排除该文允许的额外正谱和接触项。横向的相同缩放使用一次幂 $R$ 及 $C_a$，故得严格零场的位置比值。

最后取 $R=(h+|k|^2)^{-1/2}$，沿子列令 $(R^2h,Rk)\to(a,p)$。若 $p\ne0$，用上式。若 $p=0$，则 $a=1$。谱在零处最大且沿各轴不增，故用[零频取等 (1)](coefficient.md)作上界，对下界先取各坐标模均为固定小数的频率，再送该数趋零。两者都给 $F_1(0)$。这证明 (1)，不用严格零场谱在原点有限。
