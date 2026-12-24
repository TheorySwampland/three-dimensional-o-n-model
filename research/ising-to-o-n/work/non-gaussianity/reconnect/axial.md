# 同点三荷的正输运与二阶导数取点

**研究推导，待复核。** 在有限图上分别用一枚同色三荷以及一枚混色三荷作旋转。给出四分量的三种正核，它们在一个固定位置的同一斜率上分别量出三个相接区间，允许区间退化为单点。三分量能用最上面一段。最后给出[两张二荷表](../plateau/rotate.md)取点时的斜率分布。

## 有限图

取任意有限零场铁磁单位球面图，$N=3,4$。第一块 $A$ 为两根实轴 $X,Y$，第二块 $B$ 含 $Z$，四分量时再含 $W$。本页实坐标不乘 $\sqrt2$。给出全部 $r_i=X_i^2+Y_i^2$ 后以帽表条件均值，两个角图独立。取非负磁窗 $f$，$z=X+\mathrm iY$，$M=z_f$。用下列记号：
$$
 \begin{gathered}
 k_i=\widehat{X_i X_f},\quad l_i=\widehat{Z_i Z_f},\qquad
 a_i=\widehat{X_i Y_i X_f Y_f},\\
 C^A_{ij}=\widehat{X_i Y_i X_j Y_f},\qquad
 D^A_{ij}=\widehat{X_i Y_j X_f Y_f},\qquad
 P^A_{ij}=\tfrac1{24}\widehat{z_i^3\bar z_j\bar M^2}.
 \end{gathered}
