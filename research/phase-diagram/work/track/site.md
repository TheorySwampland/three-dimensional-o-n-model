# 固定两块键强，以单点易面作积分参数

研究推导，待复核。取[真实两块记号](plane.md)。这里给出另一个进入同一无序带反证的办法，解决四分量中右侧没有其它发散点时的活动增键问题。本页固定 $N=4$。假设
$$
  \beta\in\mathcal D_4,\qquad J>\beta,\qquad
               \mathcal M(J,\beta,u_*,0)=0,\qquad u_*>0 .           \tag{B}
$$
活动键始终为 $J$，被动键始终为 $\beta$。指数中有 $u\sum_i a_i$，$a_i=|P_i|^2$，$0<u<u_*$。写 $\lambda_{u,h}$ 表在活动正场 $hX$ 下的半径表边缘，$\lambda_u$ 表零场。本文只在 $u$ 内闭段使用几乎处处结论。下文建立[原表定标](../passage/scale.md)所需的输入，特别明确改变参数时哪些量固定。全过程不用四分量被动响应的反向常数界。

## 参数微分和有限图

在同一有限图先验中乘 $e^{u_i a_i}$，各 $u_i$ 有界非负。给定表后的两块角作用完全不变。在表上仅乘单点因子，格条件、相对于 Beta 的单点条件密度界及[有序最大耦合](../enhancement/band.md#只付同阶的对数)因此不变。对任何不显含 $u$ 的表函数 $f$，有精确式
$$
           \partial_u\lambda_{u,h} f
                       =\sum_i\operatorname{Cov}_{\lambda_{u,h}}(f,a_i).
                                                                    \tag{1}
$$
在预定点集变化就只对该集合求和。特别原来以减弱被动键所支付的单点协方差之和，现在系数为一，递减函数改符号。固定表后在自由角子图、整张图或实活动场下的任意读数都可在 (1) 作 $f$，不需微分角核。

给两图各放一份 $u$，则双副本作用只多 $u_i(a_i+a'_i)$，在按大小重排两份半径时为公共因子。[局部中性词](../enhancement/word.md)、[两场 Gram](../enhancement/cross.md)的所有号及实平方步骤保持。特别在[按两片正交圆周分块](../enhancement/cross.md#两头相距时的单点界)时，$u(X^2+Y^2)$ 在 $(X,Z),(Y,W)$ 内各产生一枚非负二次余弦和一个半径的一次项。后者的总和为常数。角和、角差及二次余弦的振幅都保持非负，给定半径后可逐项应用角比较。球面实锥和两荷稳定性也保持，因为单点势等于常数减 $u|Q|^2$，[原定理](../../../ising-to-o-n/work/continuity/cone-source.md)的被动二次阵为 $u I\succeq0$。[活动配对](../enhancement/budget.md#固定位置积分)及[条件角高矩](../anisotropy/clock.md#有效的荷矩母函数)所用的外腿系数和半径提升因此保留。零场仍有完整活动 $O(2)$ 对称。弱轴多点的指数界取[逐边换色](../axis/transverse.md#有限图)的 $\delta=\log(J/\beta)>0$，留出所有单点易面环腿即可。

## 零场及正场起点

给定 $u$ 的活动磁化为零。对 $u$ 的任意内闭段，有统一的
$$
                 \mathcal M_h(J,\beta,u)\le C h^{1/5}\qquad
                                (0<h\le1),                         \tag{2}
$$
这里 $\mathcal M_h$ 读活动场 $h$ 处右导数。确实留出到 $u_*$ 的正余量，[单点换活动增键 (2)](../stream/cone.md#在各条参数路线上读出磁化)允许再增加 $J$ 一小固定量仍无磁化。[右余量压强 (1)](../stream/modulus.md#结论)取被动场为零，再用从 $h$ 到 $2h$ 的割线。等价地可在[两场之间移动](../enhancement/flow.md#在角图的两个场之间移动)后按 (1) 直接对 $u$ 积分。这个正场估计先于任何关于原表普通幂的结论。

无序带的[内外表极端差 (3)](../enhancement/interior.md#两端半径律的差)在这里由
$$
  \int_I\sum_{i\in D}(\lambda_{D,u}^+-\lambda_{D,u}^-)a_i\,du
       =\left[\log Z^+_{D,u}-\log Z^-_{D,u}\right]_{\partial I}
       \le C|\partial D|
$$
给出。边界按同一 $J,\beta$ 钉 $X$ 或 $Z$，两配分只在边界作用上不同。带活动场的相同式也成立。故几乎每个 $u$ 有 $R^{-1}\log^2(2R)$ 的中心差。再用 (2) 及自由角与全正角之差，得到[全表分解和空间位置 (1)–(2)](../enhancement/interior.md#结论)。其中需要原温处的下界时，先在各向同性 $\beta$ 用 $\beta\in\mathcal D_4$ 和 $m_*(\beta)=0$ 的轴下界。后一个条件由 (B) 及两次单调性得出。对任意偶周期，先增加活动键到 $J$，再加 $u$，表和条件角二点均只增加。特别对本图有
$$
         c (1+|x|)^{-2}\le G_u(x)\le C(1+|x|)^{-1}.
$$
上界仍由反射正性、无磁化和活动两色的非零模红外界。定量旋转由相同的空间反射和活动磁矩界给出。这里没有要求各向同性 $J$ 发散。

## 取到好参数的步骤

以下均先以 $u$ 替换减量参数，再按各页的同一尺度取极限。

* [中性响应](../enhancement/budget.md#固定位置积分)对活动磁词 $F$ 的 $\sum_i\operatorname{Cov}(F,a_i)$ 就是 $\partial_u E F$。下端 $u=0$ 的活动对仍以上述各向同性 $\beta$ 对为下界，高阶下界按正关联相乘。故除以 $EF$ 作积分仍只付 $O(\log R)$。余下局部替换、分离解析和空间差分所用上下界不变。这也给[重复腿](../enhancement/fork.md)和[有场表上的端点](../enhancement/pier.md)的零场输入。
* [全表正矩 (3)](../enhancement/upper.md#全表上倾斜)对每个固定自由子图由 (1) 先取等号。负矩另需处理。[低端对数权](../enhancement/negative.md#低端的幂测试)还用到了被动配分项，不能只把 (1) 改号。先由正矩取[两只小窗](../enhancement/meso.md)，其直接证明只对事件支付改动点数，再由[最长原段](logarithm.md)把正矩损失减到对数幂。[长连接](latch.md)把端盒缩到对数幂大小，[共同平移的短跳](bypass.md)和[下降事件的积分](reserve.md)给出任意阶固定端盒多项式负矩。由此可从[允许阶负矩](../enhancement/full.md)接续。故[端因子](../enhancement/factor.md)、[一致正负矩](../enhancement/unit.md)及[整表磁柱集中](../enhancement/concentration.md)仍成立。
* 在[净流割 (2)](../enhancement/cut.md#真实导数的边权)，先对 $a_i$ 微分给定表的活动角二点，得到活动边协方差乘 $1-a_i$ 的上盖。再用 (1) 在全表上求和。这给
$$
      \partial_u G_u(x-y)\ge
          c\sum_{e=ij}\lambda_u[(2-a_i-a_j)H_{xy;e}]
$$
  的 Stieltjes 形式。同样替换[两支窗](../enhancement/incline.md)的各项导数。于是角穿割、同一张表的反射预测、跨尺度纪录和[亏损与普通相对幂](../enhancement/board.md)所读的两种响应下界全部保留。应用[二荷相对幂](../enhancement/valve.md)时只读同一活动图、位置估计和这些纪录。不使用在 $J$ 各向同性图上的任何大小比较。
* 对有场表的[小场倾斜](../passage/field.md#有限周期上的截断)，(2) 供给初始幂。若好表上的密度比 $W$ 满足 $W\mathbf1_{\rm 好} e^{-v\sum a_i}$ 递减，则直接由 $\lambda_{u+v}$ 支配该截断表。边界费用的积分用上面的场下极端式。对[阈值事件](../enhancement/tail.md)、[固定磁表的场斜率](../passage/slope.md)及[局部比较](../enhancement/shale.md)，有场版的 (1) 同样支付高低两种倾斜的改点数。所有向右平移参数的地方取 $u+s^\sigma$，在内闭段只用趋零的 $s$。固定表后活动边强度不变，故所有齐次场微分保留。由此[两种荷的定标 (1)](../passage/scale.md#结论)、[原表标准柱](../enhancement/beam.md)和[两阶接线](../enhancement/shoal.md#结论)仍在共同满测集成立。

这些移用只要求在正长度的 $u$ 区间内选取好参数。要在同一实际模型读硬端、整层和信息，还需把钉扎后的表重新移回零场。见[单点势区间的硬端](interval.md)。
