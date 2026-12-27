# 四维双曲空间的标量与向量逆

**固定共形聚点上的推导，待复核。** 接[最低紧群型的谱界](gap.md)。本页在 $\mathcal K=SO(4)$ 的标量、标准四向量上求全群二次中心元 $-C$ 的逆。核的径向密度含体积，标量为 $O(1)$，向量为 $O(e^r)$。真场偶部的矩阵元指数 $2\Delta>1$ 使两者都可直接使用。最后还要将这样的核用于其它紧型以及局部四形式。

## 记号与核的范围

令 $G=SO_0(4,1)$，$A_i$，$1\le i\le4$，为[四枚单位推进](gap.md#谱投影和紧群型)，$a_r=\exp(r A_4)$。写 $V$ 为普通真场居中偶部的作用。取 $o=e_0$，用
$$
        x=k a_r o=(\cosh r,n\sinh r),\qquad n=k e_4
$$
表示双曲四空间，$dV(x)=\sinh^3 r\,dr\,dS(n)$，$S^3$ 的面积为 $2\pi^2$。写 $a=\sinh r,\ b=\coth r$，下文 $a$ 不作谱常数。所有紧群积分用概率归一。

对一组 $\mathcal K$ 等变向量 $v=(v_i)$，约定
$$
          V_k v_i=\sum_j k_{ji}v_j,\qquad
        (\nabla f)_i=A_i f,\qquad \operatorname{div} v=\sum_i A_i v_i .
$$
$\nabla$ 只对 $\mathcal K$ 标量使用。$R_0,R_1$ 分别表 $-C$ 在标量、标准向量上的逆。由[联合谱 (9)](gap.md#联合谱的进一步限制)，在这两种型中只有最低型 $n=0,1$。确实它们都含 $K=SO(3)$ 固定向量，按该页最低型作谱窗口限制即可。故 $-C$ 至少为 $2\Delta(3-2\Delta)-2>0$。$\nabla,\operatorname{div}$ 与相应的 $R$ 交换。可以先在有界联合谱窗口，再按运动导数取极限。

## 两份公式

对紧群标量 $f$，
$$
         \boxed{\quad
               R_0 f=\int_0^\infty
                 \left(a^3\int_r^\infty \frac{dt}{\sinh^3 t}\right)
                                    \int_{\mathcal K} V_{ka_r} f\,dk\,dr .
          \quad}                                                   \tag{1}
$$
对无散度的标准向量，
$$
   \boxed{\quad
      (R_1v)_i=\int_0^\infty \sinh r
               \int_{\mathcal K}\sum_{j=1}^3 k_{ij}V_{k a_r}v_j\,dk\,dr .
       \quad}                                                       \tag{2}
$$
这里 $i$ 从一到四，$j$ 只取三枚与推进正交的方向。对一般向量，令 $z=\operatorname{div} v,\ v^\circ=v+\nabla R_0 z$，则
$$
              R_1v=R_1 v^\circ-\nabla R_0^2 z .                    \tag{3}
$$
确实 $\operatorname{div}\nabla R_0 z=-z$，再用中心元与生成元交换。

两份积分的角平均后均有[固定转动型的指数衰减](../screening/boost.md#固定长度的平均)，因为输入、输出和角权只用有限个 $\mathcal K$ 型。按普通二阶算子范数计，$r>T$ 部分至多为 $C e^{-(2\Delta-1)T}$。对 (1)，若 $w=R_0 f$，则 $x=h o\mapsto V_h w$ 的双曲 Laplace 是 $V_h C w=-V_h f$。在 $o$ 用径向 Green 核
$(2\pi^2)^{-1}\int_r^\infty(\sinh t)^{-3}dt$
即得 (1)，零点处负通量为一。在半径 $R$ 作分部的边项只读 $w$ 及其径向导数在固定角型上的矩阵元。核及导数乘面积有界，故边项趋零。亦可先在有界联合谱中计算。


## 无散度向量的径向分量

对 $w=R_1v$，在 $x=h o$ 的平行标架 $h e_j$ 中置场分量为 $V_h w_j$，由等变性它与右端标架的选择无关。此向量场的散度为 $V_h\operatorname{div} w$，其联络 Laplace 加三为 $V_h C w$。因为在基点沿四条测地线用平行标架微分给 $\sum_j A_j^2$，而 $\mathcal L$ 在标准型上为三。无散度 $v$ 给无散度 $w$。

令
$$
   \begin{aligned}
       F_i(r;w)&=4\int_{\mathcal K} n_i V_{ka_r} w_4\,dk,\\
       G_i(r;w)&=4\int_{\mathcal K}
                     \sum_{j=1}^3 k_{ij} V_{ka_r} w_j\,dk .
   \end{aligned}
$$
$F_i(0;w)=w_i$，它对 $r$ 为偶。将径向、单位切向分量写成 $u,U$。散度方程为
$u'+3b u+a^{-1}\operatorname{div}_{S^3} U=0$。乘 $4n_i$ 后球面积分，在角上分部得
$$
                   F_i'+3 b F_i=a^{-1}G_i .                        \tag{4}
$$
联络 Laplace 的径向分量为
$$
     u''+3b u'+a^{-2}\Delta_{S^3}u-3 b^2u
                       -2b a^{-1}\operatorname{div}_{S^3}U .
$$
确实取沿径向平行的单位球面标架 $E_j$，在待算角点取球面联络为零。此时 $\nabla_{E_j}\partial_r=b E_j,\ \nabla_{E_j}E_l=-b\delta_{jl}\partial_r$，分别微分两次并扣掉 $\nabla_{\nabla_{E_j}E_j}$ 即得。用散度方程，取一次球谐后 $\Delta_{S^3}n_i=-3 n_i$，故
$$
       (\partial_r^2+5b\partial_r+6)F_i(r;w)=-F_i(r;v).            \tag{5}
$$


在 (5) 中使用 $\cosh r/(4\sinh^4r)$，它在正轴解齐次式，零点处负导数乘 $\sinh^5r$ 的极限为一。无穷远边项须控制 $e^{2r}$ 倍的 $F_i,F_i'$。对 $w$ 先用 (4) 得
$$
       F_i(r;w)=\frac1{\sinh^3 r}
                       \int_0^r \sinh^2 t\,G_i(t;w)\,dt.
$$
$G_i$ 的二阶范数至多 $C e^{-2\Delta r}\|w\|_2$，所以 $F_i,F_i'$ 的尾均为 $O(e^{-(1+2\Delta)r})\|w\|_2$，已够。径向分部再对 $v$ 用 (4)，
$$
 \begin{aligned}
    w_i
       &=\frac14\int_0^\infty \cosh r\,\sinh r\,F_i(r;v)\,dr\\
       &=\frac14\int_0^\infty \sinh^2 t\,G_i(t;v)
                    \left(\int_t^\infty\frac{\cosh r}{\sinh^2 r}\,dr\right)dt
         =\frac14\int_0^\infty \sinh t\,G_i(t;v)\,dt .
 \end{aligned}
$$
这些换序在角平均后绝对收敛。这证明了 (2)。


## 一层群积分及固定阶导数

把 (1)–(3) 的结果写成从有限组紧型输入到有限组紧型输出的算子，允许在两端附加有限枚群微分、紧型投影。它可分成下列两部分。

* 群紧集上的有限变差积分，施至多固定阶导数，导数可落在输入。
* 写成 $k a_r l$ 的群积分，$r\ge1$，含径向体积的核和所需固定阶导数都是 $O((1+r)^C e^r)$，角变量 $k,l\in\mathcal K$ 各自只有有限转动型。这里的群微分已转到核上，无需再对远处移动后的读数施导数。

具体证明先把各个角平均补上右端 $l$，以右端的转动矩阵吸收输入的变化。固定远端分割后，(1) 的核相对于 Haar 体积为 $O(e^{-3r})$，(2) 为 $O(e^{-2r})$。在 $r\ge1$，固定阶左右群微分仍保持该界。确实双侧极坐标的径向导数有界，每个垂直于推进的生成元对应角速度是 $\coth r$ 和 $1/\sinh r$ 乘转动矩阵系数，来自 $\operatorname{Ad}_{a_r}$ 在该生成元及相应转动组成的平面上的双曲矩阵。各阶导数仍有界。等价计算见[三维双曲空间中的角速度](../screening/green.md#横向两次的矩阵元)，只多一枚正交方向。

(3) 中两份标量核相乘或向量核后接标量核时，至多有一份 $e^{-2r}$ 的 Haar 核，其余都有 $e^{-3r}$。这两类核相卷积后仍有上述远端上盖。说明对非紧支卷积的取法。令 $d(r,t,\omega)$ 为两段长度 $r,t$ 合成的距离，夹角按三球面平均。对 $a_0=2,3$，由
$\cosh d=\cosh(r-t)+(1+\omega_4)\sinh r\sinh t$
及 $\omega_4$ 在 $-1$ 附近的密度阶数 $1/2$ 得
$$
       \int e^{-a_0d(r,t,\omega)}d\omega
                 \le C e^{-3\min(r,t)} e^{-a_0|r-t|}.
$$
当两长度均大于一时，直接令 $v=e^{2\min(r,t)}(1+\omega_4)$，剩余积分由 $\int_0^\infty v^{1/2}(1+v)^{-a_0}dv$ 控制。小长度用三角不等式。


固定输出距离 $r$，让标量核对应的积分距离为 $t$，则该核及体积给 $C(1+t)^C$。将上式用于另一核，分 $t<r$ 和 $t\ge r$ 两段积分，给 $C(1+r)^C e^{-a_0 r}$。两端的群微分可分别给两枚核，中间的微分也可先移给相邻的远核。若有紧支因子，一切有限次微分可放到紧支积分内，含远因子的卷积则可通过有界共轭矩阵移给远核。若全为紧支，即留下第一类积分。输出及输入的转动型限定了卷积两端的角型，投影在核上可显式实现。

为核实重排，把各远核先光滑截断。由前述界，其卷积在每个固定群元处绝对收敛，有同一远端上盖。与两端有限转动型的矩阵元配对，再乘 $e^{-2\Delta r}$，对含体积的 $C(1+r)^C e^r$ 可积，故收敛到所述一层积分。逐核先取极限也给 (1)–(3)，因为角平均后的尾在二阶算子范数按 $O((1+r)^C e^{-(2\Delta-1)r})$ 控制。任意固定阶导数下，先对近核多留固定阶输入微分，远核用导数移核法逐次取极限即可。

这说明此处的 $\nabla R_0$ 不会在后接的远核中多付一枚 $e^r$。但本页的表示仍有紧支部分，两端的表示向量也可能依赖原读数。对跨越一张固定真面的估计须另算支撑和微分费用。
