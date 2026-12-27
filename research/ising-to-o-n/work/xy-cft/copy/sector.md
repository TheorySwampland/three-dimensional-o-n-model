# 变化不动场的球谱只可能增加整份物理特征标

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的任意[伸缩不动磁聚点](../surplus/rigid.md)列 $P_i\to P$。不要求 W、单一磁场律或相同维数。以 $\mathcal H_i\subset\mathcal K_i$ 分别表示磁空间和[完整物理真空生成空间](../cofinal/intrinsic.md)，$P$ 处去掉下标。以 $D_i$ 表磁空间的径向能量。固定外层自由超滤 $\mathscr U$，按[跨聚点的物理向量 (1)](../cofinal/family.md#一个共同的嵌入)作包含
$$
                  \mathcal K\subset\prod_{\mathscr U}\mathcal K_i .
$$
它把 $\mathcal H$ 中的固定磁准备送至各 $\mathcal H_i$ 的相应准备，保持空间时间平移及每个固定物理圆盘的模群。所用标量单位按方差，相同结论可连续换归一。

## 结论

写 $\mathcal G_i,\mathcal G$ 为各场的[紧交换群](../comparison/symmetry.md#平行平移自动对易)。它是整套有界物理矩形代数的保真空对称中属于极大交换面乘子代数的部分，共同不动空间为磁空间。对任何 $g_i\in\mathcal G_i$，超积酉 $[g_i]$ 约化 $\mathcal K$，其限制属于 $\mathcal G$。记全部这种限制的强星闭包为 $\mathcal G_*\subset\mathcal G$。则
$$
 \boxed{\begin{aligned}
   \mathcal H_*&:=
        \overline{\bigcup_{L<\infty}
                    \prod_{\mathscr U} E_{D_i}([0,L])\mathcal H_i}\\
       &=\mathcal K\cap\prod_{\mathscr U}\mathcal H_i
         =\mathcal K^{\mathcal G_*}\\
       &=\mathcal H\ \oplus\,
          \bigoplus_{\chi\ne1,\ \chi|_{\mathcal G_*}=1}
                                      \mathcal K_\chi .
 \end{aligned}}                                                    \tag{1}
$$
$\mathcal K_\chi$ 为 $\mathcal G$ 的特征标空间。等式按平面反射图和球图的酉识别读取。此处无额外的外部超积重数。特别有如下各项。

* 球面能量在左边给正自伴能量 $D_*$，在 $\mathcal H$ 上正是 $D$。在任一出现的 $\mathcal K_\chi$ 上，由 $P$ 本身的物理时间和单位盘模群唯一确定，与该特征标通过何列何超滤出现无关。
* 在任一有界带中，按重数取列的全部有限谱点极限，正是 $D_*$ 的相应能级。带端须避开 $D_*$ 的谱，或者在外侧另留一份缓冲。所有多余能级只能来自 (1) 最后一行列出的**完整**特征标空间。
* 若 $\mathcal K=\mathcal H$，或 $\mathcal G_*=\mathcal G$，全部有界带远离带端时无谱损失。反之若有损失，必有非平凡物理特征标在极限中成为不动，且这部分来自整面稀有记录。没有证明此事在 XY 中确实发生。

## 局部制备进入极限物理空间

记 $H_i$ 为物理时间能量。对支在某一共同有界时零框的物理收缩 $X_i$，以及连续紧支能量函数 $f$，有
$$
                 [f(H_i)X_i\Omega_i]\in\mathcal K .                \tag{2}
$$
这是[两层能量截断 (2)](../cofinal/family.md#一个共同的嵌入)的用法。逐 $i$ 用固定略大框的原格收缩在真空上实现 $X_i$。先对局域酉及伴随作[有余量的双向实现](../pulserow/convex.md#外部的补全)，收缩可用实虚部各写成两酉的线性组合，固定倍数即可。取乘积超滤后同一原格支撑框和同一 $f$ 适用。特别 (2) 对某一共同磁双锥内的收缩成立，可用[磁酉强实现](../fixed/entire.md#估计与结论)直接取内层代表，或在圆盘上先作[磁提升](../pulserow/join.md#连通开集)。

对 $v_i\in E_{D_i}([0,L])$ 的单位向量，由[有界双锥统一制备 (1)](prepare.md#结论)，任意精度 $\epsilon$ 只须同一半径 $R(\epsilon,L)$ 的 $X_i\Omega_i$。又 $\langle v_i,H_i v_i\rangle\le 2L$，故可先在 $v_i$ 上插入 $0\le f\le1$，取 $f=1$ 于 $[0,2L/\epsilon^2+1]$。用 (2) 后差至多 $2\epsilon$。放开精度，得到
$$
                 \mathcal H_*\subset
                    \mathcal K\cap\prod_{\mathscr U}\mathcal H_i . \tag{3}
$$
此处整个物理空间的定义只收局域制备。不能以 $H_i$ 一致有界为唯一理由放入 $\mathcal K$。

## 两个物理酉判定径向紧性

令 $\Delta_i^{\rm ball}$ 为物理单位圆盘的真空模算子，
$$
       e^{itB_i}=(\Delta_i^{\rm ball})^{-it/(2\pi)} .
$$
由[磁提升和真空条件期望](../pulserow/join.md#连通开集)及[不动场两网相同](../fixed/equal.md)，$\mathcal H_i$ 约化该群，限制为磁单位双锥的模群。用[双锥到楔](../coboundary/radial.md#单位双锥到楔)或[磁盘生成元](../fixed/cayley.md#径向坐标中的实时间生成元)，在磁空间上
$$
                  B_i=(H_i-C_i)/2,\quad
                  D_i=H_i-B_i,\quad C_i=\mathcal I_i H_i\mathcal I_i
                                                                  \tag{4}
$$
先在径向有限带上成立。由[两种正时间的局部群律](effect.md#图内的两个正时间)，小 $t$ 时 $e^{itD_i}$ 是 $e^{isH_i},e^{iuB_i}$ 的同一份有限词 $W_t$，各参数连续依赖 $t$。为清楚起见，$iH_i,iB_i$ 及其交换子仍张满同一三维矩阵代数。取三段 $e^{isH_i}e^{iuB_i}e^{ivH_i}$，在 $s=v=0$、非零充分小的 $u$ 处微分满秩，右乘这个基点的逆得恒等元附近的连续群坐标。在其中代入 $\exp(itD_i)$ 即可。所有计算都先在小参数 Taylor 级数上成立，故 $W_0$ 逐层恒等，且不依赖场。

对 $[v_i]\in\mathcal K\cap\prod_{\mathscr U}\mathcal H_i$，取任意 $t_i\to_{\mathscr U}0$。由[物理时间及模图双核心 (3)、(5)](../cofinal/family.md#两个图核心)，每一因子都可在 $\mathcal K$ 上传递，故
$$
                      \lim_{\mathscr U}
                          \|(e^{it_iD_i}-1)v_i\|=0 .                \tag{5}
$$
此即径向能量尾紧。若不然，可在超滤意义下取 $L_i\to\infty$ 使 $D_i\ge L_i$ 的平方质量一致离零。取 $t_i$ 在 $[0,2/L_i]$ 平均，$2(1-\cos(t_iE))$ 的均值在 $E\ge L_i$ 至少为一，选一枚实际参数即违背 (5)。这证明 (3) 的反向。

固定小 $t$，同一传递给出 $e^{itD_*}=W_t(H,B)$ 在 $\mathcal H_*$ 上的精确实现。由 (5) 它强连续，非负谱及原有磁带作用由逐层函数演算或有限带逼近取得。没有在完整 $\mathcal K$ 的其它部分断言 (4) 或同一共形群律。

## 紧交换群的极限

每个 $g_i$ 保持全体时零开片代数和真空，故与各物理半面模群对易。由[用轴楔模群恢复时间](../cofinal/intrinsic.md#从时间零恢复物理演化)，它还与物理时间平移对易。于是 $[g_i]$ 约化 $\mathcal K$。确实先对 $A\Omega$ 证明，$A$ 是有界物理片的一枚酉。在略大的片将 $A$ 强星实现为物理收缩 $A_i$，并先加一份 $f(H)$ 截断。$g_i f(H_i) A_i\Omega_i=f(H_i)(g_i A_i g_i^*)\Omega_i$ 属于 (2) 的情形。放开 $f$，再用[开盒循环](../cofinal/open.md#一个共同的小开盒)及 $g_i^*$ 的同一论证即可。

令 $g=[g_i]|_{\mathcal K}$。由[物理局域网的强下界与弱上界 (4)](../cofinal/family.md#内支撑的强实现和外支撑的弱上界)，它保持每个物理矩形代数。具体地先对严格内部的局域酉取同一矩形内的强星实现，在每层取共轭，再在极限用[矩形精确对偶](../cofinal/exact.md#所有边界位置的对偶)。对逆方向同理。每份固定磁准备均为各自磁空间中的向量，故 $g$ 在 $\mathcal H$ 上恒等。特别对每份局部磁乘子 $T$，$gTg^*$ 是同一有界物理矩形内的算子，且与 $T$ 的真空像相同，真空分离使它们相等。由[极大交换性 (1)](../armmotion/masa.md#结论)及[任一聚点版](../armmotion/subsequence.md)，$g$ 属于面乘子代数。故 $g\in\mathcal G$，强星闭包 $\mathcal G_*$ 是紧交换子群。

显然 $\mathcal K\cap\prod_{\mathscr U}\mathcal H_i\subset\mathcal K^{\mathcal G_*}$。反之若 $v=[v_i]\in\mathcal K^{\mathcal G_*}$，则
$$
             \lim_{\mathscr U}\sup_{g_i\in\mathcal G_i}
                                \|(g_i-1)v_i\|=0.
$$
否则逐层取一组见证就有矛盾。逐层取轨道凸包的最小范数元即到磁空间的投影，故 $v\in\prod_{\mathscr U}\mathcal H_i$。分解 $\mathcal G$ 的共同特征标即得 (1)。因 $\mathcal G$ 中每个元均与 $H,B$ 的酉群对易，$W_t(H,B)$ 在 (1) 的每一项上单独作用，这给出能量的唯一性。

## 谱与稀有部分

由[统一径向秩 (2)](../multiplication/uniform.md#结论)，每个固定 $L$ 上逐层只能有统一有限个正交态。沿超滤将带内本征值排序取极限，正交本征基的超积仍张满该带超积，$e^{itD_*}$ 在每份基上的作用为极限指数。把 $L$ 取得比目标带端稍大，再用更高的带补空间的谱下界，正是结论中的逐重数描述。特别若 $\mathcal G_*=\mathcal G$，任一远离端点的谱投影有正确秩和全部固定磁词矩阵元。

用[整面一阶与稀有尾](../hitting/margin.md#正交余量只能落在整面稀有事件上)的[任一磁场版](../armmotion/subsequence.md#先分隔再投到磁表)，$\mathcal K\ominus\mathcal H$ 中的向量在原格整面上恰有一阶范数趋零。在乘积超滤中，每一行磁向量的整面 $L^1$ 范数先传到该场的面芽，见[嵌入的强极限](../fixed/sheet.md#整面与局部记录)。共形换图把它保持为球面芽的 $L^1$ 范数。因此 $\mathcal H_*\ominus\mathcal H$ 亦恰为 (1) 中球面一阶趋零的部分。其余磁向量可由固定有界磁准备二阶逼近，平方一致可积。按[局域效果 (1)](effect.md#结论)，这种稀有性不可能在任何固定有界片单独发生。
