# 任意非零保正局部制备都检出本荷底态

**研究推导，待复核。** 在任一伸缩不动磁聚点上使用[完整物理空间](../fixed/group.md)、[盘模读数](../copy/ope.md)、[正底层](../fixed/cone.md)和[一张类时平面的对易子](../operator/timelike.md#结论)。保正一律指在两孔表示的实非负锥上保正，算子无需自伴。记物理径向能量为 $D$，单位盘代数的模四分之一次幂为 $\mathcal J$，长度乘 $r$ 的物理伸缩酉为 $L_r$，$\Omega$ 为真空。对 $X$ 在半径 $a$ 的盘代数中，取
$$
            x_a(X)=\mathcal J L_{1/a}X\Omega,\qquad
            \ell_\chi(X)=a^{d_\chi}
                             \langle v_\chi,x_a(X)\rangle ,
$$
其中 $\chi$ 为物理特征标，$v_\chi$ 为能量 $d_\chi$ 上的正单位底态。由[盘模缩放](../screening/low.md#全部荷上的四分之一模幂)，$\ell_\chi$ 不依赖所取的包围盘半径。

## 结论

对任一有界区域内的保正算子 $X$，取其[共轭荷分量](../fixed/fusion.md#可选保正的制备) $X[\chi]$，有
$$
       \boxed{\qquad
           \ell_\chi(X)\ge0,\qquad
           \ell_\chi(X)>0\quad\Longleftrightarrow\quad X[\chi]\ne0 .
        \qquad}                                                      \tag{1}
$$
有界区域可先用任一大水平盘的发展包住。特别在[固定一色的条件重抽 (3)](onecolor.md#给定磁迹后的局部投影)中，$\chi\in\Lambda$ 时实际保留的是完整的 $d_\chi$ 首项，不会只在更高层出现。这里也给出对不带保正条件的算子的判据。

因 $X[\chi]$ 仍保正，$\ell_\chi(X)=\ell_\chi(X[\chi])$，以下取 $X$ 本身荷为 $\chi$。由[热步与正制备](../fixed/fusion.md#可选保正的制备)，
$$
           r^{-d_\chi} e^{-H} L_r X\Omega
                      \longrightarrow
                  2^{-d_\chi}\ell_\chi(X) v_\chi .
$$
故 $\ell_\chi(X)$ 非负。若它为零，则对时零面上任何有界局部角乘子 $A$，有
$$
                           \ell_\chi(A X)=0 .                         \tag{2}
$$
确实对 $0\le A\le1$，$A X$ 与 $(1-A)X$ 均保正且同荷。先用非负性，再作线性组合。下文只在 $A$ 的支撑严格位于 $X$ 的盘外用 (2)。


## 外环角读数给出的正交条件

在[径向欧氏图](../copy/cylinder.md)写 $\Pi=\{x_0=0\}$，$Y(m,z)$ 为一枚实色磁点的径向场。定义闭子空间
$$
    W_\chi=\overline{\operatorname{span}}
         \big\{Y(m_k,z_k)\cdots Y(m_1,z_1)v_\chi:
              z_j\in\Pi,\ 0<|z_1|<\cdots<|z_k|<1\big\}.             \tag{3}
$$
含 $k=0$。所有向量由[有隙径向级数](../copy/cylinder.md#严格有序的欧氏点)定义。$W_\chi$ 在 $\mathcal K_\chi$ 内，且约化 $D$，因为 $s^D$ 作用于 (3) 的每一项即把各半径乘 $s$，另有标量因子，$0<s<1$。

若 $X$ 有荷 $\chi$、支于单位盘的严格内侧并满足盘外的 (2)，则
$$
                         x_1(X)\perp W_\chi .                        \tag{4}
$$
先取互离且半径严格递增的点 $y_j\in\Pi$，$1<|y_1|<\cdots<|y_k|<R$。在每点附近取一枚小的平面磁窗，支在互离的有隙径向环中，各自有界截幅后相乘代入 (2)。在 $R$ 盘中读 $\ell_\chi$，用[有界环算子 (1)–(3)](annulus.md)，从外至内逐槽撤去截幅，最后把各窗送到点，得到
$$
               0=R^{d_\chi}\big\langle v_\chi,\,
                   R^{-D}Y(m_k,y_k)\cdots Y(m_1,y_1)x_1(X)\big\rangle .
$$
取[径向场伴随 (5)](../copy/cylinder.md#球面和正半径)，每枚磁场移到另一边，变为反演位置处的磁场乘非零正因子。故得 (4)。有一般包围盘时可先按伸缩归一。

## 带荷的平面词所张成的空间

记 $I=I_{\rm p}$ 为[时零单位圆反演](../fixed/inversion.md)。则
$$
       \boxed{\quad
       W_\chi=
       \begin{cases}
           \mathcal K_\chi,&\chi\ne\bar\chi,\\
           \mathcal K_\chi\cap\ker(I-1),&\chi=\bar\chi .
       \end{cases}
           \quad}                                                    \tag{5}
$$

先说明 $W_\chi$ 的正交投影 $P$ 与所有球面上 $n\in \Pi\cap S^2$ 处的 $Y(m,n)$ 在有限 $D$ 能带间对易。对 $0<s,t<1$，算子
$$
                       s^D Y(m,n)t^D
$$
有界，并将 (3) 的每个生成向量仍送入 (3) 的张成空间。确实先把原点表一同缩小，然后在比它们大的半径加这一枚磁点，再一起缩入开球。伴随也成立，因球面上的实色磁场径向自伴。所以 $P$ 与上式对易，再在两端各取有限带，利用 $P$ 与 $D$ 对易撤去两端的幂即可。


取球面实旋转 $R$ 使 $R\Pi=\{n_2=0\}$，在物理空间用其酉 $U_R$，见[球面转动](../copy/cylinder.md#生成元)。$P'=U_R P U_R^*$ 约化 $D$，且在共同群光滑域的两槽上与 $Y(m,n)$，$n_2=0$ 对易。这里从有限带到共同域只用[单位带之间的多项式界 (4)](../copy/cylinder.md#球面和正半径)。由[球面与实时间平面 (2)](../copy/euclidean.md#球面方向是同一实时间图上的类空点)，这些型包括实际时零的 $M(0,y,0)$，只差非零因子。

用 $e^{isD}$ 共轭，即得 $P'$ 与类时平面 $L=\{x_2=0\}$ 内所有实时间磁场的型对易。给出几何细节。用光坐标 $u=t+y,\ v=t-y$，$D=(H+C)/2$ 的实运动在两条实光轴上都把 $\arctan$ 坐标加上 $s/2$。从 $u=y_0,\ v=-y_0$ 出发，到任一有限的 $(u,v)$ 只须取
$$
          s=\arctan u+\arctan v,\qquad
          \arctan y_0=(\arctan u-\arctan v)/2 .
$$
整段无极点，由[点场的实群作用](../copy/covariant.md#结论)按初级磁场律得到型的结论。

对 $L$ 内的实 Gevrey 窗积分，$P'$ 与[真实类时限制场](../operator/timelike.md#实时间限制)强对易。为核对域的使用，该文的 $H$ 单位带及 Gevrey 整向量估计同样在全部物理荷上成立，输入只用[完整热板 (2)](../fixed/board.md#结论)。故闭包自伴，$H$ 有限带向量是核心。共同群光滑域对此限制场也是核心，因它在 $H$ 的每个固定阶图范数中稠密，而限制场有有限阶 $H$ 图界。稠密性可先作紧支实时间光滑卷积，再以共同群光滑向量逼近卷积前的向量。

在该域中用薄窗近似及闭算子强预解极限，物理闭包与[磁局部谱投影的提升](../fixed/lift.md#连通开区的单次压缩)一致。$P'$ 保持共同域，故型等式可沿此核心闭合。由[全类时平面的对易子 (2)](../operator/timelike.md#结论)，若 $\vartheta$ 是物理空间翻转 $x_2$ 的反射，
$$
             P'\in\operatorname{vN}(G,\vartheta),\qquad
             P\in\operatorname{vN}(G,U_R^*\vartheta U_R).
$$

在球面图，$U_R^*\vartheta U_R$ 反射 $n_0$，与 $I$ 的几何作用相同。确实
$n(y)=((|y|^2-1)/(1+|y|^2),2y/(1+|y|^2))$
满足 $n(y/|y|^2)=(-n_0(y),n_1(y),n_2(y))$。说明为何在完整物理空间上没有未定的反射。令 $S=I^*U_R^*\vartheta U_R$。它在磁空间恒等，由实际磁平面共形变换的乘法及[整面真迹生成](../clock/trace.md)即知，极点可删。取一只小盘使所用球面运动及反演全程避开极点，$S$ 把该盘代数送回自身，见[物理群的局部几何](../fixed/group.md#结论)。$S$ 与 $G$ 对易，因 $U_R$ 与群对易，$\vartheta$ 和 $I$ 各使群元取逆，见[楔反射](../hitting/collar.md#对称与几何变换)及[圆反演](../fixed/chartgroup.md)。由[一只盘的判据 (3)](../fixed/chartgroup.md#一只盘上的相对对易子)，$S$ 在每荷上为标量。仅此已经给 $P\in\operatorname{vN}(G,I)$，因为这些分荷标量都在 $\operatorname{vN}(G)$ 中。


实际上 $S=1$。$\vartheta$ 由格点空间镜反射实现而保正，$U_R$ 也保正，见[物理正锥](../fixed/cone.md#结论)及[真面反射](../cofinal/mirror.md)。$I$ 保正见[盘模与底态](swap.md#正制备的两边各读一次)。故逐荷标量均为一。又 $I v_\chi=v_{\bar\chi}$，因 $I=J_1\Theta$，$v_\chi$ 实且[模共轭的号](../fixed/fusion.md#结论)为正。反射保持 (3) 的整张平面词位置及实色标签。

若 $\chi\ne\bar\chi$，$I$ 把此荷送到不同荷，所以 $\operatorname{vN}(G,I)$ 压到该荷只能给标量。$P$ 保留 $v_\chi$，故保留整荷。若 $\chi=\bar\chi$，该代数在这荷只给 $I$ 偶、奇两块的标量。由于 $P$ 保留 $v_\chi$，它保留整个偶块。(3) 的向量全在偶块，故得 (5)。

## 排除一枚正制备的消失

回到 (4)。若 $\chi\ne\bar\chi$，立即有 $x_1(X)=0$。若 $\chi=\bar\chi$，由 (5) 得 $I x_1(X)=-x_1(X)$。$X$ 保正，故与真实面复共轭 $\Theta$ 对易。$\Theta$ 保持盘和真空，与 $\mathcal J$ 对易，因而
$$
           I x_1(X)=J_1\Theta x_1(X)=J_1x_1(X)=x_1(X^*).
$$
末式是 Tomita 关系。所以 $x_1(X+X^*)=0$。由 $\mathcal J$ 单射，$X\Omega=-X^*\Omega$。两边去掉负号都是非负向量，只能同时为零。两种情形都由真空分离得到 $X=0$。伸缩回任意包围盘，证明 (1)。
