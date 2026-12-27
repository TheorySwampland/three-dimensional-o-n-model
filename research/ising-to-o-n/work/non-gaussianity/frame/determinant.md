# 宽纪录上的行列式与四分量的真实压强

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度的周期热力学极限。设 W，取 $3/2<\rho<2$ 的宽二荷纪录及[分离 Wick 公式](rigid.md)的共同子列。$\alpha=1/\sqrt2$。全分量先给出扣除二点后的分离级数。四分量对真实非负两平面势，可将[原压强双界](../forecast/pressure.md#结论)中对数的系数精确化为一，去掉反射对称假设。

## 任意对称无迹方向的分离级数

在固定紧盒上取有界实对称无迹矩阵窗 $T$，令 $G$ 表逐色磁积分核限制到该盒所得的正算子，$T$ 作乘法。记
$$
        H_T=\alpha\,G^{1/2}T G^{1/2}.
$$
则 $G,H_T\in\mathfrak S_3$，即奇异值的三次和有限。以 $A$ 记[二点扣除](../fock/tensor.md#二点扣除)的分离指数级数，原点附近有
$$
    \boxed{\quad
       A(tT)=\det\nolimits_3(I-t H_T)^{-1/2}
            =\exp\left\{\frac12\sum_{j\ge3}
                           \frac{t^j}{j}\operatorname{tr} H_T^j\right\}.
        \quad}                                                     \tag{1}
$$
根式从一出发。此式在 $|t|\|H_T\|_{\rm op}<1$ 上给出解析函数。不要求 $G\in\mathfrak S_2$，也不单独计算真实格点二点项的极限。

确实按 $d\le|x-y|<2d$ 分档，$d\le1$ 时每档的算子范数至多 $C d^{3-\rho}$，Hilbert–Schmidt 范数平方至多 $C d^{3-2\rho}$。两者相乘给三次和上界，开三次方仍可求和。故 $G^{1/2}\in\mathfrak S_6$，Hölder 给 $H_T\in\mathfrak S_3$。将 $G$ 在对角附近截断后直接作迹积分，因 $G$ 的核非负，标量圈的绝对收敛可先取标量 $T=I$ 作单调收敛。算子迹的极限由 $\mathfrak S_3$ 逼近给出。

互异位置处由[分离式 (1)](rigid.md#分离词)把每枚二荷换成 $\alpha{:}\mathcal X^\top T\mathcal X{:}/2$。取对数只留连通圈，二点已被扣除。$j\ge3$ 时有 $(j-1)!/2$ 个无向循环，每处两种腿次序，除以 $j!$ 后得 (1)。从而在[无纯接触下的逐项公式](../blocktilt/joint.md)、[四分量逐项公式](../blocktilt/ordered.md#结论)各自的假设下，右侧的 $A$ 均可换成这个正则化行列式。这里只在相应的项已证实传到格点时作此替换。

## 同一优待平面的整个区间

取 $N=4$，
$$
 \begin{gathered}
      D=\operatorname{diag}(1,1,-1,-1),\qquad
      V_R(T)=\frac1{R^3 b_R}\sum_i s_i^\top T(i/R)s_i,\\
      Z_R(t,T)=e^{-t^2\langle V_R(T)^2\rangle/2}
                                  \langle e^{t V_R(T)}\rangle .
 \end{gathered}
$$
实窗 $v\ge0$ 有界、分片连续、紧支、正积分。设 $\lambda_j$ 是标量算子 $\alpha\sqrt v G\sqrt v$ 的非零特征值，按降序计重，$t_*=1/\lambda_1$。则
$$
 \boxed{\quad
  \lim_R Z_R(t,vD)
        =\prod_{j\ge1}\frac{e^{-t^2\lambda_j^2}}{1-t^2\lambda_j^2}
        \qquad(-t_*<t<t_*) .
      \quad}                                                       \tag{2}
$$
在实紧子区间上一致，并可作任意固定次剂量导数。确实[三类短表的延拓](../forecast/branch.md#去掉区间假设)及[解析半径](../forecast/radius.md#给余图补入中心量)已给[真实压强的解析性](../forecast/pressure.md)和各阶传递，原点的全部系数由[随机分格](../blocktilt/partition.md#逐项极限)给出。$H_{vD}$ 的非零特征值是 $\lambda_j,-\lambda_j$ 各两份，(1) 正给 (2) 的乘积。解析唯一性与交换两平面完成全段传递。

因核在 $\{v>0\}$ 上严格正，顶值单重。事实上顶向量取绝对值不减 Rayleigh 商，变号则严格增加，两个独立顶向量不可能都具此性质。因此令 $\delta=1-t/t_*$，有
$$
   \lim_{t\uparrow t_*}\delta\lim_R Z_R(t,vD)
       =\frac1{2e}\prod_{j\ge2}
             \frac{\exp(-\lambda_j^2/\lambda_1^2)}
                            {1-\lambda_j^2/\lambda_1^2}
                  \ \in(0,\infty).
$$
余下乘积的对数按 $\sum_{j\ge2}\lambda_j^4$ 收敛。没有先在各格距上取首极点。
