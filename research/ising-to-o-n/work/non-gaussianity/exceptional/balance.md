# 一轴删量等于 Wick 平方之差时的条件分布

**研究推导，待复核。** 取[任意剂量换轴](../scalar/orbit.md)的条件，另设二荷余核 $K-2\alpha^2G^2=0$。本页给出一个只涉及单轴删圈的正耦合。在这份耦合的一次倾斜下，任意 $N-1$ 轴都有精确高斯乘积律，总删量的一阶条件矩只要保留至多 $N-2$ 轴就完全不变。它也给出原删圈磁密度在任意有限剂量的严格正下界。

用第一轴施加非负势 $uv$，$u\ge0$ 任意固定，$v\ge0$ 光滑紧支，其余轴不施加势。对极限中的一份磁场 $X$ 记
$$
      Q_X(w)=\frac\alpha2\int w(x){:X(x)^2:}\,dx,\qquad
      Z(a)=\mathbb E_{\mathcal G_0} e^{-a Q_X(v)},\qquad
      m_a(w)=\mathbb E_{\mathcal G_a} Q_X(w) .
$$
这里的 $Q$ **已含** $\alpha$，Wick 定心用原核 $G$。令 $R_*=\alpha\|\sqrt v G\sqrt v\|_{\rm op}$，只需考虑 $R_*>0$。$\mathcal G_a$ 是 $G_{av}$ 高斯律，即以 $e^{-a Q_X(v)}/Z(a)$ 从 $\mathcal G_0$ 倾斜，允许 $a>-1/R_*$。

## 同一份新旧磁场

