# 允许看完第二层再选磁方向

**研究推导，待复核。** 采用[有号投影](center.md#结论)的三维最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及补偿双层图 $Q$。本页保留[补偿场](../duplicate/approach.md#参数)的参数间隙 $q_*-q\ge\delta s$，$s=1-q\ge\tau$，$\epsilon=\sqrt{\tau/s}$，$\eta=\sqrt\tau$，$\eta |h|\le L$。记
$$
       X_i=\sqrt s(Y_i-v_i h),\qquad X'_i=\sqrt s(Y'_i-v_i h),
                 \qquad P=I-vv^{\mathsf T},\quad r=s+\epsilon .
$$
$Y,Y'$ 用单轴初图协方差 $K$ 的算子范数归一到一的单位，$Kv=v$，$\|v\|_2=1$。$P$ 只作用在空间指标。$X$ 视为有 $N$ 列的实矩阵。

## 结论

给定任意固定 $C_0$，看完第二层的全部自旋，可测地选取 $m\le e^{C_0/s}$ 根实空间列 $w_j$，每根二范数至多一。允许另用独立随机数。则
$$
      \boxed{\qquad
        \mathbb E_Q\max_{j\le m}|w_j^{\mathsf T} P X|^2
                              \lesssim r^{1/4}.
           \qquad}                                                   \tag{1}
