# 牛顿平台上的二荷余核消失

**研究推导，待复核。** 三维最近邻零场铁磁单位球面模型，任意固定整数 $N\ge3$。取[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$，先取偶周期图热力学极限。在 W 和[可积二荷纪录](../polar/moment.md#极限的乘积)的共同子列上，假设普通磁核恰为 $G(x)=1/|x|$。则

$$
       \boxed{\qquad K_0=K-2\alpha^2 G^2=0,\qquad
                     \alpha=\frac1{\sqrt2},\qquad K=G^2 .\qquad}     \tag{1}
$$

这里的 $K$ 是[二荷轴值单位的极限核](../tensor/apply.md#结论)，$\alpha$ 是磁链系数。不假定 $b_R/g_R$ 的下界。由[张量分解](../frequency/residual.md#等式)，所有无迹张量场因此等于实际磁场的 Wick 平方投影。可在这类牛顿平台上直接使用此前要求 $K_0=0$ 的[实际删圈过程](../saturation/loop/process.md)及[真空圈占用](../saturation/loop/palm.md)。这一步本身仍与 W 相容。

## 推导的两侧

在同一份[连续无色圈表](../coloring/limit.md)上，$L_\gamma$ 记每枚圈的空间占用，$\theta=N/2$。写 $L_d(v)=\int v(x)d(L,x)\,L(dx)$。取[柱内倒数权](tube.md#在一枚圈上读数)的共同弱极限 $q_M$，相应常数为

$$
        c_M=\int_0^\infty\frac{t e^{-t}}{M^{-1}+t}\,dt
                          \uparrow1,\qquad
        q_M\uparrow q_\infty .
$$

给定任一坐标反射 $\vartheta$，取非负光滑紧支窗 $v$ 在一侧开半空间，$w=v^\vartheta$。写

$$
                      C(v,w)=\theta\alpha^2
                               \iint v(x)G(x-y)^2w(y)\,dx\,dy .
$$

两侧分别是

* [根闭迹的硬命中](hit.md#命中盒子的常数)保留条件磁预测的实际方向，给出精确的布朗上界。对越来越细的直角柱使用其[能量常数](tube.md#细柱的能量常数)，得到
  $$
        \mathbb E\sum_\gamma L_\gamma(w)(L_\gamma)_{q_\infty}(v)
                                                       \le C(v,w).
                                                                    \tag{2}
  $$
  同时 $q_1>0$ 在每份 $\lambda_K$ 下几乎处处，其中 $\lambda_K$ 是由同一圈在紧盒 $K$ 内取两点、只记第一点和整枚占用表的有限测度。
* [反射内积更新](mirror.md#反射下界)把同一类柱内读数传到真空与磁链的混合测量。若 $d=P(q_1,\ldots,q_m)$、$c=P(c_1,\ldots,c_m)$，$P$ 为任意实多项式，则
  $$
       \mathbb E\sum_\gamma
              (L_\gamma)_d(w)(L_\gamma)_d(v)\ge c^2 C(v,w).
                                                                    \tag{3}
  $$
  此处用到 $N\ge3$ 才能在[二叉树](prism.md#复制一枚标记)的每一层都保持非零荷。几何上，跨正距的两簇使不成段的图至少缺一层对数。

## 选出全部柱权相合的部分

定义单圈及位置的集合

$$
               A=\{(L,x): q_M(L,x)=c_M\ \text{对每个 }M\ge1\}.
$$

在 (3) 先用 $d=\mathbf1_{\{q_1=c_1,\ldots,q_m=c_m\}}$，$c=1$。这可由多项式逼近，因为 $q_j$ 在 $[0,j]$ 内。在相应紧长方体上，用以 $(c_1,\ldots,c_m)$ 为中心、支撑收缩到该点的连续函数，再作一致多项式逼近，即有有界逐点逼近和在中心的收敛。两枚占用乘积之和均值有限。再送 $m\to\infty$，得到

$$
              \mathbb E\sum_\gamma
                 (L_\gamma)_{\mathbf1_A}(w)(L_\gamma)_{\mathbf1_A}(v)
                                                     \ge C(v,w).
$$

在 $A$ 上有 $q_\infty=1$。由非负性与 (2)，

$$
      \mathbb E\sum_\gamma L_\gamma(w)
                    (L_\gamma)_{q_1\mathbf1_{A^c}}(v)=0 .
$$

可删去 $q_1$，因两窗包含于某一紧盒 $K$，该权几乎处处为正。对于每个有理位置的坐标反射，以这样的 $v$ 穷竭一侧开半空间，同时 $w$ 穷竭另一侧。允许交换两侧。任意两个不同位置可由这样的面严格隔开。又[同圈二点测度](../coloring/limit.md#无色表与独立染色)绝对连续，无对角质量。因此每个 $\lambda_K$ 下 $A$ 都占满测度。

## 恢复核

回到 (2)、(3)，每对上述反射窗都有

$$
           \frac N4\iint v(x)K(x-y)v^\vartheta(y)\,dx\,dy
                 =\mathbb E\sum_\gamma L_\gamma(v)L_\gamma(v^\vartheta)
                 = C(v,v^\vartheta).
$$

沿第一坐标取一对相距一的点，窗缩成这两点，得 $K(e_1)=2\alpha^2$，而归一化给 $K(e_1)=1$。对每个固定反射把两枚非负窗的和代入并极化，因 $K,G$ 对相应坐标反射不变，得到一切跨面的两窗核相等。由分离连续性及坐标分面，全部非零位置都有 (1)。局部积分时没有对角附加项，由可积纪录的[小格去对角](../polar/moment.md#极限的乘积)即得。
