# 标量后出现的横向一阶项

**保球相对复形，待复核。** 取[先去旋转的四形式 (3)](../rayleigh/cartan.md#保球子群的四个分量)及[相对二次式 (2)](twist.md#相对二形式)。本页在真实读数上消去一枚标量反演产生的二次对称项，分离出其中的两次横向导数。没有假定读数已经投到球外点态。

## 约定与一个代数式

用 $L_0=-D$、$L_i=C_i$ 表横向生成元，$B_i$ 是三个推进，$M_i$ 是绕轴的转动。于是
$$
      [B_i,L_0]=L_i,\qquad [B_i,L_j]=\delta_{ij}L_0.
$$
令 $\mathcal C=\sum_i(B_i^2-M_i^2)$，在 $K=SO(3)$ 不变标量上也记 $\Delta=\sum B_i^2$。输入都是[光滑读数](../rayleigh/cartan.md#读数和支撑)，也可对只含有限次群微分的恒等式使用分布系数。记
$$
  \begin{aligned}
      (\nabla f)_i&=B_i f,\qquad \operatorname{div}v=\sum_i B_i v_i,\\
      (C v)_i&=\sum_{j,k}\epsilon_{ijk} B_j v_k,\qquad
      (G v)_{ij}=(B_i v_j+B_j v_i)/2
                              -\delta_{ij}\operatorname{div}v/3,\\
      S Q&=\operatorname{Sym}\operatorname{curl} Q .
  \end{aligned}
$$
此处 $C$ 只表向量旋度，$Q$ 对称无迹。向量及张量均取 $K$ 等变的分量，故 $\mathcal C$ 在其上分别为 $\sum B_i^2+2$ 和 $\sum B_i^2+6$。取实值 $K$ 不变标量 $u$，记 $Lu=(L_i u)_i$。

有
$$
 \boxed{\qquad S G=\tfrac12 G C,\qquad
           (C^2+4) C L u=C L(3-\Delta)u .\qquad}                  \tag{1}
$$
对等变槽，$C$ 及 $2S$ 分别就是相应槽上 $-\sum_i B_i M_i$，因为 $M_i$ 在各张量指标上按转动矩阵的负值作用。这个二次式与全部 $B_j,M_j$ 交换，直接用括号展开即可。由此得首式。又
$$
     C\nabla=0,\qquad C^2 v=\nabla\operatorname{div}v-\mathcal C v .
$$
确实首式在标量上只剩转动。次式中交换两枚推进给
$\sum_j[B_j,B_i]v_j=-2v_i$，即为旋转 Casimir 的修正。故 $C^3=-C\mathcal C$。展开横向微分的交换子，
$$
        \mathcal C Lu=L(\Delta+3)u+2L_0\nabla u,\qquad
          C(L_0\nabla u)=-C Lu .
$$
第二项利用 $C\nabla u=0$ 后只留 $\epsilon_{ijk}L_j B_k u$。合并即得 (1)。

若 $u=(3-\Delta)w$，则
$$
              v_*=iLu+(2C-i C^2)Lw,\qquad
                   (C/2-i)v_*=Lu .                                \tag{2}
$$
第一项给 $Lu+i C Lu/2$，第二项按 (1) 给 $-i C Lu/2$。若 $(3-\Delta)w$ 只近似 $u$，误差就是
$i C L[u-(3-\Delta)w]/2$。

## 二次右逆的这一部分

设相对二次项 $Y$ 的一个来源是对 $(2,1)$ 余链
$$
           \beta_{i,0}=B_i u,\qquad
           \beta_{i,j}=\delta_{ij}u
$$
作 $d_M$。$i$ 是前两个推进槽用体积元对偶后的一维指标，逗号右方为 $\mathfrak m$ 协指标。于是
$$
   Y_{i,0j}=\delta_{ij}L_0 u-L_j B_i u,\qquad
       Y_{i,jl}=\delta_{il} L_j u-\delta_{ij} L_l u .
$$
按[二次扭曲的同构](twist.md#相对二形式)编码，任意横向二形式 $F$ 送到
$\tfrac12\sum_{j,l}\epsilon_{ajl} F_{jl}+i F_{0a}$，因推进在两份实三向量上分别作 $-e_i\times$ 乘第二份、$e_i\times$ 乘第一份。故
$$
    Y_{ia}=\sum_j\epsilon_{iaj}L_j u
                 +i(2\delta_{ia}L_0 u-B_i L_a u).
$$
记 $I f+Q$ 为其对称部分，$Q$ 无迹。则
$$
      f=i(2 L_0 u-\operatorname{div}Lu/3),\qquad Q=-i G Lu.
$$
取相对一次的复矩阵
$$
          X=\frac{1}{2i}I f-iG v_* .
$$
由 (1)–(2) 得
$$
         \operatorname{Sym}d_H X=I f+Q.
$$
这里 $d_H$ 输入的横向次数为二，故按
$\operatorname{curl}X+i(I\operatorname{tr}X-X^{\mathsf t})$ 计算。余下的反对称部分需要合并其它来源后再用闭合，不能将这份 $Y$ 单独当作闭合项。

展开得到一个实矩阵与修正项，
$$
 \boxed{\begin{aligned}
   X^0_{ia}&=\tfrac12(B_i L_a+B_a L_i)u
                    +\delta_{ia}\big(L_0 u-\tfrac12\operatorname{div}Lu\big),\\
   X-X^0&=-iG(2-iC)C Lw .
 \end{aligned}}                                                     \tag{3}
$$
特别对 $X^0$ 再取 $d_M$，横向只在时间和两空间位组成的三槽上，以及三个空间位组成的三槽上有值。前者用 $\epsilon$ 对偶后为 $-L_0 X^0_{ia}$，后者为 $-\sum_a L_a X^0_{ia}$。负号是已有一个推进槽。前者的横向两对角之差只涉及
$$
                    -L_0(B_1 L_1-B_2 L_2)u .
$$
这一项可能含两次代价大的横向微分。修正项中的首枚横向导数有以下额外消去。

## 径向核的转动

取 $K$ 不变标量 $f_0$，$a_r=\exp(r B_3)$，$n=ke_3$。写
$$
       R_\delta f_0=\int_0^\infty 4\pi\sinh^2 r\,\delta(r)
                   \int_K U_{k a_r} f_0\,dk\,dr .
$$
先令 $\delta$ 为光滑紧支于 $r>1$ 的实函数。由左移积分核并微分径向距离，
$$
      B_j R_\delta f_0
         =-\int 4\pi\sinh^2 r\,\delta'(r)
                       \int_K n_j U_{k a_r} f_0\,dk\,dr .
$$
这只用双曲体积不变及移动起点 $o$ 沿 $e_j$ 时距离导数为 $-n_j$。故在 $C L R_\delta f_0$ 中用
$\sum_{j,l}\epsilon_{ijl} B_j L_l=\sum_{j,l}\epsilon_{ijl} L_l B_j$
后，所余的横向方向是 $L_{e_i\times n}$，与 $n$ 正交。它与沿 $n$ 的推进交换，因此
$$
   (C L R_\delta f_0)_i
       =-\int 4\pi\sinh^2 r\,\delta'(r)
                 \int_K U_{k a_r}
                       L_{k^{-1}e_i\times e_3} f_0\,dk\,dr .        \tag{4}
$$
没有 $e^r$ 因子。

具体地，令
$$
     r_\lambda(t)=\frac{e^{-\sqrt{1+\lambda}\,t}}{4\pi\sinh t},
       \qquad u=R_{r_3}f_0,\qquad
                w=R_{t r_3(t)/4}f_0 .
$$
则 $(3-\Delta)u=f_0$、$(3-\Delta)w=u$。这是因为径向 Laplace 为
$\partial_t^2+2\coth t\,\partial_t$，$\lambda-\Delta$ 在原点以外消去 $r_\lambda$，零点的向外负通量趋于一。第二式是对 $\lambda$ 取负导数。有限半径截断时若用同一径向截断修改这两核，只多截断区的导数项。

给 $f_0$ 及其足够多固定阶群导数以 $L^p$ 界，$1<p<\infty$。断言 $C Lw$ 施任意固定阶 $\mathfrak h$ 导数，再施至多一阶 $\mathfrak m$ 导数，所得 $L^p$ 范数均至多常数乘输入的有限阶相应上界。把核在 $r>T$ 处平滑截掉时，此项误差至多是该上界再乘 $C e^{-c_pT}$。这里按径向固定宽度截断，$T>3$。靠近原点部分用绝对可积核，全部导数转到 $f_0$ 上即可。远端先分成固定宽度的光滑层。按 (4)，第 $t$ 层的核连体积至多 $C(1+t)e^{-t}$，任意固定次坐标导数同阶。$\mathfrak h$ 的左作用可先转到 $H$ 上的卷积核，代价不变。具体可补全右 $K$ 积分，用右端旋转矩阵同时转动输入的固定有限个分量。对 $k a_r l,\ r>1$ 作左微分，径向速度有界，两端转动的系数由固定方向的正交分解及 $\coth r,1/\sinh r$ 给出。这可由
$$
       \operatorname{Ad}_{a_{-r}} M_{e_3\times e_j}
            =\cosh r\, M_{e_3\times e_j}+\sinh r\,B_j
                    \qquad(j=1,2)
$$
直接解出。各阶所留角函数只用固定次数转动矩阵的乘积。最后一枚横向微分转到 $f_0$ 上至多付 $C e^t$。

为求和，还需角平均的一个正指数。任意固定有限组 $K$ 型两侧投影 $P_1,P_2$ 和居中输入满足
$$
            \|P_1 U_{a_r} P_2\|_{p\to p}\le C e^{-c_p r}.           \tag{5}
$$
这里 $K=SO(3)$。沿[真场的偶部推进](../screening/boost.md#固定长度的平均)的证明，把初始矩阵元指数取为[真实场的磁窗界 (4)](action.md#稠密测试的矩阵元)中的任意充分小正数 $\eta<1$。$H$ 的距离等于其嵌入 $G$ 后的距离，因 $a_r$ 是沿过双曲基点的一条测地线推进。中间角改成 $S^2$ 首坐标，于是 $(1+\min(X,0))^{-\eta}$ 仍可积。二阶下对算子乘其伴随再取任意次幂，所有 $K$ 型核可用固定倍 Haar 测度上盖。双曲余弦公式逐次积分给稠密向量矩阵元的 $2m$ 次幂界 $C_f(Ce^{-\eta r})^{2m}$，自伴谱定理再给二阶算子界。其余 $p$ 用一阶、无穷阶一致界插值。居中投影可先加到两端。这里各项中的最终一阶输入导数都有均值零，因为真场群作用保测。

(4) 下一枚横向微分只多固定次数旋转矩阵，右端输入是由固定阶群导数所得的有限组 $K$ 型。于是 (5) 给出所说的截尾估计。相同方法用于截断后 $u-(3-\Delta)w$ 的 $C L$，因其核只在截断层而同阶。这个估计未替 (3) 中 $X^0$ 上的第二枚横向微分付费，也没有处理任意对称无迹输入的二次逆。
