# 用分离的辅助窗去掉纯接触限制

**研究推导，待复核。** 在[异常桥估计](spike.md)中保留 (1)，去掉无纯接触磁子列的条件。因此对任意固定有限 $N\ge3$，在该文的三维最近邻、偶周期磁化率端点 $\beta_*$、该温度偶周期热力学极限、W、可积二荷纪录及
$$
             \sqrt\tau\,(1+\log(1/\tau))\,g_R/b_R=O(1)
                                                                    \tag{1}
$$
下，[强场余图端点对密度](spike.md#恢复端点密度)对自身端点边缘之积紧。此处 $\tau^2$ 是单位方差主磁窗的四阶亏损。用一份已经有[逐点二访](../continuation/scales/border.md#结论)的窗代替辅助源。真场和生成旧桥的主窗都不改，只有判别式里的附加零向量使用新窗。关键是行集合的体积估计仍然有效。

## 三根空轴中的两臂亏损

以下取 $N\ge4$，沿用[异常桥的记号](spike.md#设定) $U,g,b,t,L,\pi,a_i,G_t$，其中 $t^2\tau\le L$。固定空平面 $z_i$。取 $0\le f\le U$，写
$$
  D_t^f(i,j)=\tfrac12\langle z_i z_j \bar z_f^2\rangle_t,\qquad
  S_t^f(i,j)=G_t(i,f)G_t(j,f)-D_t^f(i,j).
$$
则 $S_t^f$ 半正定，逐项非负，并有
$$
 \boxed{\quad
    S_t^f(h,h)\le S_t^U(h,h)\le S_0^U(h,h)
                          \le 51\tau G_0(h,h)\qquad(h\ge0).
       \quad}                                                       \tag{2}
$$
首两种符号由[平面荷的一访矩阵](../traceaxis/active.md#一访的矩阵)及[同号比较](subwindow.md#同窗余场下的子窗亏损)得到，给定实磁源在相应平面外。交换两对窗，$S_t^f(h,h)=S_t^h(f,f)$，再用逐项非负给 (2) 第一式。设 $C_t$ 是纵向磁协方差。由整体旋转及两条腿接到场源的展开，
$$
                 t^2 S_t^U=G_t-C_t .
$$
具体地纵向磁均值为 $tG_t(i,U)$，纵向二点减去横向二点等于 $t^2D_t^U(i,j)$。故中间一步由[横纵差 (3)](../harmonic/strong.md#一张有限图上的比较)成立，最后一步是同页 (1)。

对每个 $\delta>0$，有
$$
       \sum_{S_t^f(i,j)>\delta g}\pi_i\pi_j K_t(i,j)=o_L(b^2).
                                                                    \tag{3}
$$
这里 $K_t$ 为同一第四轴磁场下的空平面二荷二点。为应用[异常行的体积及求和](../onset/exception.md#异常行的体积)，固定 $i$，取异常行中的任一集合 $T$。由 $S_t^f(i,i)\le G_t(i,U)^2\le a_i^2$，Gram 的 Cauchy 及 (2)，
$$
  \delta^2 \pi(T)^2
       \lesssim g^{-1}\sum_{j,k\in T}\pi_j\pi_k S_t^f(j,k)
       \lesssim \tau\sum_{j,k\in T}\pi_j\pi_k G_0(j,k)/g .
$$
若 $T$ 在距离 $r$ 档内，这给 $\pi(T)\lesssim_\delta\tau X_{Cr}/(R^3 g)$。若 $T$ 为全行，取 $2<p<3/\rho$，由[普通核内界](../continuation/space/read.md) $G_0(j,k)/g\lesssim (R/(1\vee|j-k|))^\rho$ 于格盒内，逐行 Hölder 得 $\pi(T)\lesssim_\delta\tau^p$。因此总异常点对质量为 $o(\tau^2)$。这两项正是所引求和使用的条件，零场系数及场本身仍取 $U$，故 (3) 成立。这里没有把 $S_t^f(i,j)$ 和 $S_0^U(i,j)$ 作逐项比较。

## 有空带的窗

将 $D$ 覆盖成固定有限个小盒 $I$，每个可在 $D$ 内找到一枚非负光滑非零体窗 $f$，在一个坐标方向与 $I$ 有固定正间隙，仍按格点磁单位取样。由主窗的正下界，乘上足够小的固定正常数可使 $f\le U$，其零场方差有固定正底。按[逐对真桥时间 (2)](../continuation/scales/border.md#结论)，在 $I$ 内有
$$
   l^f_0(i,j)=\int T_i T_j\,d\mu^0_{ff}
         \lesssim b^2 (R/r)^\rho [1+\log(R/r)]^a,\qquad
     r=R\wedge(1\vee|i-j|_\infty).
$$
这里 $a$ 固定，单实色及端窗单位只改常数。故 $\|\mathbf1_{I^2}l^f_0\|_2\lesssim b^2$。同样 $B_t^f(j\mid i)=\int T_i\,d\mu^t_{jf}$，由[近腿和磁窗](../duplicate/trace.md#主窗上的应用)及 $f\le U$ 有 $\|B^f_0\|_2\lesssim\sqrt g\,b$。

取[异常桥 (6)–(7)](spike.md#零场与异常桥)的集合 $A$。将端窗改为 $f$ 后，$R_t>4$ 部分的质量及各矩仍可用 $U$ 放大，因为这里只在保留磁场的桥上作非负积分。同一证明给
$$
   \|\mathbf1_{(I\cap A)^2}l^f_t\|_2\lesssim_{\epsilon,L} b^2,\qquad
   \|\mathbf1_{(I\cap A)^2}B^f_t\|_2\lesssim_{\epsilon,L}\sqrt g\, b .
                                                                    \tag{4}
$$
这里已用 (1)。另有 $G_t(i,f)\gtrsim_I\sqrt g$，允许再从 $A$ 舍去 $\pi$ 质量 $o(1)$ 的点。确实在零场，$G_0(i,f)/\sqrt g$ 在 $I$ 上有正底，由[分离磁核](../tensor/apply.md#结论)收敛至严格正 Yukawa 混合。按[横向磁核的平方收敛](../harmonic/strong.md)，改成 $G_t$ 的差在 $L^2(\pi)$ 趋零。

选 $\delta$ 充分小。在 $(I\cap A)^2$ 中除了 (3) 的点对，$D_t^f(i,j)\gtrsim_I g$。在[平移单腿 (1)](../duplicate/shift.md#只平移两处各一根腿)中选择这个 $f$，$c_i=c_j=b/\sqrt g$，只留左边含 $D_t^f$ 的项。由 (4) 和 $\|G_t/g\|_2\lesssim1$ 得
$$
              \sum_{i,j\in I\cap A}\pi_i\pi_j K_t(i,j)
                                 \lesssim_{\epsilon,L} b^2 .
$$
已将 (3) 放回。对固定有限个 $I$ 取删点集合的并，损失的总质量仍可任意小。$K_t$ 是真实空平面二荷的 Gram 矩阵，故各盒之间的和由 Cauchy 控制。这给出[异常桥 (8)](spike.md#恢复端点密度)，余下去掉时间标记的论证不使用无纯接触，遂得所述结论。

若只求此密度结论，在 (4) 中也可以只估 $l_t^f$ 的平方和。对 $B_t^f$ 在[优化后的平移式 (1)](../duplicate/trace.md#平移量可随点对选取)中只需其与转置的乘积，逐项以 $B_t^U$ 放大，再按该文 (7) 控制，无须 (1)。因此剩下的尺度条件只出现在异常桥对二访的贡献中。
