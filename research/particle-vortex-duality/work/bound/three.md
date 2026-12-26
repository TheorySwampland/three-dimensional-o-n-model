# 触面总权的三阶一致可积与同迹消失

**原格推导，待复核。** 用[触面记号](visit.md#共同触面迹与端口)。取 $R\to\infty$，温度允许变化。假设 $b=g(R)$ 与任意固定倍率的磁轴值可比、$X_R\lesssim R^3 b$，并有
$$
                \lim_{h\downarrow0}\limsup_R
          \frac{\sum_{|v|_\infty\le hR}G_{\rm lat}(v)}{R^3 b}=0 .     \tag{1}
$$
在过点镜面左侧固定紧盒 $K$ 中，盒到镜面有正距离。记
$$
 \lambda_R=\frac1{R^3b}\sum_{x/R\in K}\Lambda_x\delta_{x/R},
       \qquad M_R=\lambda_R(K),\qquad
       B_R=\frac1{R^6 b^2}\sum_{x/R,y/R\in K}\sum_{p\in\mathcal P}
                                            L_p(x)L_p(y).
$$
辅助测度均取于镜像对称自由盒。下文 $\limsup_R\mathbb E$ 始终指固定 $R$ 时先取盒耗尽上极限。特别不需要预设整份配对过程的无限体积极限。

## 结论

有
$$
    \boxed{\qquad
    \lim_{T\to\infty}\limsup_R
                   \mathbb E[M_R^3\mathbf1_{M_R>T}]=0.
          \qquad}                                                     \tag{2}
$$
再设所有固定 $d>0$ 有 $R^4 N(\lfloor dR\rfloor)\to0$，则
$$
                \boxed{\quad
                \limsup_R\mathbb E[M_R B_R]=0 .
                \quad}                                                \tag{3}
$$
故三枚触面标记中任意一对同迹的全部质量，在该体积单位下趋零。结论允许三个窗口相交，也允许只保留任意给定的同迹次序。

## 三标近点与四标远点

先由[三标估计 (10)](../../../ising-to-o-n/work/sector/residue/third.md#用另一套配对去掉非直连损失)得到一次行和即可积分的上界。三点中最近的一对记为 $y,z$，另一点为 $x$。记 $l$ 为三点直径，距离用最大范数。取 $A=\max(b,g(\lfloor l/2\rfloor))$，则 $G_{\rm lat}(x-y),G_{\rm lat}(x-z)\le A$。所引上界为 $C_K b A(A+G_{\rm lat}(y-z))$。写
$$
                  h(v)=b+g(\lfloor |v|_\infty/2\rfloor).
$$
故
$$
             \mathbb E[\Lambda_x\Lambda_y\Lambda_z]
                                  \le C_K b h(x-y) h(y-z).           \tag{4}
$$
允许重合点，三者全同也可用 $\Lambda_x\le1$ 和 $\mathbb E\Lambda_x\lesssim b$。为应用有限图结论，固定 $R$ 取盒充分大，全部镜像下界由局域磁矩收敛和轴值比较保证，其余上界用全格支配。由[坐标压缩](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)，$\sum_{|v|_\infty\le l}h(v)\le C(X_{2l}+b(1+l)^3)$，只须将轴值 $g(m)$ 所在壳的点数 $O((m+1)^2)$ 计入同半径的一范数壳。故 (4) 的两条边逐次求和，得到 $\limsup_R\mathbb E M_R^3<\infty$，且
$$
    \lim_{r\downarrow0}\limsup_R\mathbb E
          \int_{\operatorname{diam}\{u,v,w\}\le r}
                 d\lambda_R(u)d\lambda_R(v)d\lambda_R(w)=0.         \tag{5}
$$
这里按三种最近对分别估计，两条边的行和都有 (1) 的小量。

对每个固定 $r>0$，另一方面有
$$
     \limsup_R\mathbb E
        \int_{\min_{i<j}|u_i-u_j|_\infty>r}
                      \prod_{i=1}^4 d\lambda_R(u_i)\le C_{K,r}.
                                                                         \tag{6}
$$
确实[余弦差表示 (11)](../../../ising-to-o-n/work/sector/residue/fold-moment.md#镜面角差的正表示)在四枚标记时逐点给 $\mathbb E\prod_{i=1}^4\Lambda_{x_i}\le\langle\prod_{i=1}^4\cos(\theta_{x_i}-\theta_{x_i'})\rangle$。八枚磁点两两分离，按复 Wick 上界至多 $C_{K,r} b^4$，正好支付归一。并未要求四次矩在重合带上有上界。

## 不集中时四个点能够互离

若有一个半径 $r$ 的小球带有至少 $M_R/8$ 的质量，直径至多 $2r$ 的三点积分至少为 $(M_R/8)^3$。否则 $M_R>0$ 时，从 $\lambda_R/M_R$ 独立抽四点，后面每一点落在以前各点半径 $r$ 球外的条件概率至少依次为 $7/8,6/8,5/8$。因此 (6) 中的互离积分至少为 $(7\cdot6\cdot5/8^3)M_R^4$。在第二种情形的 $M_R>T$ 事件上，三次矩至多为该积分的 $C/T$ 倍。先固定 $r$ 令 $T\to\infty$，再用 (5) 送 $r\downarrow0$，得 (2)。

若所有分离流轴值消失，按[删去远端口](visit.md#先删远端口的标记再取平方)令 $V_R$ 为坏标归一总权。固定 $\delta>0$ 时 $\limsup_R\mathbb E V_R=0$。$0\le V_R\le M_R$，故 $\limsup_R\mathbb E V_R^2=0$。含一枚坏标的同迹两访质量至多 $2\mathbb E[V_R M_R]$，其余由[近投影与同点](visit.md#近投影与同点的代价)在 $\delta\downarrow0$ 后消失。于是 $\limsup_R\mathbb E B_R=0$。最后
$$
                 M_R B_R\le T B_R+M_R^3\mathbf1_{M_R>T}
$$
由 $B_R\le M_R^2$ 得到，结合 (2) 即证 (3)。
