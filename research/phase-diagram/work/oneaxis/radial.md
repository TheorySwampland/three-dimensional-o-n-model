# 单张有限柱上的投影与径向导数

**研究推导，待复核。** 三维最近邻零场球面模型，$N\ge5$，$m_*(\beta)=0$。沿用[翻转端场](bridge.md)的坐标 $X,T,U,Y,Z$、常数 $a=b=1/\sqrt2$、齐次正场幂 $\alpha$ 和 $\theta=\alpha/(1+\alpha)$。取截面 $[-n,n]^2$，面积 $A$，$D=A/n$。这一页使用**一张**有场的有限柱。在整柱加小正场之后，中间带一份真实横向预测的平均有很低的梯度代价。在隐去两根轴之后，仍能读出其与另一个真实角流的相关。若固定中心有异常，所投影函数的导数便必须出现幂次增加，且这部分增加只能在逐点改变可见向量模长时发生。

## 有限延伸和齐次场

假设沿一列半边长 $n$，普通居中自由立方盒有沿柱轴不平移不变的局部弱极限。取两个原端面相距 $n$，每一端独立选择不延伸或自由延伸 $n$ 层。取
$$
        w=n^{-2+\theta},\qquad
       L=t\mathbf 1_{\rm 左端},\qquad R=s\mathbf 1_{\rm 右端}.
$$
沿一子列，可在这四张图中选一张，并取 $n^{-2}\le t,s\le C_\beta n^2$，使在指数中增加
$$
        w\sum_i X_i+ L\cdot(aX+bT)+R\cdot(aX+bU)
$$
后，$K_{ij}=\mathbb E Y_iY_j$ 满足
$$
                cD/\log(2n)\le \Gamma:=L^{\mathsf T}K R\le CD .
                                                                    \tag{1}
$$
这里 $w$ 在整张图使用，包括延伸段。

