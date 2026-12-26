# 实际平方和有界时的放大或单一非高斯内尺度

**研究推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。记 $A_R$、$D_R$ 为半径 $R$ 等概率窗的单分量方差和相对四阶亏损，见[两层累积量表](layer.md)。令
$$
       X_R=\sum_{x\in Q_R}\langle s_0\cdot s_x\rangle,
       \qquad \mathfrak B_R=X_R^2/R^3\asymp R^3 A_R^2 .
$$
考虑 $R\to\infty$，单色二点 $G_R$ 已用 $R$ 作距离单位、$A_R$ 作二点单位。假设
$$
    D_R\to0,\qquad \sup_R\int_K G_R^2<\infty,
    \qquad G_R\to G\quad\text{在分离紧区},\qquad
         G(x)\lesssim|x|^{-\rho}\quad(0<|x|\le1),\quad
                        1<\rho<3/2 .                               \tag{1}
$$
平方和有界对每个固定紧盒 $K$ 要求，积分用格点体积元。**不要求平方和一致可积**，幂界只对极限要求。原格平方和条件等价于 $\sum_{2^i\le R}\mathfrak B_{2^i}\lesssim\mathfrak B_R$，见[最近距离求和 (4)](layer.md#最近距离的求和)，反向用每壳的点态上界即可。

## 结论

在 (1) 下，除非可沿子列取原格内尺度 $s$ 满足
$$
         \boxed{\qquad
         s/R\asymp D_R^{2/3},\qquad
                  \mathfrak B_s\asymp\mathfrak B_R,\qquad D_s\gtrsim1 ,
                   \qquad}                                        \tag{2}
$$
否则对每个固定 $0<u<1/4$ 有
$$
      \boxed{\qquad
         \limsup_R\frac{D_{\lfloor uR\rfloor}}{D_R}
                       \frac{\mathfrak B_R}{\mathfrak B_{\lfloor uR\rfloor}}
                   \le C .
                \qquad}                                            \tag{3}
$$
$C$ 只依赖模型。若 (2) 出现，小尺度自身也满足平方和有界。若 $R$ 为二进半径，$s$ 可取二进数，常数允许改变。$s\to\infty$ 由[全尺度下界](../growth.md)得出。

证明在排除 (2) 后进行。[带独立白噪声的一阶式](bubble.md)把实际平方和逃向零的部分保留为白噪声。其方差任意固定，下面所得 (3) 的常数与它无关。

## 只用共同质量的两次扣除

取按 $D_R$ 除的正交色亏损极限 $\mathcal A$。由[线性势 (3)、(4)](opposite.md#小窗的一根腿)，各正规尺度的近等势球壳 $p_z$ 有
$$
    A_h^{-1}\mathcal A(p_z,p_z;F,F)\lesssim_F1,\qquad A_h=G(p_z,p_z),
$$
常数独立于壳厚比例 $\delta$。每个 $\delta$ 先取 $h\to0$ 的极限，再取 $\delta\to0$ 的极限，记结果为 $B_X(dz;\cdot,\cdot)$，壳心用 $dz$，在所有固定紧盒上取测度弱极限。两组互换得到 $B_Y$。在第一组中对第二组保留任意带噪重叠的实多项式平方，所给的双线性测度按绝对值被 $C\mathcal A(\cdot,\cdot;F,F)$ 支配，其中 $F$ 是固定大窗。故有[二次势极限](tilt.md)所需的近距界。由[两壳扣除 (1)](resonance.md#结论)，
$$
   C_X(f,g;a,b)=\mathcal A(f,g;a,b)-B_X(F(f,g);a,b),
                      \qquad F(f,g)=\tfrac12(fGg+gGf)
$$
满足 $0\le C_X\le\mathcal A$ 作为测度，且 $B_X(v;\cdot,\cdot)$、$C_X(R_t f,R_tg;\cdot,\cdot)$ 对非负 $v,f,g,t$ 保留第二组的带噪平方正性。$R_t=(1+tG)^{-1}$。

现对这两份测度在第二组作完全相同的扣除。给定紧支 $v\ge0$ 可取大窗 $H$ 使 $v\le H G H$，这里 $H G H$ 表 $H$ 乘卷积 $GH$。则
$$
         0\le B_X(v;\cdot,\cdot)\le\mathcal A(H,H;\cdot,\cdot).
$$
$C_X$ 的版本用 $\mathcal A(|R_t f|,|R_tg|;\cdot,\cdot)$ 支配。故第二次的近距界和薄壳界也成立，尤其可取
$$
          D_0(dz,dw)=\lim_{\delta\to0}\lim_{h\to0}
                        A_h^{-1} B_X(dz;p_w,p_w)\,dw
$$
为局部有限正测度，必要时在原来各层子列上再作共同抽取。此测度共同平移不变。与[两次扣除](../virial/subtract.md#两次扣除)的 (4)–(6) 相同，得两个单接触的余项和四腿余项。每一组的两根普通腿可同时加任何共同非负质量。对两种扣除顺序作平均。这已经足以逐组用[正测度的普通腿表示](../virial/spread.md#一个正测度的四条普通腿)，其中只用同组同势。得到对每个固定内盒 $K$，有预定稍大紧盒 $L$ 内的有限非负测度 $\mu,\nu$ 和共同平移不变的对称非负测度 $D$，使
$$
 \begin{aligned}
   \mathcal A(f_1,f_2;f_3,f_4)
    ={}&\int\prod_i H_i(v_i)\,d\mu(\mathbf v)\\
       &+\int[M_{12}(a)H_3(b)H_4(c)+M_{34}(a)H_1(b)H_2(c)]\,d\nu(a,b,c)\\
       &+\int M_{12}(a) M_{34}(b)\,dD(a,b),                         \tag{4}\\
        H_i&=G f_i,\qquad M_{ij}=f_i H_j+f_j H_i .
 \end{aligned}
$$
这里吸收了 $1/2,1/4$，$\nu$ 对后两坐标对称。与[正分解](boundary.md#分解及尺度)的记号相同。正测度的构造只用有限位置边缘，不须先控制 $D$ 的对角。写 $D(da,db)=da\,\gamma(d(b-a))$。由 (4) 在 $\mathcal A(q_z,F;q_z,F)$ 中仅保留 $D$ 的两枚 $q_z$ 项，$q_z$ 为半径 $2r$ 球的均匀概率、$GF\ge1$ 于内区。按[极限近距界 (3)](opposite.md#小窗的一根腿)即得
$$
                    \gamma(B_r)\lesssim r^3a_r .                    \tag{5}
$$
具体地，$\int q_z(a)q_z(a+v)da\gtrsim r^{-3}$ 于 $|v|\le r$。因此 $D$ 无对角质量。

## 直接消去三位置测度的部分重合

先前[跨组接触](boundary.md)用无噪声的二次混合测试辨认了全对角项。在 (4) 下可以直接用半正定性把**全部** $a=b$ 或 $a=c$ 的贡献一并消去，包括三者重合。不要求已经辨认其系数。

在原点附近或任一内盒中移动[薄球壳](star.md#一族近乎等势的概率窗) $q_z$，半径 $h$ 沿正规列，壳厚选定后固定。写 $H_z=Gq_z$，$A=H_z(z+h e_1)\asymp a_h$，$F$ 为内盒中固定的非零非负光滑窗。令 $c_z=(GF)(z)$，它与 $GF$ 在所有相关紧区有严格正下界。置
$$
             f=F-\beta(c_z/A)q_z,\qquad
             \beta=1/2+\epsilon,\qquad 0<\epsilon<1/4 .
$$
取壳厚使 $|H_z/A-1|\le\epsilon^2$ 于壳上，且 $\sup H_z\lesssim A$。半正定性给 $\mathcal A(f,q_z;f,q_z)\ge0$。取任一固定光滑非负内区权 $v(z)$ 平均，再除以 $A$。

如[薄球壳的费用](star.md#剩余的测度项)，$\mu$ 项趋零，$D$ 项至多为 $O(\epsilon^2)+o(1)$。确实
$$
 M(f,q_z)=q_z W_z+F H_z,\qquad
                W_z=GF-2\beta c_z H_z/A .
$$
在壳上 $W_z=-2\epsilon c_z+O(\epsilon^2+h)$。两枚 $q_z$ 关于 $D$ 的积分至多 $CA$，因[壳的自卷积](star.md#一族近乎等势的概率窗)与 (5) 给
$C h^{-2}\int_{B_{3h}} |u|^{-1}d\gamma(u)\lesssim a_h$。其它项用 $D$ 无对角质量及 $\int H_z(u)^2 v(z)\,dz\lesssim1$。

对 $\nu$，含 $F H_z$ 的部分也由壳心的二范数界趋零。剩下的项为
$$
    \int d\nu(a,b,c)\int v(z) q_z(a) W_z(a)
      \left[(Gf)(b)\frac{H_z(c)}{A}
                +(Gf)(c)\frac{H_z(b)}{A}\right]dz .                 \tag{6}
$$
固定 $a,b,c$。对 $q_z(a)$ 积分时 $z\to a$，若 $b\ne a$ 则 $H_z(b)/A\to0$ 且 $(Gf)(b)\to (GF)(b)$。若 $b=a$，则 $H_z(b)/A\ge1-\epsilon^2$，$(Gf)(b)=(1-\beta)c_z+O(\epsilon^2+h)$。对 $c$ 同理。于是当 $a=b$ 或 $a=c$ 时方括号有统一严格正的下极限，其余情况趋零。全过程受统一常数控制，$\int q_z(a)dz=1$。故 (6) 上极限至多
$$
        -c_*\epsilon\int v(a)\mathbf1_{\{a=b\text{ 或 }a=c\}}\,d\nu
                         + O(\epsilon^2)
$$
其中 $c_*>0$ 与 $\epsilon$ 无关。令 $\epsilon\downarrow0$ 即知 $a\in K$ 内这两个部分都为零。

## 去掉余项

现在可直接应用[两座分离的小球](chain.md#有号测试的三项)至该文 (2)–(5)，所需 $\gamma(B_r)\lesssim r^3a_r$ 已有，所需 $a\ne b,c$ 正是上一节。故 $D$ 在内盒的贡献为零。

最后取 $p_z$ 为边长 $h$ 的立方体等概率窗，$A=G(p_z,p_z)\asymp a_h$，壳心在任一固定内区以光滑非负 $v$ 平均。由 (4) 有
$$
               A^{-2}\int v(z)\mathcal A(p_z,p_z;p_z,F)\,dz\to0 .
$$
确实 $H_z=Gp_z$ 的壳心二范数一致有界，$\sup H_z\lesssim A$。$\mu$ 项至多 $O(A)$。$\nu$ 的第一项由 $C A p_z(a) H_z(b)$ 上控，第二项由 $C[p_z(a)+F(a)H_z(a)]H_z(b)H_z(c)$ 上控。含 $p_z(a)$ 的部分因 $a\ne b,c$ 于除以 $A^2$ 后趋零，用 $\int p_z(a)dz=1$ 支配；含 $F(a)$ 的部分用两枚壳心二范数即可。

用[两对半正定性](cross.md#跨组接触必须为秩一)的末个不等式，
$$
  \mathcal A(p_z,p_z;F,F)\le
       2\sqrt{\mathcal A(p_z,p_z;p_z,F)\,\mathcal A(F,F;F,p_z)}.
$$
根内第二项一致有界，故左端在中心平均除以 $A$ 后也趋零。在 (4) 只保留 $2p_z(a) H_z(a)(GF)(b)(GF)(c)$，用 $A^{-1}\int v(z)p_z(a)H_z(a)dz\to v(a)$，得到 $\nu$ 在第一坐标位于内盒时为零。于是只剩四根普通腿，按[从大窗到小窗](../virial/spread.md#从大窗到任意小的固定倍率)得 (3)。其中总质量常数只用稍大固定窗的四阶上界和 $GF$ 的统一下界。

## 例外尺度的计数

固定 (1) 的平方和常数及 (2) 的各常数，在二进半径中将每个合格 $R$ 指向任一合格 $s$。则每个 $s$ 至多收到有界次指向。事实上取任意有限多次指向中的最大 $R_*$，所有这些 $R$ 都满足 $\mathfrak B_R\gtrsim\mathfrak B_s\gtrsim\mathfrak B_{R_*}$，而 $\sum_{2^i\le R_*}\mathfrak B_{2^i}\lesssim\mathfrak B_{R_*}$。故若正比例的指标落入此例外，则也有正比例的**非高斯且实际平方和有界**的指标。这里没有从有界性单独推出一致可积，也没有由 (3) 推出所有高斯列均不存在。

## 正频率的例外已经足够

若有固定常数 $C_0,c_0>0$，使下列二进指标在某列前缀上占正比例，
$$
   j\in E\quad\Longleftrightarrow\quad
       D_{2^j}\ge c_0,\qquad
     M_j:=\sum_{i=0}^j\mathfrak B_{2^i}\le C_0\mathfrak B_{2^j},
$$
则有[非高斯及强平方收敛的同列结论](../slope.md#合并两种选择时的精确损失)，且 $\lambda>3/2$。这适用于上一节数出的例外内尺度。事实上可取 $C_0>1$，记 $b=-\log_2(1-1/C_0)>0$。每逢 $j\in E$ 都有 $M_j/M_{j-1}\ge2^b$。取 $0<\theta<1$ 小于该前缀列上 $E$ 的比例下界。函数
$$
       n\mapsto \#(E\cap[1,n])-\theta n
$$
的严格新高点在这些前缀上仍占正比例，因为单步增幅至多一。各新高点 $j$ 本身属于 $E$，且对每个 $0\le i<j$，
$$
       \mathfrak B_{2^i}\le M_i\le2^{-b\theta(j-i)}M_j
                \le C_0 2^{-b\theta(j-i)}\mathfrak B_{2^j}.
$$
这就是指数 $3/2+b\theta/2$ 的全部普通过去界。在原格表中将该事件作为指示坐标一起取前缀平移极限，选其中的遍历典型返回点即得。此推论只在累计平方和可比的实际非高斯尺度有正频率时使用。
