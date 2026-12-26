# 全格齐次场的频率比较与正场尺度

**研究推导，待复核。** 三维最近邻 XY，取 $\beta_\chi$ 自由态及它的齐次正场。在全格记
$$
 M=M(h),\quad K_h(x)=\langle Y_0Y_x\rangle_h,\quad
 C_h(x)=\operatorname{Cov}_h(X_0,X_x),\quad
 \chi_h=M/h,\qquad B_h=\sum_x K_h(x)^2 .
$$
正场量中不取零场有序参数。对非零对偶频率 $p\in[-\pi,\pi]^3$ 写
$$
 P_h=\widehat K_h(p)/\chi_h,\qquad V_h=hM(1-P_h),\qquad
 A_h=\frac{1}{V_h}-\frac{1}{hM}=\frac{P_h}{hM(1-P_h)} .
$$
这里 $0\le P_h<1$，严格上界由 $K_h$ 逐点正且可和得出。$V_h$ 即[单频柱比较](../../large-charge/frequency.md)的读数，允许换成任意非零频率。

## 扣除场端的电阻

若 $0<h\le k$，有
$$
 \boxed{\qquad
       A_k\le A_h+4 B_h/M(h)^4 .
       \qquad}                                                     \tag{1}
$$
特别，令 $r=kM(k)/(hM(h))$，$e_h=B_h/(M(h)^2\chi_h)$，则
$$
    P_k\ \le\
      \frac{r[P_h+4 e_h(1-P_h)]}
           {1-P_h+r[P_h+4e_h(1-P_h)]}.
                                                                    \tag{2}
$$
当 $e_h$ 很小时，这把场的变动限制在一条具体的单侧曲线上。

