# 一般有效入口的指定臂一访精确式

**研究推导，待复核。** 用[两标记的可测行](measurable.md#有界值上的聚点)的三维最近邻、零场、$N=3,4$、偶周期端点原温度周期热力学极限、W、宽二荷纪录、严格向外幂及有效图。两根任意非负弱端按 $V_q(U,F)=M=1$ 定标，$A\lesssim1$。$F$ 为固定格盒 $D$ 的指标磁窗。$Q(x,y)$ 为[双臂终点核](../harmonic/contact.md)的强一次极限。取 $q_0(x)$ 为 $Q$ 在共心小球上的对角平均极限。

## 结论

仍令 $X_{ik}^{\,j}$ 是[给定两终点](double.md#读一处实际双臂时间)的读数，$x,y,z$ 分别为 $i,j,k$ 的定标位置。则
$$
  \boxed{\qquad
        \frac{\langle z_U z_P\bar z_i^2\rangle_q}{2 b_s}
                        \longrightarrow \alpha q_0(x)
                            \quad\text{依格胞测度},\qquad
        \tfrac14 X_{ik}^{\,j}\,d\ell^3
                     \Longrightarrow
                   \alpha G(x-z) Q(x,y)\,dx\,dy\,dz .
        \qquad}                                                     \tag{1}
$$
不要求 $h,Q$ 连续，也不需要在同一份图上取得一列更大的有效尺度。若首式左侧一致可积，则还有强一次收敛。一般只排除了[指定臂时间](../harmonic/facing.md#结论)的附加项。首式若丢失一次质量，仍可由趋零体积的格点携带。

### 只在终点截断极大函数

取 $\lambda_s\,d\ell$ 的弱测度极限 $\Lambda$，可在闭盒上取，$\Lambda$ 质量有界。沿同一列取所引可测行的 $\lambda_{\rm r},\tau,h,L_x(w)$。在法向有正间隙的两个内盒中，先确定第二枚终点 $w$ 的非负光滑密度 $l$，非零且有界。第一枚终点 $z$ 只限在第一盒中满足以下条件的部分 $E$：
$$
    \Lambda(B_t(z))+\int_{B_t(z)}(m+h)
                           \le C_0 t^3\qquad (0<t\le 10\operatorname{diam}D).
                                                                    \tag{2}
$$
$m$ 是终点边缘，$m,h$ 在盒外取零。按有限测度的微分定理，令 $C_0$ 趋于无穷即覆盖几乎处处。用终窗 $\mathbf1_E,l$，允许 $E$ 在 (2) 内再缩小。第一窗按格胞内的体积分数读取。对两种臂编号取平均，接到 $z$ 的那条臂的时间记作 $L$，未归一积分记作 $\mathbb M_s$。

仍有[同一终点壳的高矩 (2)](mobile.md#一个终点周围的时间)，常数可读 $C_0$。只须改动该文 (4)。对任一固定小 $r$ 及与 $E$ 相交的终点小胞，取同心扩大胞 $C$，允许因舍入再略加厚。按 (2)，
$$
      \limsup_s \int_C \lambda_s\,d\ell\lesssim C_0 r^3,\qquad
                         \int_C m\lesssim C_0 r^3 .
$$
首项用闭加厚胞，再由以 $E$ 中一点为心的更大球支配。故该文的 $B A'$ 有统一上界。又 $Q\le2m\otimes m$，所以
$$
        \lim_s B M'=Q(r^{-3}\mathbf1_C+l,r^{-3}\mathbf1_C+l)
                              \lesssim_{C_0,l}1 .
$$
余下[固定分格后的递推](mobile.md#只在固定分格后取-wick-极限)完整保留。特别，取该文 (1) 的半径列与同样的 $Z_r$，
$$
                 \sup_r\limsup_s\mathbb M_s(Z_r^2)<\infty .
$$

## 两个不同的壳

用[一访式](../harmonic/facing.md#结论)和[两标记上界 (2)](measurable.md#结论)。各半径先固定，终窗 $\mathbf1_E$ 均可按连续逼近作代入。确实终点边缘强一次收敛，时间任意固定高矩有界，故实际各式的误差可由 Hölder 控制。对两处标记则先在 $r<t/4$ 时离开 $w$ 及彼此的邻域，参考项可积。由此令
$$
       b_*=\iint\mathbf1_E(z)l(w)Q(z,w)\,dz\,dw,\qquad
       c_*=\tfrac12\iint\mathbf1_E(z)l(w)L_z(w)\,dz\,dw,
$$
有
$$
     \mathbb M_s(1)\to b_*,\qquad
     c_t:=\lim_s\mathbb M_s(Z_t)
         =\tfrac12\iiint\mathbf1_E(z)l(w)
               \frac{\phi_t(x-z)G(x-z)}{I_t}L_x(w)\,dx\,dz\,dw
                   \longrightarrow c_* .
$$
这里 $\phi_tG/I_t$ 是近似单位，作用在一次可积函数 $\int L_x(w)l(w)\,dw$ 上。

固定小 $t$，先取格距极限，再令 $r\downarrow0$，有
$$
       \limsup_{r\downarrow0}\limsup_s \mathbb M_s(Z_t Z_r)
                                  \le c_t+C/I_t .                  \tag{3}
$$
按[两壳的次序](equal.md#从远壳回到近壳)先取外壳位置 $x$、内壳位置 $y$。

* $G_{xy}L_x(w)G_{yz}$ 的贡献，上界趋于 $c_t$，因为固定 $t$ 时 $G_{xy}\to G_{xz}$ 一致，而 $L_x(w)$ 可积。
* $\lambda_{\rm r}(x)G_{yz}G_{yw}$ 的贡献至多 $C/I_t$。在 $y$ 处抵消 $I_r$，其余的 $G_{yw}$ 有界，对 $z$ 积分用 $\int\phi_t=1$，再用 $\int\lambda_{\rm r}<\infty$。
* 其余项的核乘子在固定 $t$ 时有界。涉及 $z,w$ 两处的 $Q(z,w)$ 或 $L_x(z)$ 时先对 $y$ 积分；反向时如含 $L_y(z)$，则 $\int\phi_r(y-z)L_y(z)dy\,dz$ **不能只按一次范数** 处理。下面单独估计这一项。

由 (2)，在 $E$ 上 $m,h$ 几乎处处有界。因而
$$
     \int_E \phi_r(y-z)L_y(z)\,dz
        \lesssim_{C_0} m(y)+\tau(y)/h(y).
$$
右侧可积，由 $\int L_y(z)\,dy\,dz<\infty$ 及 $\int h=1$。在其它反向项，$\lambda_{\rm r}(y)$、$L_y(w)$ 不含 $z$，直接将 $\phi_r$ 对 $z$ 积掉。故这批项除以 $I_r$ 后趋零，证明 (3)。

按[终点壳平均](equal.md#从远壳回到近壳)取依次缩小的子列，使 $c_t-c_*$ 和 (3) 的余项都任意小。对多壳算术平均用 Cauchy，再送壳数趋于无穷，得
$$
                    c_*^2\le b_* c_*,\qquad c_*\ge b_* .
$$
故 $c_*=b_*$。$l$ 的 $h$ 积分严格为正，所以 $\tau=0$ 几乎处处于 $E$。去掉 $C_0$ 和位置盒限制即有整个 $D$ 上的结论。

最后按[有界值聚点 (1)](measurable.md#有界值上的聚点)，$\lambda\ge2q_0(x)$ 在 $\sigma_x$ 下几乎处处成立，而其条件均值是 $2q_0(x)$，故 $\sigma_x$ 必集中在该值。每个子列的进一步聚点都相同；联合测度集中在可测函数的图上给出依测度收敛，比如用 Lusin 定理去掉任意小体积再用连续函数比较。代入[一臂公式](../harmonic/facing.md#结论)得到 (1)。

### 幂次间隔的推论

若有[共同平移](plain.md#三份相对读数)的长空带，在各固定内盒按直连一访单位取 $a_s,h_s$ 的多项式极限，并保持局部 $Q$ 的相应单位，则直接有
$$
                       a(x)=\alpha q_0(x)\quad\text{几乎处处} .
$$
这是因为 $a_s$ 在每个固定紧盒上有界，相对两臂质量可由[入口比较](entry.md#在真面报告上得到两向比较)转换。这条同点等式无需先假设外档能无限放大。若[单臂行恒定](flat.md#只用单臂的两个矩)，则按[一根外端的负型](plain.md#保留一根外端的负型)还可取
$$
                       Q(x,y)\ge\frac{a(x)+a(y)}{2\alpha}
                          \quad\text{几乎处处}.
$$
只需对 $x,y$ 处两个小球概率窗之差用负型，再作 Lebesgue 微分。
