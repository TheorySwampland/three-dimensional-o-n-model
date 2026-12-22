# 小响应下纯跨窗桥的经验时间

**研究推导，待复核。** 取[跨窗计数](pair.md)的 $g,h,c,\Pi_{k,1},\mu_{gh}^{\,s}$，假设 W，$g,h$ 支撑在固定紧盒 $V$ 中，$v\ge0$ 为固定光滑紧支时间窗。先假设 $N\ge4$ 和[可积纪录](../polar/uniform.md) $1<\rho<3/2$。在极限先取热力学、格距，再对满足上述条件的 $g,h$ 取上确界。写
$$
   \begin{gathered}
       dQ_k=c^{-k}d\Pi_{k,1},\qquad L_i=T_i(v_R),\qquad
                         v_R(x)=v(x/R)/m_R,\\
       a_n=\frac{n!\,\alpha^n}{c}\langle g,G(vG)^n h\rangle,\qquad
                 a(u)=\sum_{n\ge0}\frac{u^n}{n!}a_n .
   \end{gathered}
$$
$a_0=1$。有
$$
 \boxed{\begin{aligned}
     \lim_{k\to\infty}\sup_{g,h}\limsup_R
                  \int\left|\frac1k\sum_{i=1}^k L_i^n-a_n\right|^2dQ_k&=0,\\
     \lim_{b\to\infty}\sup_{g,h}\limsup_R
       \left|\frac1c\int e^{-L_1}d\mu^{\,b/c}_{gh}
                            -\frac{\langle g,G_v h\rangle}{c}\right|&=0 .
 \end{aligned}}                                                       \tag{1}
