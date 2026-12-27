# 六枚近磁腿与无振幅条件的三色通量

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度的周期热力学极限 $\nu$。假设 W，取[宽纪录的分离极限](../frame/rigid.md#分离词)。这里不限制 $R c(1/R)$。将[三色的一枚真边](wedge.md)改在闭壳上求和，另有一根磁端也在壳内。读数恰好是两枚异色磁腿的反对称二差。

## 一步为零，固定比例后靠拢有正范数

记 $X_R(u)=\sqrt{2/g_R}\,s_u$，这里 $u$ 为格点。$G$ 为相应的磁核，写成
$$
       G(x)=\int Y_m(x)\,d\mu(m),\qquad
          Y_m(x)=e^{-m|x|}/(4\pi|x|)\quad(x\ne0).
$$
用 $u\wedge v=u^3v^2-u^2v^3$。定义
$$
 \begin{aligned}
    D_{R,l} X_R(0)
        &=\frac{R^2}{l^2}\sum_{|e|=1}
                              [X_R(le)-X_R(0)],\\
    A_{R,l}&=X_R(0)\wedge D_{R,l}X_R(0),\qquad
                A_R[r]=A_{R,\lfloor rR\rfloor}.
 \end{aligned}
$$
取 $a>0$，以 $\Pi_R$ 表给定整张格点面 $u_1=\lfloor aR\rfloor$ 的条件期望。$r,s$ 为小于 $a/8$ 的固定正数。则
$$
  \boxed{\begin{gathered}
          \Pi_R A_{R,1}=0,\\
    \limsup_R\|\Pi_R(A_R[r]-A_R[s])\|_2\le C_a(r^2+s^2),\\
   \lim_{r\downarrow0}\lim_R\|\Pi_R A_R[r]\|_2^2
       =2\big[G\Delta^2G-(\Delta G)^2\big](2ae_1)\\
       =\iint (m^2-n^2)^2
               Y_m(2ae_1)Y_n(2ae_1)\,d\mu(m)d\mu(n).
    \end{gathered}}                                                 \tag{1}
$$
第一式只须真面与原点不同。末式严格正恰当质量谱有至少两个支撑点。中间的 Cauchy 估计测的是对**所有**面上二阶范数至多一的测试的误差。

证第一式。给定原点以外的自旋，原点自旋的条件均值平行于六个邻点自旋之和，故 $A_{R,1}$ 的条件均值为零。为证余式，对连续函数写
$$
                 D_r F(u)=r^{-2}\sum_{|e|=1}[F(u+re)-F(u)].
$$
用反射条件独立及[磁四点分离式](../frame/rigid.md#分离词)，得
$$
        \lim_R\langle\Pi_R A_R[r],\Pi_R A_R[s]\rangle
          =2\big[G D_r D_s G-(D_r G)(D_s G)\big](2ae_1).           \tag{2}
$$
事实上合点项由外积消去，每个四点项的位置互异，镜像只置换六个方向。将 $D_r,D_s$ 各换成 $D_r-D_s$ 得差平方。每份二差算子与 $\Delta$ 的差在这里至多为步长平方乘邻域四阶导数上界。迭代时只需八阶，距原点有正底。于是得到 (1)。最后使用 $\Delta Y_m=m^2Y_m$ 于穿孔空间。

## 两只固定远窗和任意闭壳

令 $w,g$ 为非负非零光滑径向体窗，支在距原点有正距离的两座球壳。$w$ 的半径都小于 $g$ 的半径。令
$$
       U=X_R^2(w),\qquad V=X_R^3(g)
$$
按体积和定标，$p_h=G*h$。则
$$
        \boxed{\qquad
       \lim_{r\downarrow0}\lim_R \nu(A_R[r]UV)
               =\big[p_g\Delta p_w-p_w\Delta p_g\big](0)>0
              \qquad}                                             \tag{3}
$$
只要谱至少有两个支撑点。事实上固定 $r$ 后的极限将右侧的 $\Delta$ 换成 $D_r$，直接由分离 Wick 式得到。令
$$
       W_m=\int w(x)Y_m(x)\,dx,\qquad
       H_m=\int g(x)Y_m(x)\,dx .
$$
右侧等于 $p_w(0)^2$ 乘概率 $W_m\,d\mu(m)/p_w(0)$ 下 $m^2$ 和 $-H_m/W_m$ 的协方差。对数求导表明 $H_m/W_m$ 严格递减，因为前者对应半径严格更大。故得严格性。用一枚开正侧的远面测试也可检出同样的非零量，见 (1)。

接着在原图任选有限格点区域 $\Omega$，包含 $0$ 和六点 $le$，且与两只远窗的格点支撑不交。令 $j_{uv}^{ab}=\beta_*(s_u^a s_v^b-s_u^b s_v^a)$，按 $u\in\Omega,v\notin\Omega,u\sim v$ 计出边。则
$$
 \begin{aligned}
   \nu(A_{R,l}UV)
    =\frac{R^2}{l^2}\sum_{|e|=1}
      \sum_{u\to v\ {\rm 出边}}\nu\Big[
       \big(j_{uv}^{12} X_R^3(0)+j_{uv}^{23} X_R^1(0)
                                   +j_{uv}^{31} X_R^2(0)\big)
                      X_R^1(le) U V\Big].
 \end{aligned}                                                      \tag{4}
$$
在 $\Omega$ 中同时转动 $a,b$，取生成元 $T_{ab}X^a=-X^b,\ T_{ab}X^b=X^a$。作用在指数上产生出边的 $j^{ab}$ 总和。分部后第一项贡献 $X_R^3(0) X_R^2(le)$，第二项无贡献，第三项贡献 $-X_R^2(0) X_R^3(le)$。这给出 (4)。可以用固定正半径的壳，也可以用刚包住七点的壳。先对整壳相加，不须每一条边的极限存在。

因此，固定外窗时，(4) 的原格一步值严格为零，先 $R\to\infty$ 再 $r\downarrow0$ 则由 (3) 给出严格正极限。这个三色检验在角流单位发散时仍有效，代价是对内端位置取二差。
