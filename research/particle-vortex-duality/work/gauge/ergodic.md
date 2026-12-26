# 无需正质量隙的联合遍历与聚簇

**研究推导，待复核。** 沿用[全轴联合唯一性](unique.md)。所有压强可微点和任一折点的两份单侧真空均记为 $\mathbb P$；也允许经[端值判据](unique.md#两份单侧律与折点)识别出的同一份律。取平移作用 $\tau_x$，$\mathcal I$ 为全平移不变事件的 $\sigma$ 代数，$\mathcal F_T$ 为由整个热场生成的 $\sigma$ 代数。

## 结论

在这些联合律中，$(T,Y)$ 对全空间平移遍历，并且对任意 $A,B\in L^2(\mathbb P)$，
$$
   \boxed{\qquad
        \lim_{|x|\to\infty}\mathbb E[\overline A\,\tau_x B]
                          =\overline{\mathbb E A}\,\mathbb E B .
         \qquad}                                                   \tag{1}
$$
尤其在由全部联合局部场生成的任一时间反射空间中，零能量子空间只含真空。此处没有得到指数率或正谱隙。

## 热场的遍历性

设 $b$ 为目标质量，$Q_R$ 为边长 $R$ 的立方盒。按[热源压强上界](thermal.md#结论)，
$$
  \log\mathbb E\exp[s T(\mathbf1_{Q_R})]
                 \le |Q_R|[P(b-2es)-P(b)] .
$$
对单侧律由连续性得到同一个界。故 $T(\mathbf1_{Q_R})/|Q_R|$ 落在
$[-2eP'_+(b),-2eP'_-(b)]$ 的任一固定扩大以外的概率随体积指数小。另一方面它在 $L^2$ 中趋于
$$
                  Z=\mathbb E[T(\mathbf1_{Q_1})\mid\mathcal I] .
$$
确实对热场的单位盒读数作平移平均，按平移的均值遍历定理得到 $Z$。所读测试与 $|Q_R|^{-1}\mathbf1_{Q_R}$ 仅差体积 $O(R^2)$ 的边带，每个单位盒有共同二阶矩界，误差在 $L^2$ 为 $O(R^{-1})$。均值遍历也可直接用联合平移谱：立方平均的 Fourier 乘子有界，除零频率外逐点趋零。平移的强连续性先由[局部指数矩和积分范数逼近](thermal.md#从压强到全部紧支窗)在柱函数上得到，再用稠密性。

因 $Z$ 几乎处处在上述闭区间内，而 $\mathbb E Z$ 等于某一端值，$Z$ 为常数。用相同的边带比较，任意紧支有界窗 $f$ 都有
$$
       \mathbb E[T(f)\mid\mathcal I]=\mathbb E T(f).
\tag{2}
$$

还需对热场函数成立。对非负窗 $f_1,\ldots,f_k$ 及另一组非负窗 $g_1,\ldots,g_m$，写 $U_i=T(f_i),V_j=T(g_j)$。若 $A=F(U), B=G(V)$ 有界实且各坐标 Lipschitz 常数分别为 $C_i,D_j$，则
$$
           |\operatorname{Cov}(A,B)|
                 \le\sum_{i,j}C_i D_j\,\operatorname{Cov}(U_i,V_j).
\tag{3}
$$
因为 $\sum C_i U_i\pm A$、$\sum D_j V_j\pm B$ 都随站点模长不减，按[径向 FKG](limit.md#热场的全律)把同号及异号各两式相加即可。先在有限格证明，再按共同矩界取极限，符号窗可拆正负部。对 $A$ 和 $\tau_x A$ 用 (3) 并取空间平均，右端由 (2) 趋零，左端控制 $\mathbb E[A\mid\mathcal I]$ 的方差。由有界 Lipschitz 柱函数稠密性，得
$$
             \mathcal I\ \text{与}\ \mathcal F_T\ \text{独立}.
\tag{4}
$$
本节只用了热场空间均值投影恒定。若另有候选律在折点内值而能独立给出这一条件，本节仍适用。

## 用一个平移不变权重比较两份磁通

固定有界紧支 $f\ge0$、实平方可和 $h$，置
$$
    A=\exp[-T(f)+Y(h)],\qquad
    W=\mathbb E[A\mid\mathcal I]/\mathbb E A,\qquad
                         d\mathbb Q=W\,d\mathbb P .
$$
$A$ 的任意有限阶矩存在，$W\ge0,\ \mathbb E W=1$ 且平移不变。由 (4)，$\mathbb Q$ 的热场边缘与 $\mathbb P$ 的相同，对每份共同的有界紧支质量改权 $v$ 均有
$$
     \mathcal L_v\mathbb Q=W\,\mathcal L_v\mathbb P,\qquad
        \mathbb E_{\mathcal L_v\mathbb P} W^2=\mathbb E_{\mathbb P}W^2 .
\tag{5}
$$
此处密度的二阶常数与 $v$ 的幅度及支撑大小均无关。

以 $\mathbb Q$ 为下标一、$\mathbb P$ 为下标零，在共同改权后的两副本中，[两个正核](pair.md#两个核)依然成立。具体地先在第一份上乘某个平移的 $A$。负热源升高第一份的质量表，仍适用 (1) 所需的质量序。实指数 $e^{Y_1(h)}$ 则分成
$$
                  e^{S(h)/2}e^{D(h)/2},\qquad
            S=Y_1+Y_0,\quad D=Y_1-Y_0 ,
$$
可分别并入正核两端的函数，取相同实乘数即可。平移只改测试。对非负平移平均及正归一常数仍成立。最后令平均盒趋于无穷，由均值遍历得 $A$ 的归一平移平均在 $L^2$ 中趋于 $W$。对固定 $v$，核内其它因子连同局部质量密度有二阶矩，故可带过极限。若 $\mathbb P$ 是单侧律，可先按周期律取极限得到对每份固定平移的正性。

对任意实 $k$，记
$$
                  Z_{\mathbb P}(v,k)=
                         \mathbb E_{\mathcal L_v\mathbb P} e^{iY(k)}
$$
及相同定义的 $Z_{\mathbb Q}$。$\mathbb Q$ 未必在磁通反号下不变。用第二核的常函数为零向量，仍有
$$
   \mathbb E_{\mathcal L_v\mathbb Q}[T(u)e^{iY(k)}]\,Z_{\mathbb P}(v,k)
       = Z_{\mathbb Q}(v,k)\,
          \mathbb E_{\mathcal L_v\mathbb P}[T(u)e^{iY(k)}]
$$
对任意 $u\ge0$ 成立。确实原零号副本出现的是 $e^{-iY(k)}$，只有它需要反号对称。由 (5) 两份热均值相同，所以直接对**商**求方向导数，
$$
       Z_{\mathbb Q}(v,k)=c(k)\,Z_{\mathbb P}(v,k),
       \qquad c(k)=Z_{\mathbb Q}(0,k)/Z_{\mathbb P}(0,k).
\tag{6}
$$
分母始终至少为 $e^{-\|P_T k\|_2^2/2}$，无须假定分子非零或对它取对数。由于两份基线均平移不变，$c(\tau_x k)=c(k)$。将 (6) 用于 $v-2e u$ 并乘回共同热场因子，还得到
$$
   \mathbb E_{\mathcal L_v\mathbb Q}e^{T(u)+iY(k)}
       =c(k)\mathbb E_{\mathcal L_v\mathbb P}e^{T(u)+iY(k)}
\tag{7}
$$
对任意实有界紧支 $u$ 成立。

## 由有隙真空排除这个权重

取 $v_R=-b\mathbf1_{Q_R}$，把盒内质量改到零。若 $\mathbb P$ 是可微点周期律，[联合回归](return.md#结论)给
$\mathcal L_{v_R}\mathbb P\to\mathbb P_0$。若是单侧律，它可由[从某个基线的耗尽](unique.md#两份单侧律与折点)取得，故[两域夹逼](unique.md#同时改回一份唯一的有隙真空)同样给这一回归。特别在 $b=0$ 时无需改变质量。

由 (5)、Cauchy–Schwarz 与回归中的局部指数界，$\mathcal L_{v_R}\mathbb Q$ 有共同指数矩及联合聚点。每一聚点 $\mathbb Q_*$ 都满足
$$
          |\mathbb E_{\mathbb Q_*} F|
             \le\|W\|_{L^2(\mathbb P)}
                              \|F\|_{L^2(\mathbb P_0)}
$$
对任意有界连续柱函数成立，故 $\mathbb Q_*$ 关于 $\mathbb P_0$ 绝对连续且有平方可积密度。由 (7) 它的全部联合源等于 $\mathbb P_0$ 的相应源乘 $c(k)$，从而平移不变。$\mathbb P_0$ 的[联合反射谱隙](../diagonal/response.md#结论)给聚簇和遍历性，所以任何平移不变的绝对连续概率都等于 $\mathbb P_0$。于是 (6) 的极限迫使 $c(k)=1$，因为 $\mathbb P_0$ 的实特征函数严格正。回到 (7) 的 $v=0$，得 $\mathbb Q=\mathbb P$，也即 $W=1$。

因此全部 $e^{-T(f)+Y(h)}$（$f\ge0$）在 $\mathcal I$ 上的投影均为常数。这些读数的线性包在 $L^2(\mathbb P)$ 稠密：对正交的平方可积变量作带权 Laplace 变换，按局部指数矩和次高斯界得到有限组测试上的整函数，在非负热窗系数及任意实磁通系数上为零。逐变量唯一性给任意联合特征函数上的正交性，再用柱函数稠密性。故联合律遍历。

## 遍历性给任意方向的混合

取任意两个中心化平方可积变量。平移酉表示的矩阵元为
$$
          \langle A,\tau_x B\rangle
                        =\int e^{ip\cdot x}\,d\nu_{AB}(p)
$$
其中 $\nu_{AB}$ 为有限复测度，遍历性排除零点原子。因联合律全旋转协变，旋转在普通平方可积空间强连续。对柱函数用测试连续性，再按稠密性即得。故
$\langle A,\tau_{Rx} B\rangle$ 与原值之差在 $R$ 靠近恒等时一致小于任意给定误差，界与 $x$ 无关。取支在此邻域的光滑旋转概率平均。对固定 $p\ne0$，
$$
             \int_{SO(3)}e^{ip\cdot R x}\,\omega(R)\,dR\to0 .
$$
事实上对任一给定单位方向，旋转后的方向在球面有光滑密度，向 $p$ 的投影有可积密度，用 Riemann–Lebesgue 即可。若方向也变化，可先取方向收敛子列，平移旋转群上的 $\omega$ 只产生趋零的 $L^1$ 差。因此对 $\nu_{AB}$ 支配收敛给 (1)。

在反射空间对严格正时间的柱函数使用 (1)，时间平移的弱极限正是真空投影。由正自伴半群的谱定理，零能量投影就是这一投影。该结论允许正能谱下确界为零。
