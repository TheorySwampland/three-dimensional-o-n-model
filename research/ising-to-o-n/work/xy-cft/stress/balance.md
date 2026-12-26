# 第一条迹的质量和单位方向差的两次幂

**格点定理，研究推导待复核。** 取[方形接线](incidence.md)的真实单位方形，$\beta=\beta_\chi$，记
$$
       U(R)=E[j_1(0)j_1(R e_3)],\qquad
       \delta(R)=-\mathbb E_*[\varepsilon\rho\rho']
                         =\frac{Y_1(R)}{T_1^*(R)} .
$$
有
$$
 \begin{gathered}
      T_1^*(R)\asymp U(R),\qquad
      T_1(R)=\frac{2}{\beta_\chi^2}U(R)
                         \left(1+O(R^{-2}\log^2 R)\right),\\
      0\le\delta(R)\le C R^{-2}\log^2 R,\qquad
      \sum_{r\ge R}(r-R+1) T_1^*(r)\delta(r)\le C U(R).
                                                                    \tag{1}
 \end{gathered}
$$
在无界多个二幂距离 $R$ 上还同时有
$$
       \boxed{\qquad cR^{-2}\le\delta(R)\le C R^{-2},
                        \qquad R^6 Y_1(R)\ge c .\qquad}             \tag{2}
$$
这里没有假定标准柱曲率有界或磁场标度极限存在。$\delta$ 测的是两端都保留方向均值后的偏差；去掉方向均值的点积偏差尚无相应下界。

## 切向质量和空带

由四条边的式子
$$
           2\beta_\chi W_1=j_1(a)+j_1(d)+j_2(a)+j_2(b).
$$
两个和间的交叉项为零，因为沿第一轴作通过方心的反射，第一和反号，第二和不变。因此
$$
       \beta_\chi^2 T_1(R)=U(R)+E[j_1(0)j_1(R e_3+e_2)] .
$$
第二项由[同缝折叠正性](../../ward/trace.md#同缝的正性)非负，由垂直第三轴的反射 Cauchy 至多 $U(R)$。故由[统一余量](incidence.md#单位方形的统一余量)即有 $T_1^*\asymp U$。

以第三轴作时间，在第一个横键向量的能量和横动量联合正谱测度中记能量为 $E$。到距离 $R$ 的权为 $e^{-RE}$。两种切向键在只读能量时有同一测度。对空间差分，[联合谱锥](../../ward/flux/cone.md)给出
$$
            1-\cos k_l\le C(1-e^{-E})^2 .
$$
于是写 $\Delta_+^2 U(R)=U(R)-2U(R+1)+U(R+2)$，
$$
  0\le 2U(R)-\beta_\chi^2 T_1(R)\le C\Delta_+^2 U(R),\qquad
  0\le Y_1(R)\le C\Delta_+^2 U(R).                                  \tag{3}
$$
第二式用 $2\beta_\chi V_1=\nabla_1 j_2-\nabla_2 j_1$ 和两项范数的三角不等式。乘 $r-R+1$ 求和，正谱在每个正能量上恰抵消两次差分，即得 (1) 的和式。

[单键法向全尺度下界 (1)](../../ward/peak.md)给 $N(t)\ge t^{-4-o(1)}$。由[两次反射 (4)](../../ward/trace.md#横轴的正下密度)，$N(4R)^2\le U(R)N(R)$，从而例如 $U(R)\ge c R^{-9}$。在 (3) 的正谱上分开 $E\le 12\log R/R$ 及其补，后一段的质量至多 $R^{-12}U(0)$。故 $\Delta_+^2U(R)\lesssim R^{-2}\log^2 R\,U(R)$，得 (1) 其余结论。

## 同时消去两份对数

沿用[单键与方圈的权](curl.md#加权上确界)。由单键正下密度有趋于无穷的 $l$ 使 $a_l\ge c_0$。取 $m$ 使 $A_l=a_m/w_l(m)$。则 $m\to\infty$ 且
$$
                    A_m=a_m\ge c_0.
$$
事实上 $w_l(n)\le w_l(m)w_m(n)$，而任一固定有界范围的 $m$ 在 $l\to\infty$ 时不再给正下界。

在[撤去两次旋度](curl.md#撤去两次旋度)的二幂壳估计中，对任意固定大整数 $K$，
$$
 a_m \le C\sum_{|n-m|\le K} 2^{-|n-m|} v_n
                     + C2^{-cK}a_m,                                \tag{4}
$$
其中 $v_n$ 取该壳上 $2^{6n}$ 乘整数流旋度协方差各项绝对值的上确界。第二项用 $B_m\lesssim a_m$，$c=\min(1-\alpha,1-\gamma)>0$。取 $K$ 固定充分大，得某个 $|n-m|\le K$ 有 $v_n\gtrsim a_m$。

沿最大间距坐标作反射 Cauchy，两端方圈的反射平方均在至少 $2^{n-2}$ 的距离。因而在 $n-2$ 步的轴向或横向方圈反射平方乘 $2^{6(n-2)}$ 后至少有一个不小于 $c_1 a_m$。若为横向，再用[交换两轴的反射](curl.md#由轴向读数控制全核)。小两步的横向上界至多为 $C_K a_m$，因为 $B_m\lesssim a_m$。故必有
$$
       |j-m|\le K+4,\qquad
           d_j\ge c_2 a_m .
$$
在 $R=2^j$ 处有 $U(R)+U(R/2)\lesssim_K R^{-4}a_m$，来自[同权的横向上界](curl.md#由轴向读数控制全核)。又 $\Delta_+^2U(R)\le C R^{-2}U(R/2)$，由正谱直接估计。合并 (3)、$D(R)=4\beta_\chi^2Y_1(R)$ 及 $d_j\ge c_2a_m$，得到 $R^4 U(R)\asymp a_m$。这给 (2)。

同一论证适用于[给定纯幂二点列](trigger.md)中满足 $A_{\lfloor\log_2 R\rfloor}\le C_0$ 的部分。在[短平均下界 (1)](trigger.md)中取任意 $p>\alpha$。由 $N$ 不增可以只看二幂距离，而由 $A_{\lfloor\log_2 R\rfloor}\le C_0$ 可以舍去远小于 $R$ 的距离。故有距原步有界的 $l$ 满足 $a_l\ge c_3$，且 $A_l$ 仍有固定上界。用 $l$ 代替 (4) 中的 $m$，尾部只付 $C 2^{-cK}A_l$，仍可吸收，得到距原步有界的一处 (2)。