确实，若 $P_j$ 为同一截面的自由柱长 $j$ 的零场对数配分，则[半步采样的临界常数](../../../ising-to-o-n/work/ising-ii/prism/sampling.md#临界常数)及凸性给出
$$
                 P_n+P_{3n}-2P_{2n}\ge cD\log(2n)
$$
在所选异常列充分大时成立。此处先取采样半径 $\lfloor n/2\rfloor$，再把两端拉到 $n,3n$。现在只加齐次场 $w$。任一图 $\Lambda$ 有 $|\Lambda|\asymp n^3$，其律相对全格零场参考态限制到同一体积的熵为 $O(n^2+w n^3)=O(n^2)$，由穿边及场的逐项界。按[中段磁化的证明](bridge.md#中段磁化的幂)取辅助场 $n^{-1/(1+\alpha)}$，整柱的平均磁化至多为 $C n^{-\theta}$。凸性使单图增压至多 $C w|\Lambda|n^{-\theta}\le CD$，不会消掉上式主项。

再作[自由柱的四图交比](../../../ising-to-o-n/work/ising-ii/center.md#两面加场和自由端的交比)。原端场强达 $C_\beta n^2$ 时，相应端面锁定的单图误差至多 $CD$，用该文的锁定比较即可。另加的 $wX$ 不影响该比较，因它在各点有共同有界系数。锁定后该侧延伸与原柱分离，四图交比为零。弱端 $0$ 到 $n^{-2}$ 之间另付至多 $C A n^{-2}$。在其余两端场的方形内，混合导数乘 $ts$ 后绝对值至多 $\Gamma$，由[余维二支配](../../../ising-to-o-n/work/ising-ii/lorentz.md#任意分量数的协方差支配)。利用对数面积至多 $C\log^2(2n)$ 即选得 (1) 下界。上界在 $X,Y$ 面作[分离面角速度](../../../ising-to-o-n/work/ising-ii/prism/obstacle.md#同一个内场用于全部端场)，只对 $aL$ 和 $aR$ 使用逐对分离的结果。若同点还加了 $wX$，可将 $X$ 场总表记作 $h=w+a(L+R)$，取端面上角速度 $f=1,0$，中间线性。整体旋转给 $\mathbb E X=Kh$，故
$$
    \frac12\sum_{ij}h_i h_j K_{ij}(f_i-f_j)^2
                         \le \beta\sum_{\{i,j\}}(f_i-f_j)^2 .
$$
这是同一角流分部的非负平方，保留两组端场配对即可。所有 $T,U$ 项在此转动下不变。

## 两个只用可见方向的信号

令 $I$ 为原端面之间 $[n/3,2n/3]$ 内各整数步的中间半步之并，只取完全落在区间内的步。令 $S_\tau$ 为[层间布朗桥](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)，取
$$
       Q_\tau(z)=\mathbb E[R\cdot Y\mid S_\tau=z],\qquad
       F=\frac1{|I|}\int_I
                  \mathbb E[Q_\tau(S_\tau)\mid\text{整柱自旋}]\,d\tau.
$$
内层期望只对桥噪声积分。取 $f$ 为从左端面的一降到 $n/4$ 层前的零的线性截断，向两端延伸常数。记 $J_f$ 为边作用按 $T,Y$ 面转速 $f$ 的导数，方向取使 $D_f T_i=-f_iY_i$。则有
$$
 \boxed{\quad
   \mathbb E J_f^2\le CD,\qquad
   \mathbb E[J_f F]=b\Gamma,\qquad
   \operatorname{Var} F\le CD,\qquad
   \sum_i\mathbb E|\partial_{s_i}F|^2\le CD/n^2 .
       \quad}                                                       \tag{2}
$$
$s_i$ 表示点 $i$ 的完整自旋，末项使用环境欧氏梯度，延拓由上述桥公式给定。$J_f$ 只读 $T,Y$ 两坐标且与 $F$ 支撑分离。

事实上，改变左场 $T$ 方向为 $T\cos\xi+Y\sin\xi$ 不改变对数配分，因其余各场均正交于这个平面。沿 $f$ 移到边上，二阶导数给第一项，亦有 $\mathbb E J_f=0$。用同一微分对任意切口测试分部，得 $\mathbb E[J_f\mid S_\tau]=b\mathbb E[L\cdot Y\mid S_\tau]$。左右条件独立给第二项。右边同理在 $U,Y$ 面用反向截断，给 $\mathbb E Q_\tau^2\le CD$。由[右侧预测耗散](../../../ising-to-o-n/work/center-kernel/heat.md#三横向预测的总预算)，$\int_I\mathbb E|\nabla Q_\tau|^2\,d\tau\le CD$。每个真实自旋只在相邻的两步上出现，且桥均值对两端的系数均在 $[0,1]$，故逐点 Cauchy 后得到 (2) 最后一项。所有时间远离每步端点，延拓可在实自旋的固定邻域上光滑定义。

## 径向和切向

按 $s_i=(z_i,X_i,Z_i)$ 分解，其中 $z_i$ 含 $T,U,Y$ 和其余坐标，令
$$
       V(z)=\mathbb E[F\mid z],\qquad
       r_i=\sqrt{1-|z_i|^2},\qquad
       m_i(z)=\mathbb E[X_i\mid z] .
$$
在整份表上作条件期望。几乎处处 $r_i>0$，此时隐藏的 $X_i,Z_i$ 是半径 $r_i$ 的圆周，具有非负场 $h_i=w+a(L_i+R_i)$。令 $\partial_i$ 表示可见坐标的欧氏梯度，$\partial_i^{\rm tan}$ 为垂直于 $z_i$ 的分量。
$$
 \boxed{\begin{aligned}
    cD/\log^2(2n)&\le\operatorname{Var}V\le\operatorname{Var}F,\\
    \mathbb E\sum_i m_i|\partial_i^{\rm tan} V|^2
                           &\le CD/n^2,\\
    \mathbb E\sum_i m_i|\partial_i V|^2
                           &\ge c\,\frac{D}{n^2}
                                      \frac{n^\theta}{\log^2(2n)} .
 \end{aligned}}                                                     \tag{3}
$$
第一行由 $J_f$ 对 $z$ 可测，(1)、(2) 和 Cauchy 得到。第二行因为条件圆周的分布只依赖各点的模长，故 $\partial_i^{\rm tan}V$ 是 $\partial_{z_i}^{\rm tan}F$ 的条件期望。第三行用[隐去一个平面的 Poincaré 不等式 (1)](../../../ising-to-o-n/work/center-kernel/projection.md#一模型和结论)，有 $\operatorname{Var}V\le w^{-1}\mathbb E\sum_i m_i|\partial_i V|^2$。投影函数 $V$ 在闭球乘积上足够光滑。确实对每个给定图，先把隐藏坐标代为 $r_i(\cos\phi_i,\sin\phi_i)$，角积分的分子分母分别在各 $r_i$ 上光滑且为偶函数，分母严格正，在 $r_i=0$ 时亦如此。用各 $r_i^2=1-|z_i|^2$ 可光滑延至边界，或先取一次可微延拓再作光滑逼近。

更准确地，写 $\omega_i=(X_i,Z_i)/r_i$，$J_{ij}=\beta$ 在最近邻边上，其余为零。记
$$
       H_i=h_i\omega_i^X+\sum_j J_{ij}r_j\omega_i\cdot\omega_j,
       \qquad C_i(z)=\operatorname{Cov}(F,H_i\mid z).
$$
则实际柱还必须满足
$$
     \boxed{\quad
          \sum_i\mathbb E\frac{m_i |z_i|^2}{r_i^2}|C_i(z)|^2
                  \ge c\,\frac{D}{n^2}\frac{n^\theta}{\log^2(2n)} .
           \quad}                                                   \tag{4}
$$
给定 $z$ 后保持 $\omega$ 不动求导，得到
$$
   \partial_i V
     =\mathbb E\left[\partial_{z_i} F
           -\frac{z_i}{r_i}\,(\omega_i\cdot\partial_{(X_i,Z_i)}F)
                        \,\middle|\, z\right]
             -\frac{z_i}{r_i}C_i(z).
$$
含 $F$ 一阶导数的两项在带权平方和中至多花 $CD/n^2$。事实上它们只在中段出现，在此处 $h_i=w\le1$。再固定其余点的隐藏角，本点的角指数振幅至多 $C r_i$，故 $0\le m_i\le C r_i^2$，按 (2) 和条件 Jensen 即可。由 (3) 第三行得 (4)。该式仍缺反向的小量估计。

另外 $V$ 在全体 $Y$ 同时反号下为奇，故给定全部 $|z_i|$ 时的均值为零。在这些模长下，可见方向是另一张真实的铁磁球面图。特别，令 $\mathcal D_{\rm vis}(V)$ 为可见方向以单位球面度量计的梯度平方和均值，由 $\nabla_{\rm 球}=|z_i|\partial_i^{\rm tan}$ 及 (2)，
$$
        \mathcal D_{\rm vis}(V)\le CD/n^2,\qquad
        \mathbb E\,\operatorname{Var}(V\mid (|z_i|)_i)
                                 \ge cD/\log^2(2n).
$$
这两项可作为只在实际半径律平均下的角向检验。它没有断言每张条件图都满足相同下界。全自旋的 $F$ 与只读投影的 $V$ 都在同一张有限图上测量。
