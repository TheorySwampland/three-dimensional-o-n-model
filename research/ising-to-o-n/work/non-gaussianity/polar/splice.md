# 从强纵源借出无势的后一臂

**研究稿，待复核。** 在[有序矩阵](matrix.md)的全部假设及规范下，取 $N\ge3$，第一色 $X$ 用纵源 $tX_f$，横向只需 $Y,Z$。令 $0\le g\le C f$，$v,\phi$ 为非负光滑紧支窗，$v_R(i)=v(i/R)/m_R$，$\phi_R$ 类似。对普通桥的前段时间记 $L_{<r}(v)=\int_0^r v_R(I_s)ds$。取连续核 $G_u$ 为[单桥势核 (2)](field.md#结论)。则对 $u\ge0$，
$$
 \boxed{\displaystyle
    \lim_{t\to\infty}\limsup_R
      \left|\int d\mu^t_{gf}\int_0^\zeta
           e^{-u L_{<r}(v)}\phi_R(I_r)\,dr
                      -\alpha\langle g,G_u\phi G f\rangle\right|=0 .} \tag{1}
$$
该式只给切口**以前**加势。作为外端的 $f$ 还承担纵场。原有二荷合格指数要求 $\rho<3/2$；本页不以此式直接替代[真实跨盒筛选](../twoplane/cut.md)中的两根任意弱外腿。

## 用一枚能改变纵向颜色的标记

令
$$
    T(u,z)=u v\,(e_Y e_Y^{\mathsf T}-e_Z e_Z^{\mathsf T})
            + z\phi\,(e_X d^{\mathsf T}+d e_X^{\mathsf T}),\qquad
                              d=e_Y-e_Z .
$$
两种张量在交换 $Y,Z$、固定 $X$ 的反射分块下同时反对角。将[有序矩阵页](matrix.md#三个端点型)的向量值窗取为 $g e_Y$。用该页 $A_i,B_i,U_i$ 及连续量 $A,B,U$。以下若略去 $z$，指取 $z=0$，点记号专指 $\partial_z$ 在零点的导数。于是
$$
 \begin{gathered}
      U_i=U=1,\qquad B_i=B=0,\qquad
      \dot U_i=\dot U=\dot A_i=\dot A=\dot M_p=\dot M=0,\\
     A_i=\frac{g(a_i/R)g(b_i/R)}{f(a_i/R)f(b_i/R)}e^{uL_i(v)},\\
     \dot B_i=\frac{g(a_i/R)}{f(a_i/R)}
               \int_0^\zeta e^{uL_{<r}(v)}\phi_R(I_r)\,dr,\qquad
     \dot B=\alpha\langle g,(G^{-1}-\alpha u v)^{-1}\phi G f\rangle .
 \end{gathered}                                                       \tag{2}
$$
最后的写法只表示在 $u=0$ 的 Neumann 级数。$Y$ 端在切口前一直是 $Y$，只有一次改变为 $X$ 的机会，之后不再受势。余图和原图的一次真空导数为零用同时翻转 $Y,Z$。余图 $\ddot M_p$ 可能含 $t^2$ 量级，以下保留它。

## 一枚和两枚切口

所有 $u$ 的等式先逐阶。以 $\mathcal Z,\mathcal Z_B,\mathcal Z_A,\mathcal Z_{BB}$ 表[有序矩阵 (1)](matrix.md#三个端点型)的有限图量。对任一固定 $k\ge1$，由 $\mathcal Z_B=\partial_a\mathcal Z|_0/t$，
$$
     \lim_R\int M_p\dot B_1\,d\Pi_{k,t}
        =\lim_R\frac{\partial_s^{k-1}\dot{\mathcal Z}_B}{P_q(t)}
        = M\dot B.                                                   \tag{3}
$$
要得到第二经验矩，需分离 $\partial_a^2\mathcal Z|_0=\mathcal Z_A+2s\mathcal Z_{BB}$ 中的两项。先给出统一界。在固定 $u$ 阶上，$\ddot M_p/t^2$ 在 $\Pi_{k,t}$ 下任意固定次矩的格距上极限，对 $k$ 和 $t\ge1$ 一致有界。由条件 Jensen 与 Hölder，纯横向因子由[横向真空控制](matrix.md#纯横向矩阵)，只需控制余图中
$$
             t^{-1}\sum_i\phi_R(i) X_i(Y_i-Z_i)
$$
的任意固定偶阶矩。用单位色 $(e_Y+e_Z)/\sqrt2$ 给全部 $k$ 条桥染色。它与 $X$ 正交且被切口矩阵消去。故所需积分恰是原图该切口量的偶阶矩，加 $2k$ 个此色磁窗 $f$ 后除以 $(2k-1)!!$，仍带 $tX_f$。由[有序矩阵 (2)](matrix.md#三个端点型)的连续磁链，额外的磁窗全都只彼此配对。切口有 $2j$ 枚时，纵源的额外幂次至多 $2j$，因为只有含至少两枚切口的链才可同时连接两根第一色磁腿。故上界所称。$\ddot U_i,\ddot A_i,\dot B_i$ 的各固定系数同样有统一矩界，由[实际时间高矩](moment.md#统一的有限矩)。

对 $k\ge2$ 记 $j=k-2$。由[有序矩阵 (1)](matrix.md#三个端点型)，
$$
 \begin{aligned}
    \frac{\partial_s^j\ddot{\mathcal Z}_A}{t^2 P_q(t)}
      &= \int A_1 \frac{\ddot M_p}{t^2}\,d\Pi_{j+1,t}
                                      +O_j(t^{-2}),\\
    \frac{\partial_s^{j+1}\ddot{\mathcal Z}_0}{t^2 P_q(t)}
      &= \int \frac{\ddot M_p}{t^2}\,d\Pi_{j+1,t}
                                      +O_j(t^{-2}) .
 \end{aligned}                                                       \tag{4}
$$
误差按格距上极限理解，来自 $\ddot U_i,\ddot A_i$，一阶交叉为零。按先 $R\to\infty$、再 $t\to\infty$、最后 $k\to\infty$ 的次序，第一行的 $A_1$ 可换为 $A$，因为 $\ddot M_p$ 对全部编号对称，先把 $A_1$ 换为 $j+1$ 条的经验平均，再用[横向经验式 (4)](matrix.md#纯横向矩阵)及一致二阶矩。由连续物理公式，第二行左侧依次趋于 $M\ddot U/2$。因此第一行依次趋于 $AM\ddot U/2$。

另一方面，
$$
   \lim_{t\to\infty}\lim_R
     \frac{\partial_s^j\partial_a^2\ddot{\mathcal Z}|_{a=0}}
                         {t^2 P_q(t)}
        =M\left(A\ddot U/2+2\dot B^2\right)
$$
对每个固定 $k$ 成立，直接对
$M(T)\exp(sU+taB+a^2 A/2)$ 求导。减去 (4) 第一行，得
$$
 \lim_{k\to\infty}\lim_{t\to\infty}\limsup_R
       \left|\,[u^n]\left(
         \int M_p\dot B_1\dot B_2\,d\Pi_{k,t}-M\dot B^2\right)\right|=0
                                                         \quad(n\ge0).
                                                                    \tag{5}
$$
这里 $\partial_s^j(2s\ddot{\mathcal Z}_{BB})=2s\partial_s^j\ddot{\mathcal Z}_{BB}+2j\partial_s^{j-1}\ddot{\mathcal Z}_{BB}$，后一项 $j=0$ 时省略，否则由实际时间矩支付 $O_j(t^{-2})$。前项除以 $t^2 P_q(t)$ 后恰为 (5) 积分的两倍。式中若内层上极限不收敛，外层同样按上极限理解。

## 消去配分

对 $\dot B_i-\dot B$ 取[经验矩法](moment.md#经验时间矩)，使用 (3)、(5) 和 $\int M_p\,d\Pi_{k,t}\to M$。不同编号乘积的每个系数在三重极限趋零，对角用统一高矩。逐阶归纳得到 $\dot B_i$ 的经验平均在同一三重极限各系数均方趋于 $\dot B$。先选 $k$ 大，再用[大纵场边缘一致](field.md#大纵场给固定桥数的边缘一致)，即得单桥的每个系数。对 (2) 改 $u$ 为 $-u$，左侧按带一枚 $\phi$ 权的正有限测度取 $L_{<r}(v)$ 的 Laplace 变换，极限矩按 $n!$ 乘常数的 $n$ 次幂控制，与[单桥延拓](field.md#从实际矩到势核)相同。这证明 (1)。