先在等边周期立方体上证，取非零离散频率 $p$ 及单位二范数的对应复指数 $b$。对实部及虚部分别使用[电阻比较 (1)](partner.md#角响应电阻)，误差中的乘积和用 Cauchy 放大到 $|b_i||b_j|$。全体格点都有独立场端，$b$ 是角响应矩阵的特征向量，特征值 $V_h$，故得 (1) 的周期版。

这里给出周期极限所需的细节。[正场一致衰减](../../lee/screen.md#正场统一衰减)的证明只看加权度和距离，故周期盒上的 $K_h$ 有一致指数尾，距离取周期图距离。在固定正场下，周期盒与自由大盒内点的 $M,K_h(x)$ 对每个固定位移有相同极限。事实上，[复场界](../../lee/slit.md#复场的一致有界性)给出右半平面的局部一致有界性。实场充分大时，改变一个邻角对单点条件律的总变差影响为 $O_\beta(h^{-1/2})$，因在两条邻边项间插值，边项的标准差即有此上界。邻点场的合向量与 $h e_1$ 相差至多 $6\beta$，所需的单点集中由圆周密度 $e^{t\cos\theta}$ 在 $t\to\infty$ 的二阶矩 $E|\theta|^2=O(1/t)$ 即得。故此实段上邻点影响行和严格小于一，单点更新的 Dobrushin 比较给唯一性。解析唯一性随即给全部正场的相同极限。因此 $M,\chi_h,B_h$ 与 $\widehat K_h(p)$ 都能取极限，频率可以沿离散频率逼近。由 (1) 解出 $P_k$ 即得 (2)。

## 何时平方项可以忽略

记 $G(x)$ 为全格零场点积，$X_R=\sum_{Q_R}G$。假设有一列 $R\to\infty$、$\eta>0$ 满足
$$
      X_l/X_R\le C(l/R)^{3/2+\eta},\qquad 1\le l\le R .
                                                                    \tag{3}
$$
沿这列取 $h>0$，若 $\chi_h\ge c X_R$，则
$$
               e_h\ \le\ C'\,\frac{X_R/R^3}{M(h)^2}.              \tag{4}
$$
事实上 $2K_h\le G$，$|x|_\infty\asymp l$ 时 $G(x)\lesssim X_l/l^3$，见[原格轴值比较](../../infrared/scale.md)。近距平方和由 (3) 在二进壳求和至多 $C X_R^2/R^3$。远距用一个 $K_h\lesssim X_R/R^3$ 和余下一个 $K_h$ 的全行和即可。

例如在[非零磁场全格距极限](../normalization.md)下，$a_R^2=G(Re_1)$ 的指数为 $-2\Delta$，$1/2<\Delta<3/4$，$X_R\asymp R^3 a_R^2$，故 (3) 对全部 $R$ 成立。取 $h_R=(R^3 X_R)^{-1/2}$。若
$$
                      M(h_R)/a_R\longrightarrow\infty ,
$$
则 $\chi_{h_R}/X_R\to\infty$ 且 $e_{h_R}\to0$。更一般地沿任意正场列，若 $\chi_h\asymp X_R$ 且 $R^3 h M(h)\to\infty$，则 $e_h\to0$。第一种应用不声称 (1) 已经排除了这样的状态方程。

## 终点方差的必要下界

用点表示对 $\log h$ 求导，置 $a_h=\dot M/M$。按[条件配对方差](../../lee/logistic.md#两个角标签偏导)，记
$$
      \varepsilon_h(p)=(1-P_h)(P_h+a_h)-\dot P_h\ge0 .
$$
这里仅使用该文的有限场恒等式和非负性，其有序相的消失结论不适用于本题。对任何一列 $h$ 使 $e_h\to0$，有
$$
  \boxed{\qquad
      \inf_p\big[\varepsilon_h(p)-a_h(1-P_h)^2\big]\ge-o(1),
      \qquad
      \dot P_h\le (1+a_h) P_h(1-P_h)+o(1) .
   \qquad}                                                        \tag{5}
$$
两个式子等价，小量在所有频率上一致。特别，若有一个随场移动的频率满足 $P_h\le1-c$ 且该频率的终点方差趋零，则 $hM'(h)/M(h)\to0$。

为控制差商，先在周期盒的外场中用两枚复参数 $w,z$，改场项为
$$
         h\sum_j(e^w X_j+z f_jY_j),\qquad |f_j|\le1.
$$
在一个固定的复双圆盘 $|w|,|z|\le c$ 中，正负荷的两个源变量 $h(e^w\mp\mathrm i z f_j)$ 实部均严格正。[右半平面导数界](../../lee/slit.md#复场的一致有界性)给两种单点量 $\langle e^{\pm \mathrm i\theta_0}\rangle$ 实部非负。它们在中心都为 $M(h)$，对通过中心的复直线用 Schwarz 引理，故在半径减半的盘中绝对值一致为 $O(M(h))$。在 $z=0$ 取一次 $z$ 导数，得到
$$
     h\left|\sum_j K_{he^w}(j) f_j\right|\lesssim M(h)
                         \qquad(|w|\le c/4).
$$
又 $M(he^w)$ 的模在缩小的盘内至少 $M(h)/2$。用 $f_j=e^{\mathrm i p\cdot j}$ 得 $P_{he^w}$ 在此盘内解析且一致有界。上述周期极限和正规族将二阶导数界传给全格。对 $M(he^w)/M(h)$ 同理。

在 (2) 中取 $k=h e^t$，$0<t<c/10$。有 $r=1+t(1+a_h)+O(t^2)$。对 $e_h\le1$ 直接展开，得
$$
        \dot P_h\le(1+a_h)P_h(1-P_h)+O(t+e_h/t).
$$
取 $t=\sqrt{e_h}$ 即证 (5)，零频率用 $P_h(0)=1$。这一步没有将积分中出现的 $\partial C$ 换成有固定符号的量。

当前尚缺正场横向核的强抑制。例如[标准柱的单频必要条件 (1)](../../large-charge/frequency.md#单点估计)在 $h=\sqrt{\mathcal T_R}/R^2$ 处给 $R^3 V_h(e_1/R)\gtrsim\mathcal T_R$。式 (1) 比较两个场值时给较强场的 $A$ 上界，因而给其 $V$ 下界。要据此压低真实柱，仍需控制增强途中[电阻微分式 (4)](partner.md#保留平方的微分式)的平方积分或另证同一频率的上界。
