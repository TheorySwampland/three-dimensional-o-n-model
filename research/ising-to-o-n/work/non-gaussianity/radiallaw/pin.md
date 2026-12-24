# 真点双接入后的磁矩集中和一标记上的被动记录

**研究推导，待复核。** 取[真点远二荷](point.md#结论)的假设和记号。两端均在可积牛顿尺度，$s g_s/(r g_r)\to1$，$c_s/c_r\to\lambda$，允许 $c_s\to0$。以下两根远腿都在同一真点 $w$，全程保留分母 $c_s W_w^2$。内窗采用磁场或时间单位，$h(f)=\int f$。$\Pi$、$\mu$ 为[实际时间](../traceaxis/active.md#普通链的绝对时间)上只除一次配分的测度，$q$ 为余图平方半径表，$\mathbf Y$ 为余图重抽的实磁场，$\mathbf S=\sqrt2 s_i$。帽号表示把余图重抽也放入测度。

## 两条接入桥的余图

取两条桥 $(w,f),(w,g)$，$f,g$ 光滑紧支非负内磁窗，允许再加任意固定条非负内磁窗桥，共同测度除以 $c_s W_w^2$ 记为 $d\pi_P$。则
$$
      \boxed{\qquad
        \int\left|\langle M(\mathbf Y)\rangle_q-
                              \mathbb E M(\mathbf X)\right|^p d\pi_P
                  \longrightarrow0 \qquad(1\le p<\infty).
         \qquad}                                                    \tag{1}
$$
$M$ 是任意固定内磁窗多项式，$\mathbf X$ 是整份内磁高斯。总质量趋于 $\lambda h(f)h(g)$ 乘其余内窗桥协方差的乘积。

所需的一处修改在[正交磁源下的取等](../arrival/orthogonal.md#正交磁源下的取等)。原来按 $W_w^2$ 定标时，两份单弱端磁化的乘积只需是 $o(W_w^2)$；现在须消掉比 $c_s W_w^2$ 可能大得多的量。办法是保留格点上可调的一枚同窗源。

先在该页用 $f=g$，$V(f,f)=1$，$W=V(w,f)$，$W/W_w\to h(f)>0$。记
$$
       P_k=((w,f),(f,f)^{k-2},(f,w)),\qquad
       d\pi_k=d\Pi_{P_k}/(c_s W^2),\quad \rho_k=\|\pi_k\| .
$$
对每个固定 $k\ge2$，$\rho_k\to\lambda$，且[第三色读数 (1)](../arrival/orthogonal.md#第三色读数)成立，右侧系数换成 $\lambda$。这由[真点的全部物理矩](point.md#结论)逐系数取 $X_w Y_w X(f)^{2k-3} Y(f)e^{Z(H)}$ 即得。$X,Y,Z$ 指三个不同实色。

需要对全部 $k$ 一致的粗上界。由[同号多弱端实际响应 (1)](source.md#任意有限图列)与 $\rho_2$ 的收敛，在每个固定磁源复紧集上按目前分母已有界。更具体地，
$$
         \rho_{j+2}\le\rho_2\quad(j\ge0) .                         \tag{2}
$$
确实用 $\langle\bar z_w^2\bar z_f^{\,j}e^{z_f}\rangle$，按[同号 Rayleigh](../reconnect/pin.md#钉点后的同号源)逐个取出 $j$ 枚 $\bar z_f$ 至多付 $V(f,f)^j=1$。由总荷，左侧只保留 $z_f^{j+2}/(j+2)!$，各指定接法同权，恰得 (2)。因此按[同窗计数 (2)](../arrival/join.md#同窗及协方差差额)在任意 $k$ 上可统一使用小正平方指数和固定源微分。特别有小参数下的解析收敛，包含下文所有高斯平均。对有号内窗先逐项取绝对值，用受控正窗上界。

令实内磁窗 $l$ 满足 $|l|\le C f$，$h(l)=G(f,l)=0$。取固定 $0<t\le1,\ 0<\delta<1/4$，令格点第一色的场为
$$
             t X(l)+b X(f)+\delta X(f)^2/2 .
$$
配分及相应余图的指数矩沿用[正交磁源](../arrival/orthogonal.md#正交磁源下的取等)的 $J_0(b),M_q(b),J_k(b)$，只将 $\pi_k$ 改为此处的分母。小范围实 $b$ 上有局部一致极限
$$
     J_0(b)\to Z(b),\qquad J_k(b)\to\lambda Z(b),\qquad
     Z(b)=\frac{\exp(t^2G(l,l)/2+b^2/(2(1-\delta)))}{\sqrt{1-\delta}}.
$$
同[单弱磁源](../unmarked/extra/weak.md#带相对误差的槽路拼接)，
$$
          \langle X_w\rangle_{t,\delta,b}/W
                                  \longrightarrow b/(1-\delta).
$$
后一式也可直接用[磁源实际响应](source.md#任意有限图列)的 $m=1$，对同窗施加方差 $\delta$ 的实高斯源，由同号上界给一致支配。故可选 $b=\zeta_r\to0$，在格点**精确**满足 $\langle X_w\rangle_{t,\delta,b}=0$。确实任意固定小的正负端最终异号，取距零最近的根。若在有限周期图操作，先固定 $r$ 取足够好的图，沿对角选择同样成立。

用 $A(w,w)$ 表允许走新增长边的直接连接，所有场取上述 $b$。在[拼接协方差 (2)](../arrival/orthogonal.md#正交磁源下的取等)中，现在得到
$$
 \begin{aligned}
     0\le\frac{A(w,w)-\operatorname{Var}_{t,\delta,b}(X_w)}
                         {c_s W^2}
          &=\frac{\sum_{j\ge1}\delta^j J_{j+1}(b)}{J_0(b)}
               -\frac{\langle X_w^2-Y_w^2\rangle_{t,\delta,b}}{c_s W^2}
                 \longrightarrow0 .
 \end{aligned}                                                       \tag{3}
$$
两项的极限同为 $\lambda\delta/(1-\delta)$。后项用 (1) 的物理输入即[真点替换 (1)](point.md#结论)在 $t l+(a+b)f$ 的磁源上积分，$a$ 服从方差 $\delta$ 的正态分布。各阶支配由 (2) 和 $|l|\le C f$ 给出。

于是[两次拼接和反向估计 (3)](../arrival/orthogonal.md#在拼接方向反向估计)原样适用。在该论证的配方误差中，沿 $f$ 的二、四阶导数由 (2) 按 $c_s W^2$ 支付，与 (3) 的未归一小量作 Cauchy 仍给 $o(c_s W^2)$。以 $M'_q/M_q$ 截至 $[-1,1]$，得 $\int |M'_q(\zeta_r)|d\pi_k\to0$，撇号指 $b$ 导数。由一致的二阶导数上界可把 $\zeta_r$ 换回零。再令 $t=\delta\downarrow0$，得
$$
           \int |V_q(f,l)|\,d\pi_k\to0 .
$$
当 $\lambda>0$ 时，按[许多正交窗恢复二点](../arrival/orthogonal.md#用许多正交窗恢复整个二点)即得全部固定磁窗的余图协方差在任意固定阶范数中趋于 $G$。其论证只用当前同窗表的非零质量、第三色读数及刚证的正交消去。逐条撤去额外内窗桥并按指定配对恢复磁矩得 (1)。$\lambda=0$ 时由 (2)、同窗支配及插值即可。

## 两种被动记录的总变差

取任意固定 $N-2$ 根正交轴，在内尺度的固定大盒内保留余图这些轴的**全部格点磁分量**，包括实际半径。令 $F$ 为该表任意可测函数，$|F|\le1$。记 $u$ 为[外尺度径向概率窗](point.md#在外尺度换成径向球平均)。对任意固定非负内磁窗 $f,g$ 有
$$
     \sup_F\left|
       \int F\,d\widehat\Pi(f,w;g,w)
         -c_s\int F\,d\widehat\Pi(f,u;g,u)
                           \right|=o(c_s W_w^2).
                                                                    \tag{4}
$$
对直接桥 $w\to w$，$L(v)=\sum v(i/r)T_i/(r^3 b_r)$，非负 $v$ 光滑紧支，则有更精细的
$$
   \boxed{\quad
     \sup_F\left|
          \int F L(v)\,d\widehat\mu_{ww}
         -c_s\int F L(v)\,d\widehat\mu_{uu}
                         \right|=o(b_s^2/b_r).
             \quad}                                                  \tag{5}
$$
(4)–(5) 都先在足够大的有限周期图成立，误差沿热力学上极限读。只需外端的可积牛顿极限和内外的分离距离，不需两种磁振幅相等。

确实以两根未被观察的轴组成 $z$。在原图的记录上写同一 $F$。因两枚反号外腿只能接两枚内正腿，有
$$
   \begin{aligned}
      2\int F\,d\widehat\Pi(f,w;g,w)
                        &=\langle\bar z_w^2 z_f z_g F\rangle ,\\
      2\int F L(v)\,d\widehat\mu_{ww}
                        &=\left\langle\bar z_w^2
                                \sum_i\frac{v(i/r)}{r^3 b_r}z_i^2 F\right\rangle .
   \end{aligned}
$$
先对多项式按实色配对，第二行用[真实切口 (5)](../traceaxis/active.md#普通链的绝对时间)，再由紧空间测度唯一性得所有有界测试。两行换成 $u$ 亦然。给定被动轴，在反射平方中其余两轴为固定半径的 XY 图，所乘基本标签的条件平均非负。故反射平方的上界可直接去掉 $F$ 与镜像的 $\bar F$。第一行右侧的内读数反射范数至多 $C g_s/g_r$，由普通跨面配对。第二行至多 $C b_s/b_r$，由真二荷轴值。与外端替换的 $o(b_s)$ 作 Cauchy，即得 (4)–(5)。

## 可读两根被动轴时

取 $N\ge4$。在 $c_s W_w^2$ 单位下，接入两桥的联合测度以及直接桥乘 $L(v)$ 后的联合测度，均有以下性质。任意两根轴的余图磁窗趋于两份独立的磁高斯，任意支于这两根轴的无迹张量在聚点中等于相应的磁 Wick 平方。这里两根轴上的结论都允许按联合测度的极限总质量计，直接桥为 $\lambda\alpha\int v$，接入两桥为 $\lambda h(f)h(g)$。

事实上两轴可同时列入被动记录，故在 (4)–(5) 中直接换成平滑端。用[双远端尺度比](../arrival/ratio.md#结论)下的[两臂](../arrival/fork.md#结论)和[直接桥](../arrival/capacity.md#结论)的联合极限即得。这些张量是余图上真实分量的乘积，因两轴系数之和为零，不必另测删量。有限多平面可在同一聚点中逐一使用，因此整份余图无迹张量都是磁 Wick 平方。$N=3$ 时 (4)–(5) 只保留一根轴，另见[单被动轴的局部平方](three.md)。
