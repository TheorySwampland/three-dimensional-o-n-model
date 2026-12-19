# 一阶信息差的高斯检验

[同尺度判据](scale.md) 的条件 (T) 比固定磁窗可从含噪数据重构更强。下面在一个连续参数的高斯族中直接求出其正反结果。无需使用该判据所列的非负变量先验比例界，高斯场一般也没有那样的逐事件一致上界。

取三维中心高斯标量场，协方差
$$
C=(-\nabla^2)^{-\alpha},\qquad \tfrac34<\alpha\le1,
\qquad \Delta=\tfrac32-\alpha .
$$
核为 $c_\alpha |x-y|^{-2\Delta}$，$c_\alpha>0$。在单位球 $B$ 观察 $Y=\Phi+\epsilon \omega W$，$\omega$ 为闭球上光滑且有正下界的固定函数，$W$ 为独立白噪声。仍用 [scale](scale.md) 式 (1) 的信号导数及得分 $S_B^u,\widehat S_B^u$，$u$ 是支在半球内的固定光滑速度。设 $T_B^u=\widehat S_B^u-S_B^u$。

* $\alpha=1$ 时，对每个这样的速度有 $\|T_B^u\|_2\le C e^{-c/\epsilon}$，$0<\epsilon\le1$。因此自由标量同时通过 (T) 与正权版本 (P)。
* $\tfrac34<\alpha<1$ 时，存在固定的速度、球内外各一个固定光滑探针，使 $\liminf_{\epsilon\downarrow0}\|T_B^u\|_2>0$。这一障碍已见于一个二次高斯读数，不依赖高阶隐藏事件。

对有限个独立颜色，正向结论逐颜色相加，反向结论取任一分量即可。

## 两块协方差

对于任意球外紧支光滑 $g$，将 $\Phi(g)$ 投影到球内观测的闭线性包。写
$$
U_g=\Phi(g)-Y(k_g),\qquad
w_g=C(g-k_g),\qquad
w_g|_B=\epsilon^2\omega^2 k_g .
\tag{1}
$$
$k_g$ 为球内 $L^2$ 函数，在球外延零。最后一式是正交条件，算子 $C_B+\epsilon^2\omega^2$ 严格正且有界可逆，$C_B$ 为球内压缩。球内数据与球外真实记录生成的高斯线性空间正交分解成球内数据空间 $\mathcal Y$ 和 $U_g$ 生成的空间 $\mathcal U$。加入球外报告至多另加独立白噪声。按协方差的傅里叶归一化，
$$
\|U_g\|_2^2
=\|g-k_g\|_{\dot H^{-\alpha}}^2+
 \epsilon^2\|\omega k_g\|_{L^2(B)}^2,\qquad
\|w_g\|_{\dot H^\alpha}=\|g-k_g\|_{\dot H^{-\alpha}} .
\tag{2}
$$

在这两个空间中计算线性读数协方差的一阶变化 $\dot C$。记 $\mathcal L_u=u\cdot\nabla+(\Delta/3)\operatorname{div}u$。始终只变信号、固定白噪声及投影核 $k_g$。对于球内测试 $f$，
$$
\begin{aligned}
\dot C(Y(f),U_g)
 &=\int_B f\,\mathcal L_u w_g-\int_B k_g\,\mathcal L_u(C f),\\
\dot C(U_g,U_j)
 &=-\int_B k_g\,\mathcal L_u w_j-\int_B k_j\,\mathcal L_u w_g .
\end{aligned}
\tag{3}
$$
这里 $C f$ 也使用零延拓。球内与球内的块是核
$$
(u(x)-u(y))\cdot\nabla C(x-y)+
\tfrac\Delta3(\operatorname{div}u(x)+\operatorname{div}u(y)) C(x-y).
$$
其绝对值至多 $C_u|x-y|^{-2\Delta}$，因 $4\Delta<3$ 而平方可积。又 $\|f\|_{L^2(B)}\le C\epsilon^{-1}\|Y(f)\|_2$，故这一块在 $\mathcal Y$ 上是 Hilbert–Schmidt 的。

下面说明对于固定 $\epsilon>0$，式 (3) 的两块同样是 Hilbert–Schmidt 的。只需在 $u$ 支撑稍大的紧集 $K\Subset B$ 中证明
$$
\sup_{x\in K}\big(|\partial^j w_g(x)|+|\partial^j k_g(x)|\big)
\le C_{j,K,\epsilon}\|U_g\|_2,\qquad 0\le j\le1.
\tag{4}
$$
这是因为 (4) 的每个点值是 $\mathcal U$ 的有界线性泛函，在任意正交基上由 Parseval 求平方和，再对 $K$ 积分便得相应的 $L^2(K)$ 值算子是 Hilbert–Schmidt。第二项可以把 $\mathcal L_u$ 移给 $k_g$，再用 $C_B$ 的 $L^2$ 有界性。式 (3) 均是这些算子与有界映射的复合。