$$
四分量时将 $(X,Y)$ 换成 $(Z,W)$ 得 $b_i,C^B,D^B,P^B$。本页的 $C^A,D^A$ 只含第一块，$D^A$ 是[两份无迹转动](../skew/double.md#有限图)中同名表的八分之一。$D^A$ 对称。各表均实且非负。实坐标词用逐轴符号或边展开，复词用平面角展开即可。

置
$$
     U_3(i)=\tfrac1{48}\widehat{z_i^3\bar M^3},\qquad
     U_2(i)=a_i l_i,\qquad
     U_1(i)=k_i b_i,\qquad
     U_0(i)=\tfrac1{48}\widehat{(Z_i+\mathrm iW_i)^3(Z_f-\mathrm iW_f)^3}.
$$
下标表示三根起始腿中给第一块的根数。三分量时只取 $U_3,U_2$。对任意光滑实函数 $\psi(r)$，固定 $i$ 有
$$
 \boxed{\begin{aligned}
   \mathbb E[(U_3(i)-U_2(i))\psi]
       &=\mathbb E\sum_j P^A_{ij} l_j\,\partial_j\psi,\\
   \mathbb E[(U_2(i)-U_1(i))\psi]
       &=2\mathbb E\sum_j C^A_{ij}D^B_{ij}\,\partial_j\psi
         =2\mathbb E\sum_j D^A_{ij}C^B_{ij}\,\partial_j\psi,\\
   \mathbb E[(U_1(i)-U_0(i))\psi]
       &=\mathbb E\sum_j k_j P^B_{ij}\,\partial_j\psi .
 \end{aligned}}                                                      \tag{1}
$$
第一行也适用于三分量。特别以 $\psi=1$ 得到各个非负标记的总质量相同，记为 $t_i$。有 $t_i>0$ 时用 $\pi_l^i=U_l(i)\,d\mathbb P/t_i$ 表示相应概率。

为证首式，取 $\mathcal R X=Z,\ \mathcal R Z=-X$，置 $V_i=Y_i(X_i^2-Y_i^2/3)=\operatorname{Im}(z_i^3)/3$。对 $V_i X_fY_f Z_f\,\psi$ 作全图旋转分部。打在 $V_i$ 上得 $2U_2(i)$。打在磁窗上得 $-2U_3(i)$，因为
$$
       \widehat{V_iY_f}=0,\qquad
       \widehat{V_i X_f^2 Y_f}=\tfrac1{24}\widehat{z_i^3\bar M^3}.
$$

这里用 $X_f^2Y_f=(\operatorname{Im} M^3+|M|^2Y_f)/4$ 和第一块的共同转角。打在 $\psi$ 上时，$\mathcal Rr_j=2X_jZ_j$，且
$\widehat{V_i X_j X_f Y_f}=P^A_{ij}$，同样由全角平均得到。各项合并后除以二。第三行只须对换块，以 $1-r$ 代 $r$。

中间一行改用 $\mathcal R X=W,\ \mathcal R W=-X$。对
$$
       X_i Y_i Z_i W_fY_fZ_f\,\psi,\qquad
               W_i Y_i Z_i X_fY_fZ_f\,\psi
$$
各作一次旋转分部。前六腿的导数在两式都给 $U_1(i)-U_2(i)$。导数打在 $\psi$ 上时，第一式在 $i$ 留下第一块两根腿、第二块一根，$j$ 各添一根，恰得 $2C^A_{ij}D^B_{ij}$。另一式给 $2D^A_{ij}C^B_{ij}$。这里没有在 $i$ 放第四根腿。

## 纯块三荷的斜率

采用[真三荷的磁投影假设](../arrival/triplearm.md#假设与结论)，即三维最近邻、偶周期磁化率端点 $\beta_*$、W 及所引页的可积二荷牛顿纪录、三荷内向界和正投影。先取热力学极限。取未增边情形，$f$ 用该页相应的磁窗单位，位于取点紧盒 $K$ 的三坐标远正侧，$p_f$ 在 $K$ 有正下界。取[三臂起点的凸恢复](../arrival/triplelabel.md)及从另一块开始的补函数，均按同一正上包络 $w_i$ 表示为 $\mathcal F,\mathcal F'$，记
$$
        S_i=\partial_i\mathcal F/w_i,\qquad
                 S'_i=\partial_i\mathcal F'/w_i .
$$
在 $i/R\in K$ 处要求 $w_i>0$。两份斜率均在 $[0,1]$ 中，且逐坐标不减。

在四分量，对两份恢复可以选不同的平滑核。写 $\theta,\theta'$ 为分别从 $A,B$ 出发的[三臂系数 (5)](../arrival/triplelabel.md#极点附近的损失比)。则沿该页取限次序，下列各行在对应概率下二阶收敛，统一于 $i/R\in K$：
$$
    \begin{array}{c|cccc}
             &\pi_3^i&\pi_2^i&\pi_1^i&\pi_0^i\\ \hline
          S_i&1&\theta&0&0\\
         S'_i&1&1&1-\theta'&0
    \end{array}                                                        \tag{2}
$$
三分量取前两列。中间两列在相应维数直接由三臂梯度结论得到，取条件期望只用到 $S_i,S'_i$ 皆是振幅读数。

说明第一列。纯块三荷下[振幅极限 (1)](../arrival/triplearm.md#假设与结论)照旧成立，三条独立布朗臂的系数都取第一块的值。确实在[单端多项式 (1)](../replica/pole.md#结论)中直接用 $z_i^3$，三枚远端都用共轭色。每次插入第一块的平方和时，二次型在这一平面是标量，故沿着腿传递同一复色，直至接上共轭端。起点的腿彼此配对为零，凡从起点经过任意多个二次插入再回到起点的链也为零。余下只有三条到达远端的路径和闭圈，三枚远端的排列数由 $t_i$ 消去。于是按[三臂的时间排序](../arrival/triplearm.md#高斯公式中的路径)，得到所述三条同系数路径。

这一步允许振幅测试经过取点附近。具体按[反射与移动负侧测试](../arrival/triplearm.md#一组反射界)的证明，近点小盒的高矩上界仅使用三荷矩形反射界及普通侧的真实振幅矩，两者均不变。移动负侧时需要固定侧反射平方中的非负测度，以便把多枚振幅窗按 Hölder 分开。此处给定 $r$ 即可，因为该权中各三荷为 $z^3$ 或其共轭，普通磁窗也是同一平面内的正负复色和非负位置权，条件角积分由正系数展开非负。故同样可先丢去过取点的薄层，在分开的各侧沿空带作解析延拓，再恢复薄层。这里没有要求纯块三荷在给定各**单轴**绝对值后仍非负。由上述三条同系数路径，按[起点的乘子](../arrival/triplelabel.md#起点处的导数)取三根第一块的值，得到第一列。最后一列由交换两块同理。

## 三荷给出的三段

记 $K_{3,ij}=P^A_{ij}l_j$，$K_{2,ij}$ 为 $2C^A_{ij}D^B_{ij}$ 或 $2D^A_{ij}C^B_{ij}$，$K_{1,ij}=k_jP^B_{ij}$。表的下标按 (1) 的左端位置标定。用 $(s_l,s'_l)$ 表 (2) 的第 $l$ 号取值。对 $l=3,2,1$ 及任意连续实函数 $g$ 有
$$
 \boxed{\begin{aligned}
     t_i^{-1}\mathbb E\sum_j K_{l,ij}\,
                         \partial_j S_i\, g(S_i)
                   &\longrightarrow\int_{s_{l-1}}^{s_l}g(t)\,dt,\\
     t_i^{-1}\mathbb E\sum_j K_{l,ij}\,
                         \partial_j S'_i\, g(S'_i)
                   &\longrightarrow\int_{s'_{l-1}}^{s'_l}g(t)\,dt .
 \end{aligned}}                                                      \tag{3}
$$

其中三分量只用 $l=3$。把 $g$ 的原函数作用在相应斜率，代入 (1) 就是 (3)。各测度都非负，且 $\partial_j S_i=w_i^{-1}\partial_{ij}\mathcal F$。例如第一份恢复给出的三段从上到下是 $[\theta,1]$、$[0,\theta]$ 和空段。

还可同时看两个斜率。把 (3) 中两行的正测度都推到 $(S_i,S'_i)$，记任意共同弱极限为 $\mu_l,\mu'_l$。则两者都支于
$$
                  [s_{l-1},s_l]\times[s'_{l-1},s'_l].
$$
确实任意光滑 $G$ 都有
$$
     \int\partial_1 G\,d\mu_l+\int\partial_2 G\,d\mu'_l
                   =G(s_l,s'_l)-G(s_{l-1},s'_{l-1}).
$$
取 $G(x,y)=x g(y)$，$g$ 光滑且支撑避开第二个区间，(3) 第二式使第二项消失，于是 $\mu_l$ 的第二坐标也不能在界外。另一份同理。特别 $l=3$ 时，$\mu'_3$ 为零而 $\mu_3$ 正是 $[\theta,1]\times\{1\}$ 上的长度。此处 $K_{3,ij}$ 每个位置均为真的同色三荷，证明没有将它用两枚同色振幅的乘积替换。

## 二荷与磁极点

这一节只用四分量的[磁极点图列](../arrival/polemode.md)，不需额外的三荷假设。使用该处磁窗 $f$ 和张量权 $w_i$，取[两根腿的梯度](../arrival/gradient.md#结论)及其互补版本。两根腿下两份斜率给出的取值相同。仍以 $\mathcal F,S$ 记任一份，零权点的相应导数均为零。令 $c=1/2$，用 $L^A,L^B$ 表[两张输运表](../plateau/rotate.md#一次旋转给两张表)中原来的 $L,L^B$，即
$$
        L^A_{ij}=2D^A_{ij}\widehat{Z_i Z_j},\qquad
              L^B_{ij}=2D^B_{ij}\widehat{X_i X_j}.
$$
则对连续的 $g$，
$$
 \boxed{\begin{aligned}
          \mathbb E\sum_{ij} L^A_{ij}\partial_{ij}\mathcal F\,g(S_i)
                         &\longrightarrow \int_c^1 g(t)\,dt,\\
          \mathbb E\sum_{ij} L^B_{ij}\partial_{ij}\mathcal F\,g(S_i)
                         &\longrightarrow \int_0^c g(t)\,dt,\\
          \mathbb E\sum_{ij} D^A_{ij}D^B_{ij}\partial_{ij}\mathcal F
                         &\longrightarrow0 .
 \end{aligned}}                                                      \tag{4}
$$
前两行可同时换成 $S_j$，由核及 Hessian 对称即知。另将 $L^A,L^B$ 改成所引页的非对称表 $C,C^B$，保留 $S_i$，相应结果不变。

确实写 $m_i=k_i l_i$。两张输运式分别用 $a_i-m_i,m_i-b_i$，选测试 $w_i$ 乘 $g$ 的原函数作用在 $S_i$ 上。按[三个总量 (2)](../plateau/portion.md#消去比例里的角度随机性)，三份标记的加权总质量的均值都趋一。再用两根腿的梯度结论给出前两行。

末行用[两份无迹转动 (1)](../skew/double.md#有限图)的第一式，取 $h_i=\partial_i\mathcal F=w_iS_i$。以 $d_i=\widehat{X_i X_f |M|^2}$ 和相应的 $d'_i$ 表示该页的三次量，得到
$$
    8\mathbb E\sum_{ij}D^A_{ij}D^B_{ij}\partial_{ij}\mathcal F
      =\mathbb E\sum_i w_iS_i(d_i l_i-k_i d'_i)
      =\mathbb E\sum_i w_i S_i m_i(R_A-R_B)+o(1).
$$
这里 $R_A=\widehat{|M|^2}$，$R_B$ 同理，最后一步用该页 (3)。右边可将 $S_i$ 换成 $c$，由两根腿的梯度和加权总量高矩即得。剩余均值由整组对换严格为零。所有 $D^A_{ij}D^B_{ij}\partial_{ij}\mathcal F$ 逐项非负，因此还可逐位置乘任意有界系数。此结论没有把按二阶导数取权的和改成按 $w_iw_j$ 取权的和。