先在有限图用[保留其余坐标](../twoplane/tilt.md#横向分量逐点不动)的耦合。旧磁场记作 $X$，新磁场为 $Y$，$X_i=Y_i$ 于 $i=2,\ldots,N$。用 $S$ 记实际删去的平方半径表按 $1/m_R$ 定标的非负测度，$S(w)$ 按定标位置测试。取联合聚点，局部质量紧及固定阶矩由[删除量估计](../scalar/orbit.md#删除量的近零指数)给出。则在极限中
$$
                \boxed{\quad S(w)=Q_{X_1}(w)-Q_{Y_1}(w).\quad}     \tag{1}
$$
确实先看第一、第二轴平方差的变化。在格点上它恰为 $-S(w)$，第二轴未动。在极限中，[扣除磁场](../scalar/orbit.md#扣除磁场的部分)给出零余核时新旧两份平方差都等于相应的两轴 Wick 平方差，遂得 (1)。在可数稠密测试上同时成立，因而这个 Wick 分布之差有正测度版本。它不声称每个 Wick 平方单独是测度。

## 用未改动的轴得到旋转不变律

记上述极限联合律为 $\mathbb P$，原第一轴删后的磁边缘即 $\nu_u$，与[全轴删圈](density.md)的一轴边缘相同。给定 $b>u-1/R_*$，作如下新的概率律
$$
       \frac{d\mathbb P_b}{d\mathbb P}
          = \frac{\exp\big((u-b) Q_{X_1}(v)
                            -b\sum_{j=2}^N Q_{X_j}(v)\big)}
                         {Z(b-u) Z(b)^{N-1}} .                      \tag{2}
$$
它只在极限内定义。旧磁场原来是独立 $\mathcal G_0$，故新律下旧第一轴为 $\mathcal G_{b-u}$，其余旧轴为独立的 $\mathcal G_b$，共同独立。

**在 $\mathbb P_b$ 下，$(Y,S)$ 关于同时旋转所有新磁轴不变，$S$ 不作变换。** 取 $b=u$ 时 (2) 只用未动的轴。按[换轴 (4)](../scalar/orbit.md#换轴)，原来新图自旋旋转的密度比，恰由 $u$ 乘第一轴 Wick 平方在旋转前后的差给出。在给定删量时比值也不变。乘上 $\exp(-u\sum_{j=2}^N Q_{Y_j})$ 恰好抵消，因为全部轴的 Wick 平方和不变。可先在有限个磁窗逼近下使用换轴，再在各一轴律下用固定阶收敛，或直接使用无迹差的极限公式。一般 $b$ 与 $u$ 两律的密度比只读
$$
                  \sum_{j=1}^N Q_{X_j}(v)
                 =\sum_{j=1}^N Q_{Y_j}(v)+S(v) ,
$$
也具有相同不变性。

故在 $\mathbb P_b$ 下，任意 $N-1$ 个正交新轴都是独立 $\mathcal G_b$，只须转到未删除各轴。更强地，对任一单位方向 $e$，
$$
      \boxed{\qquad
          Q_{e\cdot Y}+S\quad\text{与}\quad Y_{e^\perp}
               \quad\text{独立，前者的律为 }
                      Q_X\ \ (X\sim\mathcal G_{b-u}) .
                      \qquad}                                        \tag{3}
$$
在第一轴取 (1) 即得，其他方向用同一旋转。这里保留的是整个平方分布的联合律，测试窗不必等于 $v$。

## 整个删量的条件均值

取任意 $d\le N-2$ 根新轴，写为 $Y_A$。在其余轴中选一根 $e$，用 (3) 并利用 $e\cdot Y$ 自身与 $Y_A$ 独立，得到
$$
  \boxed{\qquad
       \mathbb E_b[S(w)\mid Y_A]=m_{b-u}(w)-m_b(w) .
      \qquad}                                                        \tag{4}
$$
特别对 $w=v$，由 Wick 平方的高斯积分，右侧等于
$$
    \frac{u}{2}\sum_i
                \frac{\lambda_i^2}{(1+(b-u)\lambda_i)(1+b\lambda_i)},
              \qquad \{\lambda_i\}=\operatorname{spec}(\alpha\sqrt v G\sqrt v).
$$
这个公式是对已实际删除的历史作条件预测，不用在给定删量的余图上再计算磁源。不要求 $u$ 很小。更一般地，给定 $Y_A$，$(Q_{e\cdot Y},Q_{e\cdot Y}+S)$ 始终耦合两份固定的 Wick 平方分布，差为正测度。条件耦合本身仍可变化，故这一步没有给出 $S$ 的全部条件律。

## 任意有限势的下界

设 $D_u=d\nu_u/d\mathcal G_u$。记 $A=\{1\}$，从 (2) 换回原律，在 $Y_1$ 上用高斯密度比，得
$$
    D_u(Y_1)= Z(u) Z(b-u) Z(b)^{N-2}
            \mathbb E_b\left[
             \exp\left\{b\sum_{j=2}^N Q_{Y_j}(v)+(b-u)S(v)\right\}
                                                        \mid Y_1\right].   \tag{5}
$$
这个式子对整个磁场成立。右侧条件期望在 $\mathcal G_b$ 几乎处处定义，和 $\mathcal G_u$ 等价。取 $b=u$，每个 $j\ne1$ 和第一轴是独立的一对，Jensen 给出
$$
 \boxed{\qquad
        D_u \ge \left(Z(u)e^{u m_u(v)}\right)^{N-1}>0 .
                \qquad}                                             \tag{6}
$$
常数与磁窗和读数无关。特别每个有号磁窗 $h$ 都有
$$
       \liminf_R\int e^{-u L(v)}d\mu_{hh}
          \ge \left(Z(u)e^{u m_u(v)}\right)^{N-1}G_{uv}(h,h) .
$$
左边是普通桥的真实占时衰减，和本页的删量 $S$ 不同。

若 $u R_*<N-1$，则也有有限的全局上界。具体取 $0\le b\le u$ 且
$$
              b>u-1/R_*,\qquad b<(N-2)/R_* .
$$
在 (5) 中放开删量的负指数，给定第一轴时其余 $N-1$ 轴的任意 $N-2$ 根都服从 $\mathcal G_b$ 独立积。将被积式写成漏掉一根轴的 $N-1$ 项的几何平均，每项中余下各轴的系数放大为 $b(N-1)/(N-2)$。对条件期望用 Hölder，得到
$$
     \boxed{\qquad D_u\le
            Z(u)Z(b-u)Z(-b/(N-2))^{N-2}.\qquad}                     \tag{7}
$$
可取 $b=(N-2)u/(N-1)$。这里所用的正指数全部在高斯极点以内。上述上下界在小剂量下通常只有二阶精度，适用的剂量范围比[全轴密度的一轴界](density.md)宽，但附加了余核消失的条件。

## 只剩全部轴一起出现的读数

在 $uR_*<N-2$ 时还可在 (5) 取 $b=u$ 并展开中心化乘积。写 $B_j=Z(u)e^{uQ_{Y_j}(v)}-1$。每个真子集给定 $Y_1$ 后独立且均值为零，故
$$
                    D_u(Y_1)-1=
                       \mathbb E_u\left[\prod_{j=2}^N B_j
                                                     \ \middle|\ Y_1\right].
$$
乘积可积性仍由 (7) 的 Hölder 证明。这个公式显示，即使 (4) 的删量均值完全相同，保留全部轴后仍有一个未求出的条件量。没有据此推出密度恒等或硬杀饱和。