为证明 (4)，由 (2) 以及局部 $L^2$ 到 $\dot H^{-\alpha}$ 的有界性，$\|g\|_{\dot H^{-\alpha}}\le C_\epsilon\|U_g\|_2$。$C g$ 在 $K$ 内的各阶点值由此控制。确实，对应核去掉 $K$ 至球壁以内的奇点后位于 $\dot H^\alpha$，无穷远按二倍环细分，半径 $R$ 上的 $j$ 阶项成本为 $O(R^{\alpha-3/2-j})$。由 $w_g=Cg-Ck_g$，球内正则性可以迭代。对靠近 $K$ 的 $k_g$ 部分，乘子 $|\xi|^{-2\alpha}$ 在高频提高 $2\alpha$ 阶 Sobolev 正则性，低频对紧支 $L^2$ 输入给光滑函数，因为 $2\alpha<3$。远离 $K$ 的部分直接对核求导。由 (1) 每次把改善后的局部正则性传回 $k_g$，取有限个嵌套紧集后用 Sobolev 嵌入得到 (4)。

高斯得分的范数可直接核对。对观测高斯线性空间任一有限正交归一基 $Z_i$，一阶得分为
$$
\tfrac12\sum_{i,j}\dot C(Z_i,Z_j)(Z_i Z_j-\delta_{ij}).
$$
由 Wick 配对其平方范数正好是对应协方差变化矩阵平方和的一半。有限坐标向闭线性包逼近得 $L^2$ 极限，在平滑柱测试上就是所需导数。条件到 $\mathcal Y$ 时只留下内内块，所以
$$
\|T_B^u\|_2^2=
 \|\dot C_{\mathcal Y,\mathcal U}\|_{\rm HS}^2+
 \tfrac12\|\dot C_{\mathcal U,\mathcal U}\|_{\rm HS}^2 .
\tag{5}
$$
特别地，内内块本身即使很大，也不出现在 (5)。

## 局部自由场

当 $\alpha=1$，(1) 在 $B$ 内给出
$$
(-\nabla^2+\epsilon^{-2}\omega^{-2})w_g=0 .
$$
对紧支截断 $\eta$ 乘以 $\eta^2 w_g$ 分部积分，得
$$
\int |\nabla(\eta w_g)|^2+
\epsilon^{-2}\int\omega^{-2}|\eta w_g|^2
=\int |\nabla\eta|^2 |w_g|^2 .
$$
于是在相隔 $L\epsilon$ 的两层上，内层 $L^2$ 范数至多是外层的 $C/L$ 倍。$L$ 取固定充分大，在 $K$ 至球壁之间可重复 $c/\epsilon$ 次。由 (2) 和局部 Sobolev 界起步，得到 $K$ 稍大邻域中 $C e^{-c/\epsilon}\|U_g\|_2$ 的上界。将半径 $\epsilon$ 小球缩到单位球，方程系数有统一的固定阶光滑界。内点椭圆估计或逐次差分配合上式给 (4) 中的点值，额外成本仅为 $\epsilon^{-1}$ 的固定幂。由 (1) 还原 $k_g$ 亦然。因此 (4) 的常数可取 $C e^{-c'/\epsilon}$。式 (3)–(5) 给出所称指数界。

## 分数阶广义自由场

取非零非负的径向光滑 $g$，支在球外一个固定环带。由 (2) 的最小化表述，$k_g$ 在 $\dot H^{-\alpha}$ 中趋向 $g$ 到球内测试闭包的正交投影 $k_0$。事实上 (2) 的最小值由每个固定球内光滑候选给出上极限，取下确界后用正交投影的勾股等式即得。记 $w=C(g-k_0)$。则 $w=0$ 于球内，球外满足 $(-\nabla^2)^\alpha w=g$。

有 $w\ge0$ 且 $w$ 不恒为零。为检验正性，在 $\dot H^\alpha$ 中取负部 $w_-=\max(0,-w)$。因 $0<\alpha<1$，对应二次型为
$$
c\iint\frac{|f(x)-f(y)|^2}{|x-y|^{3+2\alpha}}\,dx\,dy,
\qquad c>0,
$$
此式由平移差的 Plancherel 公式及旋转伸缩即得。负部仍属该空间，且在球内为零，所以与 $k_0$ 配对为零。上式极化给
$$
0\le\langle g,w_-\rangle
=\langle(-\nabla^2)^\alpha w,w_-\rangle
\le -\|w_-\|_{\dot H^\alpha}^2 .
$$
若 $w$ 恒零则球外 $g$ 为零，矛盾。由同一二次型对球内测试的极化，
$$
k_0(x)=c'\int_{B^c}\frac{w(y)}{|x-y|^{3+2\alpha}}\,dy>0
\qquad (x\in B)
$$
且该函数在球内光滑。径向性给 $\nabla k_0(0)=0$。

取 $f\ge0$ 非零，支在球内正第一轴附近一个避开原点的小球。于是 $\partial_1 C f(0)>0$。由于 $w_g\to w$ 于 $\dot H^\alpha$，式 (3) 第一项趋零，第二项给
$$
\lim_{\epsilon\downarrow0}\dot C(Y(f),U_g)
=-\int_B u\cdot
\left[(1-\tfrac\Delta3)k_0\nabla C f-
      \tfrac\Delta3(C f)\nabla k_0\right].
$$
方括号在原点第一分量为正，取沿第一轴的非负小窗速度即可使极限非零。$\|Y(f)\|_2$ 和 $\|U_g\|_2$ 一致有界，故由 (5) 得到严格正下极限。

这个检验把两个机制区分开。局部 Laplace 算子的球内后验残差满足带大质量的齐次方程，外部影响指数小。分数阶算子的球外源即便在高精度极限，仍在整个球内留下非零预测权。后者不是三维最近邻 $O(N)$ 的反例，它只说明不能省去针对局域性的输入。