$$
右端常数可依赖 $L,\delta,C_0$。特别地对第二层资料 $\mathcal F'$，
$$
       \boxed{\qquad
          \mathbb E_Q\|P\,\mathbb E_Q[X\mid\mathcal F']\|_{\rm F}^2
                              \lesssim r^{1/4}.
         \qquad}                                                     \tag{2}
$$
还可以由第二层任取维数至多 $C_0/s$ 的空间子空间，(1) 左端换成 $P X$ 在该空间的正交投影的平方和。确实对每一列取其条件均值经 $P$ 后的单位方向并用 Jensen 得 (2)。对子空间取单位球的 $1/2$ 网，点数至多 $5^{C_0/s}$，先可测地取标准正交基再用固定网即可。

## 初图上的有号实场

令 $\mathbb P_h$ 为单层初图按 $e^{h\cdot M}$ 倾斜归一的律，$M=Y_v$。令
$$
    k=\lceil r^{-1/2}\rceil,\qquad a=r^{-1/8},
     \qquad t=a/\sqrt{s},\qquad B=s^{-1/8}/\epsilon .
$$
$P_{>k}$ 是初图 $K$ 最大 $k$ 个特征值以外的正交投影，重根时任意固定选取，$v$ 始终在前 $k$ 列，若已取尽则为零。
对任何确定的 $u=P_{>k}u,\ \|u\|_2\le1$ 和任意一轴 $b$，
$$
       \boxed{\qquad
                 s\log\mathbb E_h
                        \exp\{a\,u^{\mathsf T}X^b/s\}\lesssim1 .
           \qquad}                                                   \tag{3}
$$
不需要 $u$ 各坐标有主窗倍数的统一上界。

将 $u=u_0+u_1$ 按 $|u_i|\le Bv_i$ 及其余位置拆开。后一支撑的 $v_i^2$ 和至多 $B^{-2}$。由[方窗谱估计](../largefield/pressure.md#初始强场的重叠)有 $\|K\|_{\rm F}\lesssim1$、$(K^2)_{ii}\lesssim v_i^2$，故
$$
   v^{\mathsf T}|u_1|\le 1/B,\qquad
   |u_1|^{\mathsf T}K|u_1|\lesssim 1/B,\qquad
   u_0^{\mathsf T}K u_0\lesssim k^{-1/2}+1/B .
$$
第二项以 $K$ 限在该支撑的平方和上控，最后一项用 $u^{\mathsf T}K u\lesssim k^{-1/2}$。

记 $D_i=Y_i-v_i h$。因初图 $h$ 的剂量有界，$\log\mathbb E e^{h\cdot M}=|h|^2/2+O_L(1)$。将 $hv$ 与 $2t u_0$ 合成向量场，保留一根空轴，用[全实轴 (3)](../continuation/response/ising.md#单层与实场)及 $Kv=v$ 得
$$
   \log\mathbb E_h e^{2t u_0^{\mathsf T}D^b}
       \lesssim 1+t^2(k^{-1/2}+1/B)+\tau^2 t^4 B^4 .
$$
对 $u_1$，将各点的总场转到同一正轴，再用单轴次高斯，只多付一个与 $h$ 的交叉项，即
$$
   \log\mathbb E_h e^{2t u_1^{\mathsf T}D^b}
       \lesssim 1+t^2/B+t |h|/B .
$$
转向的比较由初图所有配对的正权，或直接用[谱隙比较](../continuation/response/ising.md#保留任一分量的空间谱隙)的全转向版本。用 Cauchy 合并，两式乘 $s$ 后都一致有界。确实
$$
  a^2 k^{-1/2}\le1,\quad a^2/B\lesssim1,\quad
        s\tau^2 t^4 B^4=s^{1/2}a^4\le1,\quad
                 st|h|/B\lesssim a s^{1/8}\le1 .
$$
这证明 (3)。

## 一层自适应选择

记 $Z=\sum_i X_i\cdot X'_i$。相对于 $\mathbb P_h^{\otimes2}$，$Q$ 的密度为
$$
          e^{q Z/s}/\mathbb E_h^{\otimes2}e^{q Z/s}
                                      \le e^{q Z/s} .
$$
分母至少一，由指数级数的同一矩张量平方和。另一方面 $\mathbb E_Q e^{c |Z|}\lesssim1$，见[补偿图的指数矩](../duplicate/approach.md#结论)。对 $D_*=\max_{j\le m}|w_j^{\mathsf T}P_{>k} X^b|$，初图两层独立，给定第二层和随机种子后用 (3) 及并集界。故对任意 $l\ge1$，
$$
   Q\{aD_*>l\}\le Q\{Z>l/2\}
          +e^{l/(2s)}\mathbb P_h^{\otimes2}\{a D_*>l\}
            \lesssim e^{-c' l}+2e^{(C+C_0-l/2)/s}.
$$
于是这部分的最大值有二次均值 $O(r^{1/8})$。

余下至多 $k$ 个非主模式。对任一确定的实单位列 $u\perp v$，[有号偏差 (1)](center.md#结论)拆正负部给 $\operatorname{Var}_Q(u^{\mathsf T}X^b)\lesssim r$。均值也可控制。由[主模积分中的小值事件](center.md#真竖边图上的小值事件)，$|u^{\mathsf T}X^b|\lesssim\sqrt s$ 的概率有一致正底。具体地在主模积分中，场 $y$ 满足 $\eta|y|\le L+1$，$Y-vy$ 对正负部各自的投影都有一致二阶界，而中心 $vy$ 在 $u$ 上完全消去。同时限制两部和层间余重叠即可，这一步允许纵轴。故 $\mathbb E_Q|u^{\mathsf T}X^b|^2\lesssim r$。对这些模式求和付 $O(kr)=O(\sqrt r)$，不会再乘自选方向的个数。结合第一部分，按固定轴数求和即证 (1)。

## 允许附加的观测

若另给报告 $H$，可令方向依赖第二层及 $H$。记报告的条件对数密度比为
$$
      J=\log\frac{dQ(H\mid\text{两层})}{dQ(H\mid\mathcal F')}.
$$
则 (1) 右端可改为 $C r^{1/4}(1+\mathbb E_Q(sJ_+)^2)$，假定密度存在。事实上先给定第二层按 $Q(H\mid\mathcal F')$ 独立抽报告，作为上一节的额外种子。回到真实报告的密度再乘 $e^J$，只须把尾界中的 $Z>l/2$ 换为 $qZ+sJ>l/2$，积分即得。低模式估计仍然不依赖报告。

例如
$$
           H=\sqrt q\, A(Y+Y')+G_0 ,
$$
$G_0$ 是各坐标独立的标准实高斯噪声。这里 $A$ 可依赖第二层。上段分母也可换为自己选择的只依赖第二层的参考报告，用均值 $\sqrt q\, A Y'$ 的同协方差高斯即可。若 $s\|A Y\|_{\rm F}^2$ 有界，(1)–(2) 的结论保持，后式中的条件资料再加 $H$。确实给定两层，参考对数密度比的均值和方差分别为 $q\|A Y\|_{\rm F}^2/2$ 和 $q\|A Y\|_{\rm F}^2$。这个论证没有免费允许 $A=I$。在完整的共同高斯报告下，两层条件独立同律，因此
$$
    s\,\mathbb E_Q B=
       \mathbb E_Q\|P\,\mathbb E_Q[X\mid\sqrt q (Y+Y')+G_0]\|_{\rm F}^2.
$$
从 (2) 到这个报告，确定的自旋平方长度会在上面的参考密度中产生 $s\,\operatorname{tr}K$ 的费用，尚未去掉。
