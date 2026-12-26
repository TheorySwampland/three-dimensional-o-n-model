# 将大框中的酉作用留在小方片及大框外部

**研究推导，待复核。** 用[四孔的群](four.md)和[物理乘积坐标](product.md)的三维自由 XY、$\beta_\chi$、任一方差单位磁聚点及自由超滤。记 $\mathcal D(O)$ 为 $O$ 内有界紧支面片上磁乘子在 $\mathcal K_{\rm loc}$ 中生成的代数。$\mathcal D$ 是全平面的这份代数。用 $\mathcal R(O)$ 表开集 $O$ 中紧内有界坐标矩形的物理代数之并所生成的代数。$O^\eta$ 为最大范数下的开增厚。

## 结论

设开方框 $B$ 中有 $\mathcal D$ 的一枚酉 $U$ 满足
$$
      [U\mathcal R(O_1)U^*,\mathcal R(O_2)]=0
$$
对 $B$ 内任意两只闭包正离的紧内小方片成立。这里不要求 $U$ 支在 $B$ 内。若 $X_0$ 是开方片、$B_-$ 是开方框，
$$
               X_0^\eta\Subset B_-\Subset B,\qquad \eta>0 ,
$$
则有
$$
 \boxed{\quad U=U_0 U_1,\qquad
           U_0\in\mathcal D(X_0^\eta)\vee
                     \mathcal D(\Pi\setminus\overline{B_-}),\qquad
                U_1\in\mathcal D\cap\mathcal R(X_0)'.
       \quad}                                                       \tag{1}
$$
$U_0,U_1$ 都是酉。因而同时对 $U$ 及 $U^*$ 有
$$
       U\mathcal R(X_0)U^*
                  \subset\mathcal R(X_0^\eta)\vee
                                 \mathcal D(\Pi\setminus\overline{B_-}).
                                                                    \tag{2}
