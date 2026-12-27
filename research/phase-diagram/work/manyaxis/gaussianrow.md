# 任意指定若干投影后，单位角二点的行和只增平方根因子

**研究推导，待复核。** 三维最近邻 $m_*(\beta)=0$，固定 $N\ge2$，取原始零场大偶周期。$Z_i=X_i+\mathrm iY_i$ 是指定平面投影，$r_i=|Z_i|$，$z_i$ 为其余 $N-2$ 根轴。令 $G_{ij}=E[\cos(\theta_i-\theta_j)\mid z]$，即完整隐平面单位角二点。对任意固定有限支撑的非负权 $u_j$，置
$$
 \begin{aligned}
    U&=\sum_j u_j,\qquad M=1/\max_j u_j,\qquad
             V=\sum_{jl}\frac{u_j u_l}{1+|j-l|_\infty},\\
    B&=u^{\mathsf T}G u,\qquad H_i=(G u)_i .
 \end{aligned}
$$
$V\le C U^{5/3} M^{-1/3}$，在距离 $(UM)^{1/3}$ 截断，每行近处用最大权、远处用总量即可。$V=0$ 的平凡情形略去。

## 条件后的矩

取任意固定位置集 $D$，$k=|D|$。给出 $\omega_D$ 处全自旋的任意具体值，或只给任何部分的投影，均有
$$
 \boxed{\quad
    E\left[\exp(c B/V)\mid\omega_D\right]\le e^{C(1+k)},\qquad
    E\left[\max_i H_i\mid\omega_D\right]\le C\sqrt{(1+k)V}.
       \quad}                                                       \tag{1}
$$
最大值可遍历整个大周期，给出投影时以相应资料作条件。周期的充分大只取决于权的支撑及参数，不读给出的自旋值。若某投影长度为零，则以对应角均匀、所有入射边强为零定义该处角图。允许先在定义 $G$ 时任意削弱或删除角边。也允许在给出资料之前另选一个平面，常数一样。

确实由角 Ginibre，$H_i$ 逐项非负，且 $G$ 是半正定阵，对角为一，故 $H_i\le\sqrt B$。给出 $z$ 以后，
$$
                B=E_z\left|\sum_j u_j e^{\mathrm i\theta_j}\right|^2 .
$$
即使已给定 $D$ 的真实角，在 $G$ 的定义中这些角仍按仅给定长度的完整角图重新抽。将此式取第 $p$ 次幂，用一次 Jensen 得到**一份**角图中的 $2p$ 阶矩。现在把 $D$ 处的长度换成任何其它值并将其它点维持不动，完整角密度之比至多 $e^{C k}$，因为只需改入射边。这一损失不乘 $p$。另外，在 $\omega_D$ 任意给定时，其余全自旋的密度相对原边缘也至多 $e^{C k}$。所以
$$
      E[B^p\mid\omega_D]
        \le e^{C k} E\left|\sum_j u_j e^{\mathrm i\theta_j}\right|^{2p}
        \le e^{C k} C^{2p} E\left|\sum_j u_j Z_j\right|^{2p}.
                                                                    \tag{2}
$$
最后一步将复矩按正负标签展开。每项角矩均非负且随各长度非降，按[真实标签的长度提升](../tree/charge.md#返回真实多点矩)逐处乘回长度即可。

对真实 $X$ 的非负线性窗，Lee–Yang 乘积给
$\log E e^{t\sum_j u_j X_j}\le \tfrac12 t^2 E(\sum_j u_j X_j)^2$，见[单窗](mean.md#单窗的四阶参数)。真实二点由[块最大相关的点值情形](../../../ising-to-o-n/work/continuity/maximal.md)及有限位置集上的收敛，在充分大周期上被 $C/(1+|j-l|_\infty)$ 控制。两根轴分别作高斯尾积分，(2) 末项至多 $e^{C k}(C p V)^p$。求和并用 Jensen 得 (1)。删弱角图则由角 Ginibre 逐项回到完整图。

## 将小阈值和擦除的适用范围提高

在[小阈值标记的谱隙](mask.md#结论)及[独立擦除的单点谱隙 (1)](erasure.md#结论)中均可把 $U\le M^\gamma$ 换成
$$
                          \boxed{ U V\le C_* .}                     \tag{3}
$$
常数允许依赖固定 $C_*$，仍不读 $S$ 的大小和最小抽样概率。特别可取 $U\le M^{1/8}$，等权时可取 $u_i=n^{-8/9}$。此处只对 $N\ge3$ 的这两份原结论作加强。

先说明擦除。$U$ 有界直接用原证明的 $H_i\le U$，故可设 $U\ge1$。定大常数 $A_0$，令 $K=\lceil A_0 U\rceil$。对支在至多 $2K$ 个读出位置上的报告函数，用 (1) 给
$$
                    E[H_i\mid z_D]\le C\sqrt{(1+2K)V}
                       \quad(|D|\le2K+1)
$$
即可重复[截断的记录](erasure.md#截断的记录)的证明，单点谱隙常数至多 $C(1+\sqrt{A_0 C_*})$。小阈值情形在[按标记数改变密度 (6)](mask.md#给出整张标记表后)中直接用 $\exp(c B/V)$。该页 $B_{ij}$ 涉及邻点，把 $u$ 另换成邻点和，$V$ 至多增大常数倍。故当 $k(\sigma)\le 2K+1$ 时保留同一阶的条件行上界。用该页 (2)，亦给支在至多 $2K$ 个标记的版本。

两者补齐数量尾时作一处调整。写 $m$ 为实际报告或标记数。取 $\chi(m)$ 在 $m\le K$ 为一，$m\ge 2K$ 为零，中间线性。对中心化 $f$，
$$
 \begin{aligned}
   T&=E[f^2\mathbf1_{\{m\ge K\}}]
                       \le C K^{-1}(\mathcal D(f)+U E f^2),\\
   \mathcal D(\chi f)&\le 2\mathcal D(f)+C (U/K^2)E f^2 .
 \end{aligned}
$$
首行同[单点漂移](mask.md#用单点漂移补齐数量尾)。第二行在差分中让一次落到 $\chi$ 上，改一位的增量至多 $1/K$，乘置零值，再用未标记概率下界。$\mathcal D$ 是相应的加权擦除差分平方和。因为
$E f^2\le\operatorname{Var}(\chi f)+2T$，需吸收的系数至多
$$
                  C/A_0+C(1+\sqrt{A_0 C_*})/A_0^2 .
$$
取 $A_0$ 足够大即得 (3)。

在[擦除与整份原表的最大相关](erasure.md#从单点擦除转到整份报告)中将 $u$ 放大 $t$ 倍，$U V$ 乘 $t^3$。故 $U\ge1$ 且 $U V$ 充分小时，可以取 $t=(U V)^{-1/3}$ 或 $M/2$ 两者的较小值，得到最大相关平方至多 $C[(U V)^\delta+M^{-\delta}]$，$\delta>0$。这一步只在报告各处独立时使用。
