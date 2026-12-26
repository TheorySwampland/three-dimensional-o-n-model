# 按实际时间取切口时全部首根消失

**研究推导，待复核。** 在[无留侧的换端](../duplicate/cut.md)中让第二枚时间标记靠近第一枚。在额外首根有正下界的前缀上，[一次比较](boost.md)迫使第二枚标记的强度相对体积有界。但在通常的时刻，后续路段在本胞内的时间除以胞体积依概率趋于无穷。两者合用，无需轨迹连续，也不要求谱总质量有限。

## 结论

三维最近邻零场单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)及该温度的周期热力学极限。假设 W，先热力学后格距。采用下列任一组二荷纪录与磁链共同子列，允许一般正 Yukawa 混合。

* $N\ge3$ 时的[可积纪录](../duplicate/cut.md#结论)，$1<\rho<3/2$。
* $N\ge3$ 时的[共用角图宽纪录](../duplicate/angle.md#结论)，$3/2<\rho<2$，可由磁增长下界选取。

$w,f$ 为非零非负光滑紧支体窗，实色用 $\sqrt2s^1$，磁窗含 $R^{-3}/\sqrt{g_R}$。写 $\mu_{w,f}$ 为未归一普通桥，寿命 $T$、时间 $s$ 用 $R^3 b_R$ 单位，位置 $I_s$ 用 $R$ 单位。$q_s$ 是截至 $s$ 扣去实际时间后的平方半径，允许停留内切口，$V_q$ 为实际半径下的单色二点，$G$ 是初图的极限磁核。记
$$
       d_s(h)=\big(V_{q_s}(h,h)-V_{\mathbf1}(h,h)\big)_+ .
$$

对任意紧集 $K$，令
$$
       d\Lambda_K=d\mu_{w,f}\,\mathbf1_{\{0<s<T,\ I_s\in K\}}\,ds .
$$
则
$$
    \boxed{\qquad
            d_s(f)\longrightarrow0
                \quad\text{依 }\Lambda_K\text{ 测度}.
          \qquad}                                                   \tag{1}
$$
等价地，当前窗 $f$ 的[首个负根倒数](../spur/single.md)趋零，所用参数为实磁源平方的一半。对任意固定若干光滑紧支磁窗，同样有当前图的全部有限阶磁矩按 $\Lambda_K$ 测度回到高斯 Wick 矩。当前另开的普通桥在固定体窗上的一次时间也回到初图值。可在这些依测度结论上保留任意有界可测的路径筛选，不除以筛选概率。

## 两端窗换权

取固定非负光滑紧支窗 $g$。写 $J_s=1\wedge d_s(f)$。对任意非负光滑紧支 $\phi$，
$$
   \limsup_R\int d\mu_{w,g}\int_0^T \phi(I_s)J_s\,ds
     \ \le\ C\, G(f,g)\lim_R\int d\mu_{w,f}\int_0^T\phi(I_s)\,ds .
                                                                    \tag{2}
$$
$C$ 为绝对常数，$G(f,g)=\int g\,p_f$，$p_f=G*f$。本步在宽纪录也成立。

确实，改取共同终窗 $l=f+g$，未读完的前缀上置
$$
          r_s(h)=\frac{V_{q_s}(R I_s,h)}{V_{q_s}(R I_s,l)}
                    \qquad(h=f,g).
$$
对前缀读数换回终窗 $h$ 等于乘 $r_s(h)$，由[实际时间密度](../traceaxis/active.md#普通链的绝对时间)直接可见。两份比值相加为一。在 $w\to l$ 的试验下，[秩一方向](../spur/direction.md#结论)及[两角式 (1)](../returnpath/phase.md#有限图结论)给出
$$
   d_s(f)=d_s(l)r_s(f)^2+o_{\mathbb P}(1),\qquad
   d_s(l)r_s(f)r_s(g)\le C G(f,g)+o_{\mathbb P}(1) .
                                                                    \tag{3}
$$
误差对所有前缀一致。第二式也可沿[两枚平方](boost.md#用于任意两个固定磁窗)的证明直接取极限，只保留两窗比，不需入口表示。具体采用两角式时，末图的 $l$ 亏损及 $f,g$ 二点与初图的差在一次均值趋零，用[弱腿末图 (1)](../unmarked/extra/weak.md#结论)。故两项的条件期望误差也由鞅极大不等式一致趋零于概率意义。于是其中的 $\Delta(l,l)$ 可换成 $d_s(l)$，$M(f,g)$ 可换成 $G(f,g)$。当前 $V_{q_s}(l,l)$ 一致紧，先截断再放开即可。

因此 $J_s r_s(g)\le C G(f,g)r_s(f)+o_{\mathbb P}(1)$。该不等式的正部误差至多一，用[紧区时间二阶界](../saturation/zero.md#宽纪录)与前缀换权即得 (2)。

## 后段的本胞时间

取固定非负光滑紧支 $\psi$，$L_{s,T}(\psi)=\int_s^T\psi(I_t)dt$，记 $L=L_{0,T}$。按[保留全部微观前段的切口 (1)](../duplicate/cut.md#结论)或[共用角图 (1)](../duplicate/angle.md#结论)，五分量起亦可用[两平面切口](../onset/planes.md#结论)，
$$
 \begin{aligned}
 &\int d\mu_{w,f}\int_0^T\phi(I_s)J_s L_{s,T}(\psi)\,ds\\
 &\qquad=\alpha\int d\mu_{w,\psi p_f}\int_0^T\phi(I_s)J_s\,ds+o(1).
 \end{aligned}                                                       \tag{4}
$$
这是唯一使用无留侧换端之处。三、四分量也可直接由[全前缀首根比较](../spur/lock.md)及[末图恢复](../unmarked/extra/weak.md)得到 (1)。$J_s$ 只读已走段，$\psi p_f$ 是光滑紧支窗。

把 $K$ 所在的一座固定大盒划分为边长 $\delta$ 的半开胞 $A$。在 (4) 为每枚胞取 $\phi=\psi$ 为值在 $[0,1]$、在 $A$ 上为一、支于同心三倍胞的光滑窗。因两端势局部有界，$G(f,\psi p_f)\lesssim |A|$，而 $w\to f$ 的 $\phi$ 时间均值在极限等于 $\alpha\int\phi p_w p_f\lesssim|A|$。用 (2) 并求和，有
$$
    \limsup_R \int d\Lambda_K\,J_s
                  \frac{L_{s,T}(A(I_s))}{\delta^3}
          \le C_K .                                                 \tag{5}
$$
$A(x)$ 是包含 $x$ 的胞，时间用胞指示作窗。这里只对固定分格取过格距极限。

另一方面，对任一 $M>0$ 逐路有
$$
   \int_0^T\mathbf1_{\{I_s\in A,\ L_{s,T}(A)\le M\delta^3\}}\,ds
                           \le L(A)\wedge M\delta^3 .
$$
由[全程占用](../saturation/zero.md#宽纪录)，右端的期望趋于参考桥的相应值，胞界的参考时间均值为零。按[参考胞命中 (2)](mesh.md#参考过程的球平均)，这个值至多为
$$
                C M\delta^3/D(\delta),\qquad
          D(\delta)=\delta^{-3}\int_{|x|\le\delta}G(x)\,dx
                                                 \longrightarrow\infty .
$$
因此逐胞求和，再在互补事件用 (5)，得到
$$
        \limsup_R\int J_s\,d\Lambda_K
                \le C_K\left(M/D(\delta)+1/M\right).
$$
依次令 $\delta\downarrow0,\ M\uparrow\infty$ 即得 (1)。此处没有用真实格步的命中概率逼近参考命中概率。

## 当前图的其它读数

将 $f$ 放大成覆盖全部所需窗绝对值的固定非负光滑紧支窗 $l$ 并保留 $l\ge f$。按 (1) 在 $w\to l$ 上 $d_s(l)\to0$，故由[首根结论](../spur/single.md)及[秩一方向](../spur/direction.md#结论)恢复普通二点和首根。原来按整路概率的一致误差可乘紧盒时间传到 $\Lambda_K$，仍用时间二阶界。于是对任意固定非负子窗 $u\le l$，$V_{q_s}(u,u)\to G(u,u)$ 且相应的亏损趋零，亏损由 $l$ 的亏损上控。普通二点、各窗自身高斯化给出全部混合 Wick 矩，具体用[逐配对比较 (3)](../unmarked/extra/weak.md#结论)，在当前图上用 $l$ 规范并放开所有实色配法，再线性组合。

对当前图上一条新桥的两枚固定端 $u,v$，由[后段一访比较](../overlap/bilinear.md#终窗与时钟)可再得每个非负光滑紧支 $\psi$ 上
$$
      \int L(\psi)\,d\mu^{q_s}_{u,v}
                    \longrightarrow\alpha\int\psi\,p_u p_v .
$$
这里该页的一访上界使用 $l$ 为原桥终端，真实后段对固定钟的条件时间一致紧。最后由 $f\le l$ 换回原试验。

(1) 允许对 $s$ 加任一相对上述测度一致可积的密度，例如在紧支钟下取第一次泊松观测，只计观测成功的部分且不除以成功率。它不直接适用于沿每条路选择一个可能落在极短时间段内的最大上冲时刻。
