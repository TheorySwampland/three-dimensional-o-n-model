# 真三荷的镜面取等决定任意多处分离词

**研究推导，待复核。** 取[五条真路径](join.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点原温度周期热力学极限 $\pi$、反设 W 和共同纪录。使用该页 (5) 与[双中心的原图读数 (1)](../harmonic/nativejoin.md)合给的真三荷反射取等。本文的归纳不要求高荷的格点方差有界。

## 结论

设 $P_i$ 为次数 $j_i\in\{1,2,3\}$ 的复系数齐次调和多项式，$x_i$ 为两两互异的宏观点。用 $\mathbf S=\sqrt2\,s$、$u_1=\sqrt{g_R},\ u_2=b_R,\ u_3=\sqrt{k_R}$，用 $\mathcal X$ 表各实色独立且有共同磁核极限 $G$ 的形式高斯场。则
$$
      \boxed{\qquad
       \pi\prod_i\frac{P_i(\mathbf S_{[Rx_i]})}{u_{j_i}}
             \longrightarrow
        \mathcal W \prod_i\frac{P_i(\mathcal X(x_i))}{\sqrt{j_i!}} .
          \qquad}                                                  \tag{1}
$$
只在异点配对，互离紧集上一致。特别在同平面正负三荷之间，
$$
      \frac{k_{\lfloor tR\rfloor}}{k_R}
                  \longrightarrow G(te_1)^3,\qquad
        \frac{\sqrt{k_{\lfloor tR\rfloor}}/g_{\lfloor tR\rfloor}^{3/2}}
             {\sqrt{k_R}/g_R^{3/2}}\longrightarrow1
                    \qquad (0<t<\infty).                           \tag{2}
$$
两式对紧倍率区间一致。这里的 (1) 与[高荷的第一种单位](../blocktilt/sphere.md#结论)在三荷处使用不同分母，容许 $\sqrt{k_R g_R}/b_R^2\to0$。

固定一张坐标真面，记 $\Pi$ 为整面条件预测，$\theta$ 为反射，全部点位于同一开侧。令 $m_i=\Pi[\mathbf S_{[Rx_i]}/\sqrt{g_R}]$，把右边 Wick 值改按均值 $m_i$ 及异点协方差
$$
               [G(x_i-x_j)-G(x_i-\theta x_j)]I_N
$$
计算，记为 $Q(m)$。则
$$
        \boxed{\qquad
        \left\|\Pi\left[\prod_i P_i(\mathbf S_{[Rx_i]})/u_{j_i}\right]
                       -Q(m)\right\|_2\longrightarrow0 .
          \qquad}                                                  \tag{3}
$$
对参考盒与此词有坐标间隙的全部普通磁槽，另有[单中心 (2)](projection.md#结论)的逐阶 Hilbert–Schmidt 收敛。

## 逐处拆开

按三荷中心数归纳，零处用[低阶分离公式](../frame/rigid.md#分离词)。在某一中心 $x$ 写 $P(t)=(u\cdot t)^3$，$u=(e+\mathrm i e')/\sqrt2$ 为两正交单位实色的零方向。由[固定纵轴的张成性](../blocktilt/sphere.md#固定共同纵轴)只须考虑这种情况。先把其余所有点放在与 $x$ 有严格间隙的同一侧，取中间坐标面。以 $x$ 附近距离阶为 $\delta$ 的三个互离真点 $y_1,y_2,y_3$ 作替代
$$
       J_\delta=\frac1{\sqrt6}
                  \prod_{l=1}^3\frac{u\cdot\mathbf S_{[Ry_l]}}{\sqrt{g_R}} .
$$
按[真面取等 (5)](join.md#真面取等)及[单中心分离](projection.md#结论)，在反射范数中这项替换的误差先送格距再送 $\delta\downarrow0$ 趋零。另一侧全词的反射平方由[真实分离上界 (1)](exterior.md#分离上界)及 $k$ 的内档纪录一致控制，故在原矩可作同一替换。应用归纳并送 $\delta\downarrow0$，三枚新腿之间都不配对，得到 (1)。

对于一般位置，通过[切向解析平移](wedge.md#一个小团与任意侧的其余点)把 $x$ 以外的点按组移动到其同一侧。每步仍有坐标空带及[真实分离上界](exterior.md#分离上界)控制两侧近镜反射平方。故按[一处中心](projection.md#其余点)的证明把极限等式逐次传回。对任意收敛到互离位置的列成立，给出一致性。(2) 随即成立。

最后把每处中心拆开为其次数那么多枚普通互离点，分拆系数为 $1/\sqrt{j_i!}$，仍按对称张量缩并。对整词先平方反射误差，四项均已由 (1) 确定，凡同组内配对由去迹消失，故误差在两次极限下趋零。对普通词用[真面预测 (4)](../frame/rigid.md#真面预测)及点预测在各固定阶范数的连续性，即得 (3)。带普通磁槽的结论再由[反射平方与近对](../blocktilt/projector.md#带外点的-wick-系数)得到。