$$
$G_v$ 是[势核](../polar/field.md#从实际矩到势核)。第一式对每个固定整数 $n\ge0$ 成立。第二式可将 $e^{-L_1}$ 换成 $L_1^n$，目标换成 $a_n$。不同于[一端任取的实场桥](free.md)，这里整个背景只含 $g\to h$ 桥，计数均值 $b$ 是大参数。

## 两个独立的实色

在纵向复平面外取两实色 $Y,Z$，都有 $\sqrt2$ 的单位。置
$$
      D=\tfrac12\sum_i v_R(i)(Y_i^2-Z_i^2),\qquad
         M_p(u)=\langle e^{uD}\rangle_p,\qquad
         M(u)=\lim_R M_1(u).
$$
均是形式级数，必要时用[全色磁链](../polar/all.md#恢复全部含磁腿的词)的共同子列。$p=1-\sum_{i\le k}T_i$。固定 $k$，有下列逐系数极限，
$$
 \begin{aligned}
        \int M_p(u)dQ_k &\longrightarrow M(u),\\
        \int M_p(u)e^{u L_1}dQ_k &\longrightarrow M(u)a(u),\\
        \int M_p(u)e^{u (L_1-L_2)}dQ_k
                                     &\longrightarrow M(u)a(u)a(-u).
 \end{aligned}                                                       \tag{2}
$$
第二、三行分别要求 $k\ge1,2$。实际在三行中分别取 $j=0,1,2$，插入 $k-j$ 枚 $z_g$ 和 $k-j$ 枚 $\bar z_h$，除以 $(k-j)!c^k$。另在 $j\ge1$ 插入 $Y_gY_h$，在 $j=2$ 再插入 $Z_gZ_h$。有限图上纵向端只能异号配对，且整条路不带标记。$Y,Z$ 两色各自只有唯一的指定配对，即使两种窗支撑有交也没有 $g,g$ 或 $h,h$ 路。由[切口系数](../polar/batch.md#逐项恒等式)，这两色分别给正、负时间指数。未分配的标记都留在同一份 $M_p$ 中。在格距极限，用磁链的同样颜色计算即得 (2)。只用两条标记桥，不需要每一条都能独立选择颜色。

说明一致性。可积纪录给 $G^2$ 局部可积，且 $G$ 在 $V-V$ 有严格正下界。对 $x,y\in V$，
$$
    \int |v(w)|G(x-w)G(w-y)\,dw\le C ,
$$
并可将 $V$ 扩大至包含 $v$ 的支撑。用这个界和 $G$ 的局部行和反复积分，得 $a_n\le C^{n+1}n!$，常数与 $g,h$ 无关，因分母 $c\gtrsim \|g\|_1\|h\|_1$。在第二行的正系数展开中保留全部时间落在桥上的项，再由第一行及条件 Jensen 估余图矩，得到
$$
      \sup_{k\ge1,g,h}\limsup_R
        \int (L_1^m+|M_p^{(j)}(0)|^m)dQ_k <\infty
                         \qquad (j,m\ge1).                          \tag{3}
$$
这里 $M_p$ 偶，各偶数阶导数在零点非负。估任意次幂可放大到更高偶次。上述格距极限不使用对 $g,h$ 的有限格点一致误差。

## 异号经验误差

记 $H_n=k^{-1}\sum_i L_i^n-a_n$ 及 $H(u)=\sum H_n u^n/n!$。对两个不同编号 $i,l$，由 (2) 得
$$
    \int M_p(u)(e^{uL_i}-a(u))(e^{-uL_l}-a(-u))dQ_k
                              \longrightarrow0 .
$$
对 $i,l$ 平均，重复编号的贡献对每个固定系数由 (3) 至多 $O(1/k)$。于是对每个 $n\ge1$，
$$
     \sup_{g,h}\limsup_R
       \left|[u^{2n}]\int M_p(u)H(u)H(-u)\,dQ_k\right|
                                                    \lesssim_n 1/k .
$$
按 $n$ 归纳，$H_0=0$。除 $(-1)^n H_n^2/(n!)^2$ 外每一项有某个严格低阶误差。由已证收敛及 (3)、Hölder，其积分在 $k\to\infty$ 时一致趋零。唯一剩项的符号固定，便得到 (1) 首式。与[同窗经验时间](../polar/moment.md#经验时间矩)相比，只把最后一个因子的参数换成 $-u$。

## 从经验读数到一枚指定桥

取 $s=b/c$，先固定 $b,g,h$。有
$$
     \frac1c\int L_1^n\,d\mu^{\,s}_{gh}
            = \frac1{P_1(s)}
                 \sum_{k\ge1}\frac{b^{k-1}}{(k-1)!}\int L_1^n dQ_k .
$$
可逐项取极限。确实在有限图上以上右端分子换 $b$ 为 $2b$ 后，保留一枚 $Y$ 桥并把所有 $n$ 枚标记都放在上面的读数受
$$
         c^{-1}\left\langle
                 Y_gY_h D^n e^{\sqrt{2s}(z_g+\bar z_h)}
                            \right\rangle_1
$$
控制。把纵向端配对后只余非负项。对固定 $b,g,h$，其模用实磁指数矩和可积纪录的固定阶张量矩给出一致界，足够在原 $b$ 截尾。然后用 $P_1(s)\to e^b$，(3) 及首式和可交换性，取 $b\to\infty$ 即得 $L_1^n$ 版本。指数测试在固定 $b$ 也可直接用 $P_1(2s)$ 截尾。最后沿任何令 $g,h$ 随 $b$ 改变的反例列，参考时间律及指定桥时间律都可取矩收敛子列；前者的阶乘界给矩唯一性，后者各阶极限与前者相同，故指数读数也相同。这给 (1) 第二式。

## 一种宽纪录版本

若 $N\ge6$，$3/2<\rho<3$，则对**固定** $g,h$ 仍有 (1)，此处去掉两个上确界。取纵向复平面以外四根实轴，将 $D$ 的矩阵改成这四轴上的 $\operatorname{diag}(1,1,-1,-1)$。在每一对正负特征方向上各作一次 $45$ 度旋转，就属[反对角词族](../offdiagonal/transverse.md#混色分离估计)。任意选出 $l$ 条桥，把其端点染成两根正特征轴中的复色和共轭色，其余全在纵向复平面。两组端点分别除以 $l!$ 和 $(k-l)!$，仍都只能跨窗配对，选出的每条时间指数全取正号。

只在分离区域用上一段的标记，得到[互离多桥式 (1)](../offdiagonal/separate.md#只取各变量至多一次的系数)，其中 $A_i=1$，$\mathcal G_g$ 换作 $a$ 的极化级数。普通磁端固定后可先用一个共同大窗作逐系数分离上界，有限格点有依赖 $c,k$ 的常数。极限系数仅依赖被选桥数，故取空集及只选第一条桥时，上界对 $k$ 一致。每枚被动偶圈给迹四，奇圈零，全部为正展开。按[分格时间界](../offdiagonal/separate.md#真实时间的高阶界)和[高偶次消去](../offdiagonal/extract.md#双重归纳)得到同一经验结论。参考测度的一坐标边缘有界，因为固定 $g,h$ 光滑且 $G$ 局部可积。这里使用了任意 $l$ 的入口，不能仅用 (2) 的三行直接代替该处的高偶次。

指数测试用 $P_1(2s)$ 截尾，同上得到纯跨窗簇内的指定桥结论。对 $L_1^n$ 需要的截尾可不用 $D^n$：先在 $2s$ 取 $\int L_1^n d\mu_{gh}^{\,2s}$，用分离区域的一枚 $Y$ 桥和复源的正展开，再作同一分格估计。有限格点分离界中，纵向复指数逐词取绝对值，以固定实轴及非负磁窗 $(g+h)\sqrt{2s}$ 的固定倍数作上包络，直接用[带源分离上界](../offdiagonal/window.md#实场与格距极限)。其余重复点只用每格实际时间的上界及 $P_1(2s)$ 处一条指定桥的总质量界，后者见[计数式](pair.md#一簇跨窗桥)。这给固定 $b,g,h$ 所需的尾界。宽纪录时这里未对任意缩小的端窗声称统一性，也未把 $\mu^{\,s}$ 换回初始零场桥。
