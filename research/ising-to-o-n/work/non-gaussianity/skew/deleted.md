# 只留一个开块时的同色与异色响应

**研究推导，待复核。** 固定有限 $N\ge3$。先给有限图结论，再取[缩窗余向量](../radiallaw/vector.md)的三维最近邻铁磁球面、周期磁化率端点、W 及共同尺度，允许 $c_s/c_r\to0$。$X,Y,Z$ 为实色，均乘过 $\sqrt2$。记 $u_c(P)$ 为 $X$ 轴 FK 块 $c$ 在非负窗 $P$ 上的磁质量，$v_d(P)$ 为 $Y$ 轴相应量。

## 给定一块以后的单调性

以 $\sum_{c\in\mathcal C_X} d\mathbb P$ 计每个非空 $X$ 块。给定其顶点集 $c$ 及其上 $X$ 轴的绝对值，另在全图给出除了 $X,Y,Z$ 以外各轴的真实坐标，统称 $\mathcal H_c$。无需给出该块的内部选边。给非负窗 $P,Q$，可依赖 $\mathcal H_c$，定义
$$
    A_c(P,Q)=\sum_{c'\ne c}u_{c'}(P)u_{c'}(Q),\qquad
    B_c(P,Q)=\sum_d v_d(P)v_d(Q).
$$
则对任意两个非负窗对的非负线性组合 $A_c,B_c$，允许两边用不同的表，
$$
     \operatorname{Cov}(A_c,B_c\mid\mathcal H_c)\le0 .             \tag{1}
$$
确实，令 $q_i=X_i^2/2$，$a_i=1-\sum_{j\notin\{X,Y,Z\}}(s_i^j)^2$。$X$ 块 $c$ 以外的 $q$ 密度，相对独立的径向先验，正比于
$$
       Z_X^{\rm ext}(q)\ Z_{YZ}(a-q)
              \exp\left(-\sum_{\substack{i\in c,\ j\notin c}}
                           J_{ij}\sqrt{q_i q_j}\right).              \tag{2}
$$
这里第一个配分用外部诱导图，第二个用全图。每条穿界边必须闭，用 Edwards–Sokal 的开闭权与 $X$ 的作用相乘，闭权恰给 $e^{-J_{ij}\sqrt{q_iq_j}}$，与符号无关。块内 $X$ 边须连通，由已给资料决定其总因子。最后一项作为外部变量只是逐点因子的积，故 (2) 仍有[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)。给定全部 $q$，外部 $X$ 和全图 $Y,Z$ 两套资料独立。$A_c$ 的条件均值是外部 Ising 二点，按 $q$ 递增；$B_c$ 的是全图圆周单轴二点，递减。即得 (1)。

## 定住另一根轴再比较

若还给定全图的 $Z$，记扩张后的资料为 $\mathcal H'_c$。此时在 (2) 改用 $a_i=1-\sum_{j\notin\{X,Y\}}(s_i^j)^2$、$Z_Y(a-q)$ 和相应的径向先验。结论 (1) 仍成立。对同一非负窗对，另有
$$
       \mathbb E[A_c(P,Q)\mid\mathcal H'_c]\le
         G^{0,c}(P,Q)\le
       \mathbb E[B_c(P,Q)\mid\mathcal H'_c].                       \tag{3}
$$
中间量为固定余轴后**整个删去 $c$** 时，外部圆周图的一根实色二点。把 $P,Q$ 在删点处设零。

证明时，以外部圆周图的 $q$ 律为基准，(2) 的密度比除常数外是末项及
$$
                     Z_Y^{\rm full}(a-q)/ Z_Y^{\rm ext}(a-q)
$$
的乘积。两者按外部 $q$ 都不增。后一个比随外部 $Y$ 半径不减，因为加点及增边使任意已有边的符号二点不减，新增边的对数导数也非负，由 Ising Griffiths 即得。故在 (2) 下外部 $X$ 真二点至多为基准下的值，外部 $Y$ 若只用外部边已至少为基准下的值，恢复全部 $Y$ 只会增大。两根基准轴同值，证明 (3)。$\mathcal H'_c$ 的 (1) 与 (3) 也适用于先给出全部其余 $N-2$ 坐标再指定 $c$ 的次序。

## 缩窗的三份二次量

取非负光滑紧支 $v$，置
$$
          P_c=\frac1\tau\int v(x)\,u_c(p_{r,x})p_{r,x}\,dx .
$$
它只读 $\mathcal H_c$。用[两桥分类](../radiallaw/category.md)中的阈值，小块指 $u_c([h_0]_s)\le\delta$，$h_0$ 在所用支撑邻域有正下界。记 $\sum_{\rm small}$ 为对这些块求和，先取格距再送 $\delta\downarrow0$。则
$$
 \boxed{\quad
 \lim\mathbb E\sum_{\rm small} A_c(P_c,P_c)
   =\lim\mathbb E\sum_{\rm small}G^{0,c}(P_c,P_c)
   =\lim\mathbb E\sum_{\rm small} B_c(P_c,P_c)
   =\iint v(x)G(x-y)H(x-y)v(y)\,dx\,dy .
 \quad}                                                             \tag{4}
$$
第一、三份就是两种块表的小块首行和，按该页的有序编号计数。两窗支撑允许相同，可由[缩窗逐腿界](../radiallaw/patch.md)的 $2\rho<3$ 去掉任意窄的对角带。中间用 (3) 夹住。故 (3) 的两份非负缺口，在小块上取和后都趋零。也可在这两份误差中乘任意有界的 $\mathcal H'_c$ 可测权。

## 余向量的正系数只需读取一块

令 $\eta,C_\eta$ 为[余向量收缩](../radiallaw/vector.md#余项的收缩)的近似单位及常数，置
$$
 \begin{aligned}
    a_{c,\epsilon}(v)
       &=\frac{\epsilon}{C_\eta\tau}
          \int v(x)u_c(p_{r,x})
                  A_c(p_{r,x},[\eta_{\epsilon,x}]_s)\,dx,\\
    b_{c,\epsilon}(v)
       &=\frac{\epsilon}{C_\eta\tau}
          \int v(x)u_c(p_{r,x})
                  B_c(p_{r,x},[\eta_{\epsilon,x}]_s)\,dx .
 \end{aligned}
$$
前者删去本块，只用其它同色块；后者保留另一色全部块。写
$$
                    d_{c,\epsilon}=\mathbb E[a_{c,\epsilon}\mid\mathcal H_c] .
$$
有
$$
 \boxed{\quad
 \lim_{\epsilon\downarrow0}\limsup_{\delta\downarrow0}\limsup_s
   \mathbb E\sum_{\rm small}
           \left[(a_{c,\epsilon}-d_{c,\epsilon})^2+
                 (b_{c,\epsilon}-d_{c,\epsilon})^2\right]=0,\qquad
 \lim_{\epsilon\downarrow0}\lim_{\delta\downarrow0}\lim_s
                    \mathbb E\sum_{\rm small}d_{c,\epsilon}^2=H(v,v).
 \quad}                                                             \tag{5}
$$
最后一个迭代极限亦可全取上、下极限。特别在 $N=3$ 时 $d_{c,\epsilon}$ 只需这一块的形状及块上本色的绝对值。若把 $\mathcal H_c$ 换成 $\mathcal H'_c$，同样有 (5)，并可把两条路的条件期望换成 (3) 中的基准值按相同系数积分。

为证，按[缩窗平方的条件涨落](thermal.md)记 $C_X=A_X-\mathbb E[A_X\mid\mathcal A]$，$\mathcal G$ 给出全绝对值及全 FK 开边。先说明
$$
  \frac{\epsilon}{2C_\eta}\int v(x)
           \big[C_X(dx)-\mathbb E[C_X(dx)\mid\mathcal G]\big]\,
                                     X_s(\eta_{\epsilon,x})
          \longrightarrow V_X(v)                                 \tag{6}
$$
在联合极限的二阶逼近意义下成立。先固定 $\epsilon$ 送格距，再送 $\epsilon\downarrow0$。此处记号 $C_X(dx)$ 指按定义的格胞密度积分。固定平滑度时可以先在空间用有限分割，近似任意光滑平移窗。所有矩上界统一于模由同一大窗控制的权，故也可用 Fourier 展开及快速衰减的系数控制余项。给定开边的均值部分在二阶消失，乘固定磁窗也可消去，因为有一致高阶矩。余项的极限为
$$
                 \frac{\epsilon}{C_\eta}\int v(x)
                              (X V_X)(x)\,\mathbf X(\eta_{\epsilon,x})\,dx .
$$
按[独立参考向量的计算](../radiallaw/vector.md#恢复矩阵本身)，收缩同色两根普通腿给 $V_X(v)$，余下的二阶误差与该页 (4) 的余项同阶，至多 $C\epsilon^2(1+|\log\epsilon|)$。

在 (6) 左侧以 FK 块符号展开，两个不同块的交叉项乘上另一枚磁腿，线性符号 $\sigma_c$ 的系数恰为 $a_{c,\epsilon}$。而 $V_X$ 的[异色非负系数](../radiallaw/vector.md#每根实轴上的符号系数)为 $b_{c,\epsilon}-b u_c([v]_s)$。两份表达在二阶趋同，因此 Parseval 给
$$
 \lim_{\epsilon\downarrow0}\limsup_s
   \mathbb E\sum_c
       |a_{c,\epsilon}-b_{c,\epsilon}+b u_c([v]_s)|^2=0 .
$$
限到小块后用[磁窗的小块消失](../reconnect/sign.md#任意小团簇的总贡献)去掉最后一项，最后用条件负关联 (1)，
$$
   \mathbb E[(a-d)^2+(b-d)^2\mid\mathcal H_c]
                    \le \mathbb E[(a-b)^2\mid\mathcal H_c].
$$
这证明 (5) 首式，次式再用[余向量集中在小块](../radiallaw/dust.md#结论)即可。对 $\mathcal H'_c$ 同理，而以 (3) 夹入的中间值和 $d$ 的平方差由两端条件均值的平方差控制。