$$
这直接适用于[逐余面选择的任意特征标](four.md#由特征标得到的酉)。其中不要求这些特征标已与时空平移对易。

## 一只方片与围绕它的环

取同心方片 $X_0\Subset X\Subset X_+\Subset X_0^\eta$，另取 $B_-\Subset B_0\Subset B$，写
$$
                 Y=B_0\setminus X_+,\qquad
            Z=\Pi\setminus(X\cup Y)
                    =(X_+\setminus X)\cup B_0^c .
$$
在 $X,Y$ 外各加一圈 $V_X,V_Y$，带圈仍互有正距、紧含于 $B$。$V_Y$ 包括内沿和外沿的两道缓冲。取[有限格形的正则性](../cofinal/shape.md#投影不增加物理支撑)，使 $X\cup Z,Y\cup Z,Z$ 以及每个孔 $I=X,Y$ 用到的 $V_I,I\cup V_I$ 的角条件投影保持磁空间。各圈单独选，$V_I$ 对两个孔都含其周围固定正宽的完整带。所有这些条件可在严格余量内同时满足，逐个条件沿其所读区域严格扩大的方向选参，再用 Fubini 即可。

用原格记录 $x,y,z$ 和磁坐标 $a,b,c$ 如[两孔坐标](product.md#坐标)。原面律为 $p_n$，条件独立积为 $q_n$，$k_n=dp_n/dq_n$；极限为 $p,q,k$。仍有
$$
             q=p(dc)p_c^A(da)p_c^B(db),\qquad
                 [\sqrt{k_n}]\longleftrightarrow\sqrt{k}.
$$
确实[一端有界的条件振幅 (3)](../cofinal/collar.md#一端有界的面角振幅)给出两侧有界磁乘积的逼近。两侧联合生成全部磁事件域也可直接用[有限格形的乘子分解 (4)](../cofinal/shape.md#外部或有孔部分的局部磁乘子)和有界支撑磁函数的稠密性，每个充分小的片都只碰到一侧。其余单侧代表在 $\mathcal K_{\rm loc}$ 上的作用仍用[共同漏片的提升](../cofinal/open.md#一个共同的小开盒)。两端都含开方片，故任一端的物理制备作用在真空上都稠密。

## 不要求环的反向一致绝对连续

为明确处理有孔几何，这里给出[两孔定理](product.md)中不需反向一致绝对连续的证明。用 $\mathscr Q=L^2(q)$ 表有界单侧磁乘积的闭包，视为 $L^2(q_n)$ 超积的一部分。$\mathscr P=J\mathcal K_{\rm loc}$，$J$ 为乘 $\sqrt{k_n}$ 的换图。以 $P,Q$ 记这两个空间 $\mathscr P,\mathscr Q$ 的投影。通过两侧磁乘子，$QPQ$ 在 $\mathscr Q$ 上仍是某个 $0\le s\le1$ 的乘法。

对 $I=X,Y$，令 $T_I$ 为由 $V_I$ 上的角控制的投影，在 $I$ 上投到只给 $V_I$ 的条件密度平方根。它在给定 $z$ 的 $q_n$ 坐标中即投到
$$
                r_{I,n}=d_{I,n}^{-1/2},\qquad
             d_{I,n}=\frac{dp_n(dx_I\mid z)}{dp_n(dx_I\mid V_I)} ,
$$
其中 $x_X=x,x_Y=y$。每个 $r_{I,n}$ 在本槽对给定 $z$ 的概率为单位向量。对 $d_{I,n}$ 的每个有界连续截断都是本侧的磁函数。具体用 $I$ 作距离起点，在 $V_I$ 内取一份固定正宽度的带，给出 $V_I$ 真角，另一端只读 $Z\setminus V_I$。按[允许漏读的条件振幅](../cofinal/collar.md#一端有界的面角振幅)，其条件联合密度正是 $d_{I,n}$。在独立积下平方根有磁乘积逼近，联合律相对该积的熵有界。按[条件密度的磁性](../cofinal/reset.md#分离两侧条件密度的磁性)中的截断，上述有界连续函数在真边缘下属于磁空间。此处也可对 $r_{I,n}\wedge M$ 直接使用，零密度处赋值 $M$。

令 $r_I$ 是这些截断的递增极限。其在相应磁侧的条件二阶范数至多为一，且 $0<r_I<\infty$ 几乎处处。严格正由 $\sup_n E_p\log d_{I,n}<\infty$ 及对数负部有界推出，无穷排除由二阶界给出。没有要求 $r_I$ 的范数仍为一。对 $I=X$，在换图后写
$$
 \begin{aligned}
       JT_X\Omega &=g_X+v_X,\\
       g_X(a,b,c)&=r_X(a,c)\int r_X(a',c)
                            \sqrt{k(a',b,c)}\,dp_c^A(a') .
 \end{aligned}                                                      \tag{3}
$$
则 $g_X\in\mathscr Q$ 且几乎处处严格正，$v_X\perp\mathscr Q,\mathscr P$。$I=Y$ 时交换两槽。

详细地，先在 $JT_XJ^*$ 的输入槽把 $\sqrt{k_n}$ 换为有界乘积和。积分 $r_{X,n}$ 与有界因子时，截在 $M$ 所损失的一阶量由单位二阶界一致控制，给定 $z$ 的内积也有统一上界，故在二阶同样可传递。于是积分结果就是 (3) 中的内积，按逼近和收缩放开 $\sqrt{k_n}$。输出槽再对 $r_{X,n}$ 截断，所留部分在先送格距再送截断时收敛到 $g_X$。未保留的部分只在 $D_{X,n}(M)=\{r_{X,n}>M\}$ 上，二阶范数有界。其 $x,z$ 边缘概率至多为 $M^{-2}$，故对 $\mathscr Q$ 内任一固定向量，乘该指示后随 $M$ 趋大而趋零。对 $\mathscr P$ 也一样，因为该指示在原面只读 $x,z$，对 $Y$ 内量子制备真空后的向量可将指示移过制备，再用这类制备的稠密性。于是得到所称正交性。

还有 $\langle v_X,v_Y\rangle=0$。事实上 $D_{X,n}(M)$ 的指示与 $T_Y$ 对易，两者在 $z$ 上仅用乘子。故该指示作用到 $JT_Y\Omega$ 的二阶范数至多为 $1/M$，与 $v_X$ 的配对为零；$g_Y\in\mathscr Q$ 已同 $v_X$ 正交。

## 整个物理空间与两枚投影

$T_X$ 有一只包住控制圈的方框，$T_Y$ 全在该框的正距外部。故[同层乘法](../modular/duality.md#全部有限能量)给
$$
        \langle JT_X\Omega,JT_Y\Omega\rangle
               =\langle PJT_X\Omega,PJT_Y\Omega\rangle .
$$
按 (3) 和残量的正交性，得 $\int (1-s)g_X g_Y\,dq=0$，故 $s=1$。这就给 $\mathscr Q\subset\mathscr P$。反向按[无额外纤维](product.md#没有额外的纤维)证明，两端都可用各自内部的一只固定小开盒制备，故 $\mathscr Q=\mathscr P$。

在此空间上，$\mathcal D$ 已含 $a,c$ 和 $b,c$ 的全部乘子，故正好是 $L^\infty(q)$。按 (3) 的有界乘积计算，$T_X$ 的**物理压缩**逐个 $c$ 为 $|r_X\rangle\langle r_X|\otimes1$，$T_Y$ 为 $1\otimes|r_Y\rangle\langle r_Y|$。它们只须是正收缩，不要求压缩后仍为投影。小方片 $X$ 的物理读数按[单侧作用 (4)](product.md#两侧算子的作用)只作用 $a$ 并允许依赖 $c$。

## 相位的分解

令 $u(a,b,c)$ 为 $U$ 的模一函数。由[有限格形的小片生成 (1)](../cofinal/exterior.md#保留无穷远的一份因子)，在 $T_X,T_Y$ 的支撑保留正距和框内余量时，题设对易性给
$$
                          [U b(T_X) U^*,b(T_Y)]=0 .
$$
记号 $b(T)$ 表物理压缩。逐个 $c$ 比较两边的积分核，公共因子
$$
                   r_X(a,c)r_X(a',c)r_Y(b,c)r_Y(b',c)
$$
严格正。消去后得到
$$
              u(a,b,c)\overline{u(a',b,c)}
                    =u(a,b',c)\overline{u(a',b',c)}
                  \quad\text{几乎处处}.
$$
两边的核均平方可积，等式不涉及零测截面的指定值。故 $u=u_0(a,c)u_1(b,c)$，两份模一因子可测。可取可数稠密有界简单测试在 $b$ 上积分，选第一枚非零结果并归一化得 $u_0$，再按 $a$ 积分取出 $u_1$。$u_1$ 乘子与 $\mathcal R(X)$ 对易。$u_0$ 是 $Y^c=X_+\cup B_0^c$ 上的有界磁乘子，两块相隔正距。按[漏片乘子的物理强星逼近 (4)](../cofinal/shape.md#外部或有孔部分的局部磁乘子)，可取所有小片都在 $X_0^\eta$ 内或 $\Pi\setminus\overline{B_-}$ 内。因此 $u_0$ 的作用属于 (1) 右侧的代数，完成证明。
