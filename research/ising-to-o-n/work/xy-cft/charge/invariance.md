# 远端预测对归一化局部转角渐近不变

**条件推导，待复核。** 采用[两侧插入](separation.md)的记号。首先只要求[前缀条件](prefix.md)并取该文可用尺度。$F$ 是 $S_+$ 或 $S_-$ 上任意 $|F|\le1$ 的真实记录，$r=\mathbb E[F\mid X_0]$，$\tau_u$ 是第零层按 $u f(x/R)/\sqrt{M_R}$ 平移，$Z=Z_R(f)$ 是[平方根似然得分](likelihood.md)。写 $V=\int|\nabla f|^2$。

## 结论

一致于这些记录，有
$$
 \boxed{\qquad
   \mathbb E|r\circ\tau_u-r|^2\longrightarrow0
                          \qquad(u\in\mathbb R\text{ 固定}).
 \qquad}                                                            \tag{1}
$$
对于分属两侧的 $F_-,F_+$ 和任意固定有限组测试的得分向量 $\mathbf Z$，若 $g$ 有界连续，则
$$
  \mathbb E[(g(\mathbf Z)-\mathbb E g(\mathbf Z))F_- F_+]=o(1)        \tag{2}
$$
也一致成立。若标准柱曲率一致有界，还有
$$
         \|D_f r\|_{L^2(X_0)}=o(\sqrt{M_R})=o(\sqrt{\log R}),
              \qquad D_f=\sum_x f(x/R)\partial_{\theta_{0,x}} .      \tag{3}
$$
这把[半图导数估计 (2)](../screen/boundary.md#面上的向量)的主阶消掉，未给出常数阶上界。

## 两个非负轨道

只需取 $0\le F\le1$，一般情形分实虚部及正负部。下面使用[两侧插入 (1)、(2)](separation.md#在自旋空间中插入实相位)的普通有界记录版本。该证明对[前缀尺度](prefix.md)原样有效，因切向反射只用同缝高斯极限，移动 $F_\pm$ 时只用实相位配分不增，标准柱界仅在另外的钉扎版本才用。

令 $L_s=L_R(s)$，$A_s=L_s(r\circ\tau_s)$。以整面平移换元得到
$$
 0\le A_s\le L_s,\qquad
 \mathbb E[A_s A_{s+t}]=\mathbb E[r L_t(r\circ\tau_t)]
                         =e^{-t^2 V/2}\mathbb E r^2+o(1).
                                                                         \tag{4}
$$
末步在两侧取 $F$ 与其反射，对第零层条件独立，两个预测量相同。任取尺度和记录的序列，取子列使 $\mathbb E r^2\to c_0$。由[似然轨道](prefix.md#真实角层)，$L_s$ 联合趋向
$$
                 L(s)=e^{s Z_\infty-Vs^2},\qquad Z_\infty\sim N(0,V)
$$
且每个固定 $s$ 的 $L_s^2$ 一致可积。$f=0$ 时所有断言直接成立，以下取 $V>0$。在有理点抽取 $(L_s,A_s)$ 的联合极限 $(L(s),A(s))$。由 (4)，$A$ 极限的二阶增量至多 $c_0 V t^2$，可取连续版本。于是 $0\le A\le L$ 对全实轴成立。

两条轨道的共同换元给每个实 $s$ 及非负 Borel 函数 $H$ 以
$$
  \mathbb E\!\left[L(s)^2 H\!\left(
        \frac{L(s+\cdot)}{L(s)},\frac{A(s+\cdot)}{L(s)}\right)\right]
                                =\mathbb E H(L,A).
$$
先在有限有理参数上对有界连续检验由格点换元取极限，利用 $L_s^2$ 一致可积及 $L(s)>0$。再用连续版本和高斯矩扩到实参数，按测度相等扩到非负检验。额外给定的有限实点也可一起抽取，其值由 (4) 与有理逼近唯一确定。

## 支配轨道的刚性

记 $D=\int L(s)^2ds$。如[平均自相关](rigidity.md#平均自相关)中取检验，将其中两个平移因子改成 $A$，得
$$
      \mathbb E\!\left[\frac{\int A(s) A(s+t)\,ds}{D}\right]
                    =\mathbb E[A(0)A(t)]=c_0 e^{-Vt^2/2}.
$$
具体地取 $H(L,A)=A(0)A(t)L(-s)^2/D$ 后对 $s$ 积分。各轨道上的被积自相关为非负函数，其 Fourier 变换也是非负的 $|\widehat A|^2/D$。故在任意子事件上取期望，所得函数与 Fourier 变换均分别受上式高斯及其 Fourier 变换控制。由[正函数的 Hardy 论证](rigidity.md#正函数与正-fourier-变换)，几乎每条轨道的自相关是同一高斯的非负倍数。

若 $A$ 不恒为零，由[高斯和分解](rigidity.md#单条轨道)，$A$ 本身为某个 $a\exp(bs-Vs^2)$。因 $A(s)\le L(s)$ 对所有实 $s$，必有 $b=Z_\infty$。零轨道也满足
$$
                           A(s)=A(0)L(s).
$$
因此沿任意子列，$A_u/L_u-A_0$ 依概率趋零，再用有界性得 (1)。

## 独立性与导数

应用两侧插入公式及 (1)，在 $\mathbb E[r_- L_u(r_+\circ\tau_u)]$ 中把 $r_+\circ\tau_u$ 换成 $r_+$，只付 $o(1)$。故
$$
     \mathbb E[L_u F_- F_+]
                     =e^{-u^2 V/2}\mathbb E[F_- F_+]+o(1).
$$
用似然展开及一致可积，在 $\mathbf Z$ 的每个实线性方向读出乘 $F_- F_+$ 后的极限矩母函数。有限正测度由它确定，取子列即得 (2)。

在标准柱曲率有界时，再证明 (3)。由[半图导数界](../screen/boundary.md#面上的向量)，$A_s,L_s$ 作为 $s$ 的函数，其一阶和二阶导数的二阶矩一致有界。有限面上这是把 $\Omega r$ 和 $\Omega$ 在 Haar 空间平移，再除以 $\Omega$，其中 $\Omega$ 是真实层平方根密度。第一、二阶导数界由 $M_R\asymp\log R$ 得到。取无限层时，固定 $R$ 的有限参数可由局部逼近取极限，导数的二次差商界保留。于是对 $0<h<1$，
$$
 \left\|\frac{D_f r}{\sqrt{M_R}}\right\|_2
   =\|A'_0-r L'_0\|_2
   \le h^{-1}\|A_h-r L_h\|_2+C h .
$$
第一项对固定 $h$ 由 (1) 和 $L_h^2$ 一致可积趋零，最后送 $h\downarrow0$。
