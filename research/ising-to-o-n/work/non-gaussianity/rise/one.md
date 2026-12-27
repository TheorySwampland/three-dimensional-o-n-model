# 只由直连一访推出远壳的精确比值

**研究推导，待复核。** 采用[指定臂二访的三个上界](gram.md#结论)的三维零场最近邻球面、$N=3,4$、偶周期磁化率端点原温度周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录及严格向外幂。沿给定的有效图 $q$，要求每个固定内紧盒最终都在可测量区内，且可用上述局部比较。假定磁极限 $G$ [无死亡](outside.md#结论与次序)。

## 只需一份多项式

每张图任取非负外腿 $U,P$，按普通磁单位 $S_i=z_i/\sqrt{g_s}$，$d\ell=s^{-3}d\#$ 读内窗。在单位胞 $D$ 上调到直连一访 $A_D=1$。只要求
$$
          a_s(i)=\langle z_U z_P\bar z_i^2\rangle_q/(2 b_s)
             \longrightarrow a(x),\quad x=i/s ,
                                                                    \tag{1}
$$
在每个固定盒上取格胞一次范数，$a$ 是同一份多项式。也可以只要求每条子列还能取到满足 (1) 的子列。记
$$
                  Q_s(i,j)=\tfrac12
                    \langle z_U z_P\bar S_i\bar S_j\rangle_q .
$$
则
$$
   \boxed{\quad
            a_s\longrightarrow1,\qquad Q_s\longrightarrow\sqrt2
                     \quad\text{在紧集上强一次收敛} .
         \quad}                                                     \tag{2}
$$
分别对 $W=U,P$，也有
$$
          \frac{V_q(W,S_i)}{V_q(W,S_{\mathbf1_D})}
                                      \longrightarrow1
                   \quad\text{在紧集上强一次收敛}.                  \tag{3}
$$
没有对任一单端行或两枚终点的共同平移预设多项式，也不要求入口的具体形状。

## 负型换成反向 Cauchy

在每座固定扩大胞，(1) 和单位积分保证当地一访有正极限，按[直连二访判据](double.md#结论)有两臂质量与其可比。故与[无死亡的原证明](outside.md#结论与次序)一样，取共同聚点有 $Q_s\to Q$ 在每个紧盒强一次收敛，$q_0(x)=a(x)/\alpha$ 是其局部对角，$\alpha=1/\sqrt2$。$a$ 非负而非零，故 $q_0>0$ 几乎处处。两份单端行由[换胞](../frame/adjacent.md#结论)和[弱行紧性](../frame/intercept.md#结论)有局部强一次聚点。

固定有界紧支非负概率密度 $f$，置
$$
             V=Q(f,f),\qquad m(x)=Q(x,f),\qquad p(x)=(G*f)(x).
$$
在任一固定大盒内，$Q$ 只有至多一个正方向。可由[单端行的核](plain.md#保留一根外端的负型)取得，或者直接用双槽的 Gram 表示。以非负窗为变量，$Q$ 的限制在任意两窗上系数非负，故
$$
           Q(f,l)\ge\sqrt{Q(f,f)Q(l,l)},\qquad
               m(x)\ge\sqrt{q_0(x)V}\quad\text{几乎处处}.           \tag{4}
$$
先后把两窗换成小球，在共同的 Lebesgue 点得到 $Q(x,y)\ge\sqrt{q_0(x)q_0(y)}$ 几乎处处。因此 $V\ge(\int f\sqrt{q_0})^2>0$。

取[有发散总权的远壳](outside.md#有发散总权的远壳)，记号 $J,\phi_j,v_j,Z_j,m_j,B_n,S_n$ 不变。复用该页二阶矩计算时只改同壳一步。在[三个上界](gram.md#结论)的极小值中取前两项的几何平均，
$$
      \min\{G(x-y)^2V,\ q_0(x)p(y)^2\}
          \le G(x-y)\sqrt{Vq_0(x)}\,p(y)
          \le G(x-y)m(x)p(y).
$$
故同壳仍有 $\mathbb M(Z_j^2)\lesssim_{K,f} m_j/v_j$。跨壳时保留平方核，误差至多 $C_{K,f}2^{i-j}(m_i+m_j+V)$。即使尚未证明 $m_i$ 一致有正底，逐项求和也得到
$$
       S_n^2\le V\Big[2\sum_{j\le n} v_j m_j B_{j-1}
                                    +C_{K,f}(S_n+V B_n)\Big].      \tag{5}
$$
因而 $S_n/B_n$ 有界。若 $a$ 的次数 $p_*>0$，则 $\int\phi_j\sqrt{a}\gtrsim 2^{jp_*/2}$，用 (4) 矛盾。故 $a=1$，$q_0=c=1/\alpha$。

## 在远处选同一个位置

现在 $V\ge c,\ m(x)\ge c$。令 $\delta_f=\limsup_n S_n/B_n-c$。按[远壳末节](outside.md#以趋于同点的窗消去差)在 (5) 中先合计常数 $c$，剩余非负部分的 $B_{j-1}$ 换成 $B_n$。得
$$
                       \delta_f^2\le (V-c)(c+2\delta_f).
$$
另给一窗 $l$，写 $m_f,m_l$ 表相应的两份 $m$。对任给 $\epsilon>0$，在足够大的 $n$ 用同一份 $\sum_{j\le n}v_j\phi_j/B_n$ 平均，可选 $x$ 使
$$
        m_f(x)+m_l(x)\le 2c+\delta_f+\delta_l+\epsilon .
$$
两窗所需的 $J$ 只差有限首段，可预先取相同的集合。还可要求在 $x$ 处小球平均能同时读出 $q_0,m_f,m_l$。

在两窗及该小球概率窗上的三阶矩阵取小球极限，正惯性指数至多一。把对角为 $c$ 的第三行列消去，剩下的二阶阵半负，故
$$
        c Q(f,l)
              \le m_f(x)m_l(x)
                +\sqrt{(m_f(x)^2-c Q(f,f))(m_l(x)^2-c Q(l,l))}.
$$
令 $f,l$ 分别缩到几乎处处的一对位置。两份自配都趋于 $c$，故 $\delta_f,\delta_l\to0$。每对窗各取上述同一个 $x$，再令 $\epsilon$ 也趋零，右侧趋于 $c^2$。与 (4) 合得 $Q=c$。

最后用任意一根单端行的强一次聚点 $h$。在 $\int h v=0$ 的实测试上，按格点先减去合适的 $\mathbf1_D$ 倍数，[负型](plain.md#保留一根外端的负型)给 $c(\int v)^2\le0$。因此 $h$ 与常数行成比例，单位胞归一后即为一。这证明 (3)。
