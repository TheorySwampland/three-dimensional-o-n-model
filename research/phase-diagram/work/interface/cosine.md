# 用实根余弦逼近消去第三轴

**研究推导，待复核。** 从[三分量的四元数积分](quaternion.md)得到一种新的 XY 表示。取任意有限铁磁图，不用二部性。对角元来自实根多项式，普通边用独立四元数高斯块。与[一般有向方阵](reservoir.md)的式 (5) 相比，这里逐样本没有场角的一阶变化。逆矩阵 Hermite 部分的二阶主子式直接读出同号荷。

## 矩阵

取 $N\ge2$，给定前两轴外的投影，沿用[条件圆周图](reservoir.md#角配分和随机矩阵)的 $X_i,Y_i,r_i,c_{ij},u_i$，所有 $u_i>0$。这里 $Z$ 只计这两轴的配分。每点放相同个数 $m\ge1$ 的槽。各点独立抽 $\phi_i,\theta_i$ 两个均匀圆周角，写 $T_i=\cos\theta_i$，取实系数多项式
$$
        F_i(v)=\frac1{\sqrt 2}\left[
          e^{\mathrm i\phi_i}(1+\mathrm i T_i v/m)^m+
          e^{-\mathrm i\phi_i}(1-\mathrm i T_i v/m)^m\right].
$$
几乎必是 $m$ 次且有 $m$ 个实根。因为两项模相等要求 $v$ 实，而首项系数 $b_i$ 几乎必非零。把这些根按序记在该点各槽上，记 $t_a$ 为槽 $a$ 的根。

在全部槽上取四元数 Hermite 阵 $C$，视为每槽两维的复矩阵。四元数 $q$ 对应的复块与[三分量矩阵](quaternion.md#结论)相同，记 $|q|^2$ 为复块的 Hilbert–Schmidt 范数平方的一半。

* 对角块 $C_{aa}=t_a I_2$，同点不同槽间的块为零。
* 每对不同底点的槽任选一向独立取中心四元数高斯 $C_{ab}$，四个实坐标的方差均为 $c_{i(a)i(b)}/4$。反向块取 $C_{ba}=C_{ab}^*$，所有普通块独立于各点角。

仍用 $U_{aa}=u_a I_2$，$u_a=u_{i(a)}$。令
$$
     D=|\det(U+\mathrm i C)|,\quad
     G=(U+\mathrm i C)^{-1},\quad
     P=\tfrac12(G+G^*),\quad Q=\tfrac1{2\mathrm i}(G^*-G).
$$
$P,Q$ 都是四元数 Hermite 阵，且 $P=G U G^*=G^* U G>0$。下文写 $p_a$ 为实四元数 $P_{aa}$ 的值，写
$$
          d_{ab}=p_a p_b-|P_{ab}|^2\ge0.
$$
同槽时取零。对原始独立变量的期望记 $\mathbb E_0$，按 $D\prod_i b_i^2$ 重权、归一后记 $\mathbb E_m$。

## 读数

有
$$
   \boxed{\qquad
       Z_m:=\mathbb E_0\left[D\prod_i b_i^2\right]\longrightarrow Z .
   \qquad}                                                        \tag{1}
$$
对任意两点 $i,j$，允许 $i=j$，下式中 $a,b$ 分别取底点 $i,j$ 的全部槽，
$$
 \boxed{\quad
 \begin{aligned}
    \langle X_i\rangle
       &=r_i\lim_{m\to\infty}\mathbb E_m\sum_a p_a,\\
    \langle Y_iY_j\rangle
       &=\frac{r_i r_j}{4}\lim_{m\to\infty}\mathbb E_m
                                        \sum_{a,b}\|G_{ab}\|_{\rm HS}^2,\\
    \langle X_iX_j-Y_iY_j\rangle
       &=r_i r_j\lim_{m\to\infty}\mathbb E_m\sum_{a,b} d_{ab}.
 \end{aligned}
 \quad}                                                          \tag{2}
$$
特别地，对任意实列 $\lambda$，由第二行直接得到
$$
 \Gamma=\tfrac12\sum_{i,j} h_i h_j\langle Y_iY_j\rangle
                                      (\lambda_i-\lambda_j)^2
       =\tfrac12\lim_{m\to\infty}\mathbb E_m
                \sum_{a,b}u_a u_b\|G_{ab}\|_{\rm HS}^2
                                      (\lambda_a-\lambda_b)^2,     \tag{3}
$$
这里右侧求和取全图。各极限先在给定投影的图上求出，最后按投影真实边缘平均。没有把 $Z_m$ 当成任一截断的物理圆周配分。

## 取最高次的单点泛函

沿用[三个二形式](quaternion.md#三个二形式)的四个反交换变量、$L_1,L_2,L_3$、$\Phi_a^p$ 与最高次元 $\omega_a$。在实四维槽上，改用右乘块表示同一个 $C$，行列式或逆矩阵的读数则仍用开头的复块。记 $\rho^2=x^2+y^2$。在同一点的各槽上有
$$
  \left[\prod_a\omega_a\right]\exp\sum_a
       \big[x\Phi_a^1+y\Phi_a^2+(v-t_a)\Phi_a^3\big]
         =\prod_a\big[\rho^2+(v-t_a)^2\big].
$$
乘 $b_i^2$ 以后就是 $F_i(v+\mathrm i\rho)F_i(v-\mathrm i\rho)$。先对 $\phi_i$ 平均，再用 $T_i$ 关于零的对称性，得到
$$
  A_m(x,y,v)=\mathbb E_{T_i}
           \big[1+2T_i\rho/m+T_i^2(\rho^2+v^2)/m^2\big]^m
          \longrightarrow
                 \mathbb E_{T_i} e^{2T_i\rho}=I_0(2\rho).            \tag{4}
$$
右边是单位圆两坐标在 $2x,2y$ 场下的配分，完全不读第三轴的 $v$。两侧都只含 $\rho$ 的偶次幂。事实上 $A_m$ 逐系数非负，且被 $\exp(2(x+y+v))$ 逐系数支配。可先把 $T_i$ 换成绝对值、$\rho$ 换成 $x+y$，再以 $(1+(x+y+v)/m)^{2m}$ 支配。由此在 $S_i^p=\tfrac12\sum_a\Phi_a^p$ 上的任意单项式，所给单点泛函的绝对值至多一，且逐项趋于 $(\cos\theta,\sin\theta,0)$ 的对应矩。

## 非对角块与正性

对异点槽，在[普通边积分 (4)](quaternion.md#每条普通边上的高斯积分)里将 $\mathrm i R_q$ 换成 $-L_3 R_q$。少掉 $\mathrm i$ 使二阶贡献反号，左乘 $L_3$ 在三个二形式上的共轭作用是 $(-1,-1,1)$。所以
$$
    \mathbb E_0 e^{-\eta_a^{\mathsf T}L_3 R_q\eta_b}
         =\exp\left(\frac{c_{ij}}{2}
          [\Phi_a^1\Phi_b^1+\Phi_a^2\Phi_b^2-\Phi_a^3\Phi_b^3]\right).
$$
按 (4) 的极限，第三轴含任意一次正次数的项都消失，前两轴留下所需铁磁作用。场取 $x=u_i,y=v=0$，并允许在三轴上作任意固定次数求导。单点泛函的界使原图上的普通指数展开及这些导数均可绝对支配。

还需确认每份样本的最高次系数。用实四维槽写反对称阵
$$
                 \mathcal A=U L_1-L_3 C.
$$
普通边和对角块的外代数指数取最高次正是 $\operatorname{Pf}\mathcal A$。左乘 $-L_1$ 得 $U-L_2 C$。分解到 $L_2$ 的两个特征空间，在其中一个空间上 $C$ 恰是所列四元数复矩阵，另一个与它酉等价。这里选 $\mathbf j$ 来定义复结构只相当于对右乘块的四元数基作固定变换，普通高斯块的分布不变。故
$$
             \det\mathcal A=\det(U-\mathrm i C)\det(U+\mathrm i C)=D^2 .
$$
$U>0$ 和 $C=C^*$ 给 $D>0$。从 $C=0$ 连续放大，原实基上 $\operatorname{Pf}\mathcal A=D$。这证明 (1)。虽然实根本身可能没有高阶矩，原始 Pfaffian 在每个 $t_a$ 上至多二次，乘 $b_i^2$ 后的对角多项式可用 $b_i^2\prod_{a:i(a)=i}(1+t_a^2)=|F_i(\mathrm i)|^2$ 支配。因此对固定 $m$，也可先积分各高斯块、再积分对角根。相同理由允许场导数。

## 任意同号插入

将去掉第二轴场时的 $U$ 作为实标量对角阵。沿第二轴增加复场参数 $\mathrm i v_a$，同步沿第一轴增加 $v_a$。令 $V$ 为相应槽对角阵。反对称阵左乘 $-L_1$ 后变为
$$
          U-L_2 C+(I+S)V,\qquad S=-\mathrm i L_3 .
$$
$S$ 是 Hermite 对合，与 $L_2$ 反交换。令 $R=(U-L_2 C)^{-1}$，有 $SRS=R^*$。因此把 $R$ 压到 $S$ 的 $+1$ 空间，只留下其 Hermite 部分。该部分也与 $L_2$ 交换，且与 $S$ 交换，压缩后在逐槽相同基下等同于复块矩阵 $P$。具体可从 $L_2$ 的 $+\mathrm i$ 空间取任意单位向量 $v$，用 $(v+Sv)/\sqrt2$ 等距送到 $S$ 的 $+1$ 空间，逐槽计算内积。于是按行列式引理，对应的 Pfaffian 比为
$$
              \det(I+2PV)^{1/2}.                                  \tag{5}
$$
平方根取零处为一的支。对非负 $V$，右边是四元数 Hermite 阵 $I+2V^{1/2}PV^{1/2}$ 的 Moore 行列式，记为 $\det_{\mathbb H}$。即它按每个成对复本征值取一份相乘。对角变量展开的每个子集 $J$ 的系数为 $2^{|J|}\det_{\mathbb H}P_{J,J}$。这可直接由 (5) 得到，每个槽的复秩是二，平方根本身是多项式，故逐槽至多一次。把其余变量置零，再读最高次即是所给系数。

现在取各点有限多个有标号的同号腿 $k_i$，逐点单射到槽，像集记作 $J$，保留不同标号的重数。按 $v_a=v_{i(a)}$ 求导，单点泛函对应的插入是 $2(S_i^1+\mathrm i S_i^2)$。据 (4)–(5)，
$$
    \boxed{\quad
      \left\langle\prod_i z_i^{k_i}\right\rangle
       =\lim_{m\to\infty}\mathbb E_m
                   \sum_{J}^{k}\det_{\mathbb H}P_{J,J}.
    \quad}                                                         \tag{6}
$$
$z_i=(X_i+\mathrm iY_i)/r_i$。一、二阶正好是 (2) 第一、三行。

## 横向响应

单独在第二轴沿 $\mathrm i V$ 增场时，左乘后的变化为 $SV$。在 $L_2$ 的特征空间分解下它完全在非对角块，所以逐记录的对数 Pfaffian 一阶为零。其负二阶导数为
$$
       \tfrac12\operatorname{tr} R S V R S V
            =\tfrac12\operatorname{tr} R V R^* V
            =\sum_{a,b}\|G_{ab}\|_{\rm HS}^2 v_a v_b .
$$
首两个迹取 $4m$ 乘点数的复化矩阵。两个 $L_2$ 空间的贡献相同，因为两块互为伴随。还有 $\|G_{ab}\|_{\rm HS}^2=\|G_{ba}\|_{\rm HS}^2$，由 $G=P-\mathrm i Q$ 及两四元数块内积的迹为实，二者都等于 $2(|P_{ab}|^2+|Q_{ab}|^2)$。另一边按原角积分，负二阶导数的极限是 $4\sum_{ij}v_i v_j\langle Y_iY_j\rangle/(r_i r_j)$，这就证明 (2) 的第二行。

## 删去两个槽的独立性

这里不要求两槽异侧。由
$$
       P^{-1}=U+C U^{-1}C,\qquad
       \det_{\mathbb H}P=\det_{\mathbb H}U/D
$$
和主子式互补，有
$$
      D\det_{\mathbb H} P_{J,J}
           =\det_{\mathbb H}U\,
                  \det_{\mathbb H}(P^{-1})_{J^c,J^c} .              \tag{7}
$$
证明只须平方后用通常复行列式，正定性给定平方根符号。右边不含 $C_{J,J}$，故给定全部对角元后，按该权倾斜不会改动 $J$ 内普通高斯块的分布。特别在 $a,b$ 底点不同且相邻时
$$
          \mathbb E_m |C_{ab}|^2 d_{ab}
                       = c_{i(a)i(b)}\mathbb E_m d_{ab}.
$$
这一步没有槽数因子。另一方面，若直接对 (3) 用三角不等式，槽数 $m$ 本身不一致有界，且一般 $P_{ab}\ne0$。尚须控制跨槽相干项，才能将高斯积分的等式用于整个角响应。
