# 中段条件图上的端点对排除一访漏失

**研究推导，待复核。** 在[共用一张带场角图](angle.md)的两次时间之间，保留至少两根完全独立于角图的空轴。较晚点改到新桥上时，这张空轴图中两端的直接连接变成同表两条臂。用同一筛选比较两份端点对，得到可积二荷纪录上任意真实停法的一访绝对连续性。允许磁核为一般正 Yukawa 混合。

## 结论

三维零场最近邻单位球面，固定有限整数 $N\ge4$，在偶周期磁化率端点先取该温度的周期热力学极限。假设 W，沿[可积二荷纪录](cut.md#结论)及磁链共同子列，$1<\rho<3/2$。非负非零光滑紧支磁窗 $w,F$ 含 $R^{-3}/\sqrt{g_R}$，先取 $w\le F$，$F$ 在所用定标紧区 $K$ 的邻域严格正。

按普通桥 $w\to F$ 的概率在任意真实停法 $\sigma$ 保留未读完部分，给出全部前缀。读完主桥后的图为 $p$，在这张图上另开 $F\to F$ 桥。取任意依前缀选择的格点集 $D\subset RK$。时间 $s,u$ 以 $m_R=R^3 b_R$ 为单位，$x_u$ 为真实位置，$I_u=x_u/R$。则
$$
 \boxed{\qquad
    \mathbb E\!\int L(D)\,d\mu^p_{FF}\longrightarrow0
      \quad\Longrightarrow\quad
     \mathbb E\!\int_\sigma^T \mathbf1_D(x_u)\,du\longrightarrow0 .
       \qquad}                                                       \tag{1}
$$
$L(D)$ 是所说新桥在 $D$ 的定标时间。特别在[一访分类 (2)](../returnpath/point.md#结论)的正额外根部分，$C=0,\ m>0$ 没有质量，故该处的二次型上界逐格取等。可从一开始用足够大的光滑包络，再按[大终窗的换回](../returnpath/pole.md#与主桥的预报分开)取得原窗的等号。下面同时给出改用 $3/2<\rho<2$ 宽纪录所需的一个条件。

## 同一个端点对测试

写 $p_F=G*F$，取非负光滑紧支
$$
                      \phi=\frac{F}{\alpha p_F} .
$$
在第二轴块的实色 $Y$ 加场 $\lambda Y(F)$，$\lambda>0$ 先固定。实色都乘 $\sqrt2$。把各点半径分成两块，第一块是 $N-2$ 维零场球面图，第二块是 $Y,Z$ 两轴的带场角图，平方半径为 $a$。给定半径后两图独立，$\mathbb E_\lambda$ 包括半径的平均。第一块的二点写作 $K_{ij}$，任意一根实色记作 $X$。用[双角比较的记号](angle.md#两处用同一平面)，置
$$
           v_i(a)=\lambda^{-1}\widehat{\mathbb E}_{a,\lambda}Y_i,
         \qquad r_i=\phi(i/R)v_i(a)/m_R .
$$
角图给定后从 $w$ 到 $i$ 开一条横向桥，按未归一测度 $d\mu^{a,\lambda}_{w,i}$ 读取，末点停留也包含在内。总时间 $s$，未定标逐点时间 $L$。在它上面重读同一停法，定义
$$
     J_{ij}=\mathbf1_{\{\sigma<s\}}\mathbf1_D(j),\qquad
     U_{ij}=
       \frac{\int J_{ij}v_j(a-L)\,d\mu^{a,\lambda}_{w,i}}
                   {v_i(a)v_j(a)} .
$$
分母为零取零。$J$ 在成功时只用给出的前段。由角图单调性、$w\le F$ 和横向二点正性，$0\le U_{ij}\le1$。

在第一块图内写
$$
  B_f(i,j)=\|\Pi_{i f;j f}\|
         =\tfrac12\langle \zeta_i\zeta_j\bar\zeta_f^2\rangle,
       \qquad \zeta=(X+\mathrm i X')/\sqrt2 ,
$$
$X'$ 是第一块的另一实色。由[两块的绝对时间拼接](../traceaxis/color.md#一份公共的底层测度)及[带场两刀 (5)](angle.md#逐路差和双角上界)，有以下两个精确等式。左侧均为带场的未归一普通桥测度，场读在全部桥扣完的图上，右侧只对半径平均，
$$
 \begin{aligned}
   \int d\mu^\lambda_{wF}
       \int_{\sigma<s<u<T}\!\phi(I_s)\phi(I_u)
                                  \mathbf1_D(x_u)\,ds\,du
     &=\mathbb E_\lambda\sum_{ij} r_i r_j K_{ij}U_{ij},\\
   \int d\Pi^\lambda_{wF;FF}
       \int_{\sigma<s<T}\!\phi(I_s)\,ds
       \int_0^{T'}\!\phi(I'_u)\mathbf1_D(x'_u)\,du
     &=\mathbb E_\lambda\sum_{ij} r_i r_j B_F(i,j)U_{ij}.
 \end{aligned}                                                       \tag{2}
$$
第一式从 $s$ 到 $u$ 留在第一块。第二式把 $j$ 放在新桥上，原桥的后段和新桥的一段放在第一块，两条臂在同一张图上用指定接法。两式中角图都只读从 $w$ 到 $i$ 的前段，及在扣过该段后的角图从 $j$ 到 $F$ 的一条横向桥。后一质量正是 $v_j(a-L)$。这说明两式确实使用**同一份** $U_{ij}$，不需把任意报告在两种不同的后验分布间直接转移。

由[末图场的总变差](../saturation/zero.md#用已走路径的总变差)及紧区时间高矩，先固定 $\lambda$ 送格距时两式都可撤场。故在 (1) 左边的假设下，(2) 次行趋零，多余的一枚时间先截断再用高矩即可。以下记 $\mathcal E$ 为先取热力学及格距上极限、再取 $\lambda\to\infty$ 的上极限。

## 将两根普通外端也换成条件窗

记 $K(f,g)=\sum f_i g_j K_{ij}$。有
$$
 \begin{gathered}
       \mathcal E\,\mathbb E_\lambda K(r-F,r-F)=0,\\
    \lim_{M\to\infty}\mathcal E\,\mathbb E_\lambda
                         [V\mathbf1_{\{V>M\}}]=0,\qquad V=K(r,r).
 \end{gathered}                                                       \tag{3}
$$
首式就是[角图的撤场](angle.md#撤场)中 $\mathbb E_\lambda |W_\phi|^2$，因为 $\alpha\phi p_F=F$。该处把 $X$ 的符号图换成整块第一图不改变证明，所用的只有条件独立、$K_{ij}\ge0$ 及保留第一色的一条普通桥。次式由 $V\le2K(r-F,r-F)+2K(F,F)$ 和 $K(F,F)$ 的一致二阶界得出。该界按条件 Jensen 由 $\mathbb E_\lambda X(F)^4$ 支付，固定 $\lambda$ 的极限为初图高斯值。

在 $V,K(F,F)\le M$ 上可将 (2) 次行的 $B_F$ 换成 $B_r$，误差在 $\mathcal E$ 意义下为零。确实条件在两块半径上，用
$$
             Z_U=\sum_{ij}r_i r_j U_{ij}\zeta_i\zeta_j .
$$
其二次范数至多 $C V$，由非负系数及同窗四点上界。对于有号窗 $b=F-r$ 只需实色 $X(b)$ 的四次范数趋零。具体用 $|F-r|\le F+r$ 和实配对逐项正性给六阶界 $C K(F+r,F+r)^3$，再在二阶和六阶间插值。两平方差分解再用 Hölder，得到
$$
       \|\bar\zeta_F^2-\bar\zeta_r^2\|_2
           \le C K(F-r,F-r)^{1/8}K(F+r,F+r)^{7/8}.
$$
与 $Z_U$ 作 Cauchy 即得所需替换。特别在这些截断上，
$$
       \mathcal E\,\mathbb E_\lambda
          \left[\mathbf1_{\{V,K(F,F)\le M\}}
                           \sum_{ij} r_i r_j B_r(i,j)U_{ij}\right]=0 .
                                                                    \tag{4}
$$

## 第一块图的端点对

在 $V>0$ 的图上，写
$$
 \gamma_{ij}=r_i r_j K_{ij}/V,\qquad
       \pi_i=\sum_j\gamma_{ij},\qquad
          \kappa_{ij}=\gamma_{ij}/(\pi_i\pi_j),
$$
只看正边缘。以后只需
$$
       \lim_{L\to\infty}\mathcal E\,\mathbb E_\lambda
                     [V\gamma\{\kappa>L\}]=0 .                     \tag{5}
$$
确实用[一行任意点集 (4)](../newton/row.md#一行内的任意点集)，在 $U$ 的各超水平集应用再积分，得到
$$
      \sum_{\kappa_{ij}\le L} r_i r_j K_{ij}U_{ij}
            \le\left(20L\sum_{ij}r_i r_j B_r(i,j)U_{ij}\right)^{1/2}.
$$
对 (4) 所用的截断先固定 $M,L$。平均后低密度部分趋零，其余按 (3)、(5) 放开即可。$K(F,F)>M$ 而 $V$ 不受限制时，同样用 (3) 的分解。于是 (2) 首行在零场趋零。

为得 (1)，在任一 $D$ 时间 $u$ 以前，首行的 $s$ 积分至少是此前的 $D$ 时间乘 $\inf_K\phi>0$。故该双积分至少是余路 $D$ 时间平方乘 $(\inf_K\phi)^2/2$。这是选取 $F$ 在 $K$ 上有正底的原因。

## 可积纪录上的密度紧性

在第一块图内取固定光滑非负紧支钟 $\psi$，在 $\operatorname{supp}\phi$ 上等于一。用它的定标时间记 $L_\psi$，并置
$$
 Q_\psi=m_R^{-1}\sum_i\psi(i/R)\zeta_i^2,\qquad
             K_\psi=\langle|Q_\psi|^2\rangle .
$$
在可积二荷纪录上
$$
                  \mathcal E\,\mathbb E_\lambda K_\psi<\infty .      \tag{6}
$$
事实上条件平均后就是原图实场下的横向二荷二点。由[可积纪录的平滑张量矩](../polar/uniform.md#平滑张量的矩)和[固定实场](cut.md#固定实场下的读法)，先固定 $\lambda$ 所得极限与零场相同。横向两色不能缩并到场腿。这里也可在小尺度直接用[带场分离上界](../offdiagonal/window.md#结论)及 $\rho<3/2$ 处理接触，再在互离位置取极限。

以 $\nu$ 表第一块内未归一的 $r\to r$ 桥，质量 $V$。有
$$
            \lim_{\epsilon\downarrow0}
                \mathcal E\,\mathbb E_\lambda
                            \nu\{L_\psi<\epsilon\}=0 .              \tag{7}
$$
确实在 (2) 首行取消停法、取 $w=F$，让 $J$ 换成中段 $L_\psi<\epsilon$。中段正是第一块的普通桥。在这份比较中把 $v_j(a-L)$ 换成 $v_j(a)$，误差至多为[逐路差 (4) 及其总和 (8)](angle.md#对角处只付几何平均)，即格距上极限 $O(1/\lambda)$。换完以后得到 (7) 左侧的被积量。换前在真实桥上按 $\phi$ 时间取两刀，任一路上符合条件的有序对质量至多为 $\epsilon\|\phi\|_\infty L(\phi)$，因为中段的 $\phi$ 时间至多为 $\epsilon\|\phi\|_\infty$。撤场后时间均值有界，即得 (7)。

由[有限图一访界 (2)](../overlap/density.md#任意有限图的一访问法)，对任意点对事件 $E$，
$$
     V\gamma(E)
        \le \nu\{L_\psi<\epsilon\}
                   +\epsilon^{-1}V\sqrt{K_\psi(\pi\otimes\pi)(E)} .
$$
取 $E=\{\kappa>L\}$，则乘积边缘质量至多 $1/L$。在 $V\le M$ 上用 (6)、(7)，先固定 $\epsilon$ 送 $L\to\infty$，再送 $\epsilon\downarrow0$ 并用 (3) 放开 $M$。这证明 (5)，故 (1) 成立。

到 (5) 为止也适用于 $3/2<\rho<2$ 的宽纪录，(7) 仍成立。此时 (6) 可能有不可积的近对费用，尚不能直接套用最后的一访界。
