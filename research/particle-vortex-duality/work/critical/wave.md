# 随机选频的单胞压强给出线性谱上界

**研究推导，待复核。** 使用[按物理质量选取三次源界](tune.md)的原齐次 GG 及固定参数。这里改用一个可数的光滑窗族，真空仍使用单一常质量、原始实磁通 $J=c_eY$。这使[尖点的对数上界](cusp.md#结论)提高到正比于动量的上界，并在[局部消失的检验](wavezero.md)中排除高频逃逸一项。所有结论都先逐格距送体积，再去格距，最后取物理长度 $R\to\infty$。

## 模板

固定非负非零 $\phi\in C_c^\infty(Q)$，$Q=(-1/2,1/2)^3$，且 $\phi$ 在 $[-1/4,1/4]^3$ 的邻域为一。令 $\ell=(i,k,\varepsilon)$，$1\le i\le3,\ k\in\mathbb Z^3$，$\varepsilon$ 取 $\cos,\sin$ 中的一种。置
$$
 \begin{aligned}
  L_k&=1+\log(1+|k|),\qquad d_k=L_k^{1/6}(1+|k|)^{-1/2},\\
  v_\ell(x)&=e_i\phi(x)\varepsilon(2\pi k\cdot x),\qquad
  h_\ell=d_k v_\ell,\qquad
  w_\ell=c_0(1+|k|)^{-8},\qquad \sum_\ell w_\ell=1 .
 \end{aligned}                                                       \tag{1}
$$
允许零窗。每轴偶数个边长 $R\in d\mathbb N$ 的立方，在各胞 $B$ 按轴向量反射复制 $X_{B,\ell}=R^{-1}J_N(h_\ell(\cdot/R))$。总胞数为 $n$。定义
$$
 \begin{aligned}
 M_{N,n}(t,s)&=E_{N,n;t}\prod_B\left(\sum_\ell w_\ell\cosh(sX_{B,\ell})\right),\\
 P_R(t,s)&=\lim_{N\to\infty}\lim_{n\to\infty}
                                       n^{-1}\log M_{N,n}(t,s),\\
 B_R(t)&=\max_{s\ge0} P_R(t,s)/(1+s^3).
 \end{aligned}                                                       \tag{2}
$$
符号 $P_R,B_R$ 只在本组指这些量。第一行也等于对各胞独立选 $\ell$ 及公平正负号后，将整张实表的矩母函数取平均。

## 结论

(2) 中两次极限存在，$P_R$ 关于 $(t,s)$ 局部一致，$B_R$ 连续不减。存在 $A_*<\infty$ 和有限 $t_0<t_1$，任一固定 $A>A_*$，每个充分大的 $R$ 可选
$$
                t_0<t_R<t_1,\qquad B_R(t_R)=A .                   \tag{3}
$$
任取这样的常质量及任一单侧，或取更低的单侧质量。对原始未倾斜真空的
$Z_R(v)=R^{-1}J(v(\cdot/R))$，有一份固定的连续 Schwartz 半范数 $\mathcal N$ 使
$$
 \boxed{\begin{aligned}
  \log E e^{Z_R(v)}&\le C_A(\mathcal N(v)^2+\mathcal N(v)^3),\\
  F_R(r)&\le C_A(1+r)\qquad(r>0).
 \end{aligned}}                                                     \tag{4}
$$
$F_R$ 是协方差乘子在 $\Pi_T$ 前的径向系数。遂有[全部联合弱律的紧性](tune.md#全部局部真空源)，包括各阶矩、所有接触、有限源整函数及无二次接触。二点紧性也适用于 $H^{1/2}$ 窗，场律在任意 $H^{-s}_{\rm loc}$、$s>2$ 中紧。若 $t_R\to t$，则有
$$
                 G(t,H_0)\le C A |H_0|^3,\qquad w_{t+}=0.           \tag{5}
$$

## 压强存在

先用有限个 $\ell$，将余下权给零窗。按[单一模板的压强证明](cusp.md#压强和-hessian)，将一胞对数权截断。它是有限组光滑窗的连续 Lipschitz 函数，斜率用 $|s|$ 乘最大模范数控制，故有[反射复制压强](../diagonal/tilted.md#结论)。在截断插值上用棋盘控制单胞尾。以下给出对无穷多窗也一致的方式。

记 $Y_B=\sup_\ell |X_{B,\ell}|$。对固定 $R$ 和所有充分细格距，用各窗离散二次范数至多 $C_R d_k$ 以及不同胞的正交性，任取一组 $m$ 枚不同的胞有
$$
     \Pr\{Y_{B_j}>u_j,\ 1\le j\le m\}
        \le \prod_j\min\{1,\ C_R e^{-c_R u_j^2}\}
                       \quad (u_j\ge0).
$$
事实上对每个胞选择 $\ell$ 和符号，对整份线性表用 Maxwell 界并分别优化系数，代价为各自 $2\exp(-c_R u_j^2/d_{k_j}^2)$ 的乘积。只对较大的阈值作并集，频率和在 $u_j\ge1$ 按上式估计。其余胞可以删去。对逐胞非负增函数用层积分，得
$$
                     E\exp(c_R'\sum_B Y_B^2)\le C_R^n .
$$
在任一逐胞对数权位于 $[0,|s|Y_B]$ 且按镜像复制的插值律中，复制单胞 $e^{c_R'Y_B^2/2}$，分母至少一，仍有单胞平方指数矩共同界。先截成有限个窗，或在固定有限格上直接按可测字母使用棋盘。

因此截断插值每胞误差一致趋零。给遗漏权换回原窗时，对数权的差至多 $e^{|s|Y_B}\sum_{\rm 遗漏}w_\ell$，在两种对数权的线性插值上仍可用上述单胞界，得到对 $s$ 紧段一致趋零的误差。故 (2) 的两次极限存在。加入 $R^3$ 倍热压强得联合凸性，$0\le P_R(t,s)\le C R s^2$ 直接用选频及符号平均。质量单调性也逐表用[实源序](../gauge/order.md#有限环面)。这给局部一致收敛、最大值的存在性和 $B_R$ 的连续性。

## 深 Higgs 参考处的有界性

取[有隙稳定区](../insertion/gas.md#结论)中固定 $t_0$。要证
$$
                        P_R(t_0,s)\le C(1+s^3)\quad(s\ge0) .       \tag{6}
$$
$s\ge cR$ 时由 Maxwell 界，以下取 $s\le cR$，$c>0$ 充分小。若直接对每张表使用最大 Hölder 常数，会多出频率对数。下面将这项只计入实际用到该高频的胞。

固定一张各胞已选 $\ell_B$ 及符号的表。令 $S=1+s$。按
$$
   L_{k_B}^{1/3}\le S\quad(m=0),\qquad
   2^{m-1}S<L_{k_B}^{1/3}\le2^m S\quad(m\ge1)
$$
分组，各组胞数 $n_m$，单独留下第 $m$ 组的总线性读数记为 $U_m$，含系数 $s$。置 $q_m=2^{-m-1}$。则
$$
     \log E e^{\sum_m U_m}
           \le\sum_m q_m\log E e^{U_m/q_m}.
$$
空组贡献零。

按 (1)，未加 $s$ 的单胞窗的半阶 Hölder 常数至多 $C L_k^{1/6}$。对应 $U_m/q_m$ 的物理表 $F_m$ 因此在整个环面上满足
$$
 \|F_m\|_\infty\le\frac{C s}{q_m R}\sup_{B\in m}d_{k_B},
 \qquad [F_m]_{1/2}\le
               \frac{C s}{q_m R^{3/2}}\sqrt{2^m S}.
$$
第一式右边至多 $C s/R$，常数与 $m$ 无关。的确当 $m\ge1$ 时 $L_k>2^{3(m-1)}S^3$，指数因子 $(1+|k|)^{-1/2}$ 足以抵消 $2^m$。因此 $c$ 可取到使两倍末层表的幅度及变化量同时满足[缓变测试 (1)](../insertion/gas.md#结论)的 $k=2$ 条件。对变化量既可用两倍幅度取小，也可用第二式算实际误差。

具体地，粗间距 $d$ 上取表 $D$ 为 $F_m$ 的采样乘 $d$。原格环面末层边长 $M$，则该页的非零支撑计数与变化量满足
$$
  v\le C_d n_m R^3,\qquad
  \omega\le C_d\left(\frac{s\sqrt{2^m S}}{q_m R^{3/2}}
                                      +\frac{s}{M R}\right).
$$
$M\ge R/d$。[从真实末层返回细面](tune.md#有隙参考处的一致上界)时，差窗的离散二次范数平方至多 $C_d n_m s^2 2^m S/q_m^2$，因为非零处只在所选胞及其固定宽余地。末层气体界和差窗 Maxwell 界用 Cauchy 合并即得
$$
            q_m\log E e^{U_m/q_m}\le C_d n_m s^2\,4^m S .
$$
对 $m\ge1$，每个所计胞有 $L_k>2^{3(m-1)}S^3$。故每胞的代价至多 $C'_d S^3+L_k$，只须把固定有限的首几组合并到第一项。最后按独立选频取平均，$\sum_\ell w_\ell e^{L_k}<\infty$，便得 (6)。这里最大频率可随格数任意增长。压强存在已允许在共同容许周期上计算。

## 选质量与高频

取任一 $t_1>t_{\rm C}$。复制单胞的非负字母给
$$
    E_{t+,R}\sum_\ell w_\ell\cosh(s Z_R(h_\ell))
                                      \le e^{P_R(t,s)}.             \tag{7}
$$
可先在普通可微质量上取任意有限截断，再由单侧连续性传到右侧，最后取单调极限。较低的任一单侧律同样成立。由 $k=0$ 的余弦窗和[真空方差下界](../gauge/duplicate.md#扇区与源)，$P_R(t_1,1)\ge cR-C$。与 (6) 结合给 (3)。

选定质量后，对任意 $\ell$ 和 $s>0$，
$$
 \tfrac12 s^2 d_k^2 E Z_R(v_\ell)^2
       \le \log E e^{s Z_R(h_\ell)}
       \le A(1+s^3)+\log(1/w_\ell).
$$
取 $s=L_k^{1/3}$，得到 $E Z_R(v_\ell)^2\le C_A(1+|k|)$。这说明 (1) 的对数因子恰好补掉选频概率的损失。取 $i=1,\ k=(0,j,0)$，把正余弦两枚实窗方差相加。其 Fourier 权在 $2\pi k$ 附近的固定球内有一致正下界，横向投影亦然。$F_R$ 不减，故得 (4) 第二式，包括低频。方差界延到 $H^{1/2}$，局部 Sobolev 紧性以[盒内 Fourier 求和](crossing.md#只看一枚正动量)将每项的二次增长换成一次增长。

对 $|s|\le L_k^{1/3}$ 用[整数增幅](../guard/moderate.md#整数增幅)，得
$\log E e^{s Z_R(h_\ell)}\le C_A s^2 L_k^{1/3}$。对更大剂量直接用 (7)，得 $C_A|s|^3$。换回 $v_\ell$，
$$
      \log E e^{z Z_R(v_\ell)}
          \le C_A\left(|z|^2(1+|k|)
                    +|z|^3(1+|k|)^{3/2}\right)\quad(z\in\mathbb R).
$$
以步长 $1/4$ 的小盒平滑单位分解把任意 Schwartz 窗拆成小片，每片平移到 $\phi=1$ 的区域，按单位周期 Fourier 展开，再乘 $\phi$。于是该窗是 $v_\ell$ 各平移的实系数和，系数 $a_{x,\ell}$ 按位置和频率同时快速下降。取 $\mathcal N(v)=\sum_{x,\ell}\sqrt{1+|k|}\,|a_{x,\ell}|$，用凸性得 (4) 第一式。

最后只留 $k=0$ 的同向余弦以及抵消各胞反射符号的一张表。在[恒源比较 (5)](tune.md#恒源和任意质量积点)中 $I$ 换成 $\int\phi$，$\log2$ 换成 $\log(2/w_{(1,0,\cos)})$。其余完全相同，给 (5)。
