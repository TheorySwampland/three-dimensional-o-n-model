# 由四枚零向量控制单路三访的算子范数

**有限图推导，待复核。** 有限铁磁球面图，实际半径任意。要求至少三根空轴，在其余坐标可加实线性场。特别允许 $N\ge4$ 时的一根轴外场 $tX_f$。以下使用[实轴上的球面锥管](../../continuity/cone-source.md#实铁磁图)和[指定普通桥](../traceaxis/active.md#普通链的绝对时间)。与[在多枚位置使用不同零向量](../symmetric/exponential.md#给每种访问次序自己的边权)相比，只用四个位置，可以把最强的两两匹配单独压低。

## 记号与结论

令 $Y,Z,U$ 为三根空轴，各取自旋坐标乘 $\sqrt2$，记
$$
           G(i,j)=\langle Y_iY_j\rangle,\qquad
           D=\operatorname{diag}v,\qquad
           M=\|D^{1/2}G D^{1/2}\|_{\rm op}
$$
其中 $v\ge0$。期望及以下路径积分都在带原实场的同一图上。任意非负窗 $f$，以 $\mu_{f,f}$ 表一条不接场端的普通桥，质量 $G(f,f)$。令 $x=T(v)$ 是它的实际时间按 $v$ 求和。则有绝对常数 $C$ 使
$$
        \boxed{\qquad\int x^3\,d\mu_{f,f}
                        \le C f^{\mathsf T}G D G D G D G f
                        \le C M^3 G(f,f) .\qquad}                    \tag{1}
$$
不需要 $D^{1/2}G D^{1/2}$ 的迹或 Hilbert–Schmidt 范数。对任意两个非负端 $w,p$，另有
$$
    \int x^2\,d\mu_{w,p}\le
          C\left[G(w,p)\operatorname{tr}(D G D G)
                     +w^{\mathsf T}G D G D G p\right].             \tag{2}
$$
(2) 中可以只留两根空轴。

## 四圈比较

给定四枚非负窗 $f_a$，写 $g_{ab}=G(f_a,f_b)$。每份窗各有两枚标签，给定它们的一个配对，使四对都在不同窗的标签之间且组成四圈，即把每个窗视作一个顶点后，配对给出一条长四的简单圈。位置可任意重合。记 $\Pi$ 为按这四对指定开的普通桥的质量，使用同一余图并只除一次配分。置
$$
        A=g_{12}g_{34},\qquad B=g_{13}g_{24},\qquad C'=g_{14}g_{23}.
$$
则
$$
                     \Pi\le C(AB+BC'+C'A).                         \tag{3}
$$
注意这里没有任何一个匹配的平方。若有零值，可以先在窗上加严格正小量再取极限。不失一般性重排编号至 $A\ge B\ge C'>0$。

取平面单位向量 $e_a$，令
$$
        L_a=Y_{f_a}+\mathrm i e_a\cdot (Z_{f_a},U_{f_a}),
       \qquad d_{ab}=1-e_a\cdot e_b.
$$
对任意正 $r_a$，置 $L=\sum_a r_a L_a$。有
$$
                   \langle L^8\rangle\le 105\langle L^2\rangle^4,\qquad
         \langle L^2\rangle=2\sum_{a<b}r_ar_b d_{ab}g_{ab} .         \tag{4}
$$
确实关于 $s$ 的磁源 $sL$ 在 $\Re s>0$ 时满足闭锥条件，实场只加在其余轴上。以处处正小量补入 $Y$ 轴后撤去，用 Hurwitz 得右半平面无根。配分关于 $s$ 为偶函数，全部根在虚轴，从[单窗根乘积](../larger/high.md#沿一条射线的表示)的系数比较即得首式。也可在锥稳定多项式逼近上同时反号三根空轴，原构造在这个反号下不变，逐个多项式比较后取限。所有配对的收缩系数 $d_{ab}$ 非负，且 $d_{aa}=0$。给定外腿各自互连的接法，在链以外的部分仍有带原实场的正配分。这可由[带场真实链](../twoplane/observe.md#逐臂更新)按空轴展开，或在 Laplace 变换中把实场与任意条空轴链分开。特别 $\langle L^8\rangle$ 至少为
$$
          \left(\prod_a r_a^2\right)
                     \left(\prod_{\{a,b\}\text{ 在所给圈中}}d_{ab}\right)\Pi .
$$

取 $\vartheta\in(0,\pi/2]$ 使 $1-\cos\vartheta=\sqrt{B/A}$。四个角依次取 $0,\vartheta,\pi,\pi+\vartheta$，于是
$$
             d_{12}=d_{34}=\sqrt{B/A},
                \qquad 1\le d_{13},d_{24},d_{14},d_{23}\le2 .
$$
记 $k_{ab}=d_{ab}g_{ab}$。可选 $\prod_a r_a=1$ 使每个匹配中的两条边满足
$$
            r_a r_b k_{ab}=r_c r_d k_{cd}
                              =\sqrt{k_{ab}k_{cd}}\le 2\sqrt B .
$$
这是取对数后四个线性方程，四行系数分别为全一和三种两正两负，互相正交。故 (4) 的右边至多 $C B^2$，而四圈的 $d$ 乘积至少 $B/A$，得到 (3)。

## 回到普通桥

在 $f,f$ 桥上沿时间先后分别标 $i,j,k$，将四段拆为指定互连路径。质量恰为 (3) 中 $f,i,j,k$ 顺序的四圈，即使多枚标记在同一次停留内也由单纯形成立。每一项乘 $v_i v_j v_k$ 求和，(3) 右边三项都给 $f^{\mathsf T}G D G D G D G f$，最后乘回六种时间次序即得 (1) 首式。次式用 $G\succeq0$ 和 $G^{1/2}DG^{1/2}$ 的算子范数也等于 $M$。

对 (2)，沿 $w,p$ 桥依次标 $i,j$，令 $z=(Y+\mathrm i Z)/\sqrt2$。指定的三段路径质量乘正的固定常数不超过
$$
                     \langle z_w\bar z_i^2 z_j^2\bar z_p\rangle .
$$
在该磁矩的正配对展开中，把 $w$ 连到 $i$，$i$ 连到 $j$，$j$ 连到 $p$ 即得。按[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)，该六腿矩至多为
$$
                      C\big[G(w,p)G(i,j)^2
                               +G(w,i)G(i,j)G(j,p)\big].
$$
这里可直接在该交换证明中用[带横向实场的独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)作稳定逼近，四标签交换由四变量的齐次二次式得到，余下递推不变。乘 $v_i v_j$ 求和并计入时间次序即得 (2)。
