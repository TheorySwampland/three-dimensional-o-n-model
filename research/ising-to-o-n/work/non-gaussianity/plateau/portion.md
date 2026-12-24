# 磁极点上任意振幅选区的三个比例

**研究推导，待复核。** 取[磁极点的有限图列](../arrival/polemode.md#固定增边参数)，四分量，保留该页的极限次序及正秩一增边。原模型在三维最近邻、[偶周期磁化率端点](../../continuity/endpoint.md)下用 W 和可积二荷纪录。这里实际只用该页 (1) 的高斯向量、无迹二次型及各固定阶矩的收敛。以下任一 $o(1)$ 都可在任意固定有限阶平均范数中使用。

## 选区可以读哪些资料

用[两张输运表](rotate.md)的实轴 $X,Y,Z,W$，不带 $\sqrt2$，$f,w$ 分别取磁极点的 $F,H$。写
$$
 \begin{gathered}
    A=(X,Y),\qquad B=(Z,W),\qquad
      z_i=X_i+\mathrm iY_i,\qquad z'_i=Z_i+\mathrm iW_i,\\
    M_A=(X_f,Y_f),\qquad M_B=(Z_f,W_f),\qquad
      U_A=|M_A|^2,\qquad U_B=|M_B|^2.
 \end{gathered}
$$
给出全部 $r_i=|A_i|^2$ 和独立随机数，帽号表示这些资料下的条件平均。记 $R_A=\widehat U_A,\ R_B=\widehat U_B$。允许用这些资料选取一张任意的权表 $S_i\in[0,1]$。例如只以 $r$ 为输入、任意自适应速率的振幅报告可以用于选权。令
$$
    D_A(S)=\sum_i w_i S_i z_i^2,\qquad
    D_B(S)=\sum_i w_i S_i (z'_i)^2,\qquad
    T(S)=\sum_i w_i S_i A_i B_i^{\mathsf T}.
$$
用 $a_i,b_i,m_i$ 表[三个标记](rotate.md#一次旋转给两张表)。定义随机概率权
$$
    \nu_A(i)=\frac{w_i a_i}{\sum_j w_j a_j},\qquad
    \nu_B(i)=\frac{w_i b_i}{\sum_j w_j b_j},\qquad
    \nu(i)=\frac{w_i m_i}{\sum_j w_j m_j}.
$$
若分母为零则任取确定的概率权，这种事件的概率趋零。写 $\nu(S)=\sum_i\nu(i)S_i$ 等。

## 条件比例

均匀于允许的选权，
$$
  \boxed{\begin{aligned}
      D_A(S)&=\nu_A(S)\,z_f^2+o(1),\\
      D_B(S)&=\nu_B(S)\,(z'_f)^2+o(1),\\
      T(S)&=\nu(S)\,M_A M_B^{\mathsf T}+o(1).
  \end{aligned}}                                                     \tag{1}
$$
均匀指对所有选权取误差范数的上确界，不把上确界放进含有实际角度的期望。系数所用的三张表在给定 $r$ 时已经确定。

先说明各个坐标。给出逐轴绝对值和按[四套符号](../arrival/polemode.md#条件符号的后果)所开的边。每轴取磁质量最大的块。对任意两轴 $E,F'$，在
$$
                 \sum_i w_i S_i E_i F'_i
$$
中只保留两枚最大块的交，其余项二阶误差趋零。事实上，不带 $S$ 时由所引页 (4) 及非最大块质量的平方和趋零即得。带 $S$ 时，按各块的独立符号取平均，每对块的系数都非负且只减小。给每份偶次矩展开后也只减小，故由全表的高矩及插值，所述误差在各固定次范数都趋零。最大块项的大小介于零与不带 $S$ 的同项大小之间，符号相同。不带 $S$ 的整式为 $E_fF'_f+o(1)$。因此在任一共同极限中，所选坐标一定落在零与 $E_fF'_f$ 之间。

对保持 $A,B$ 两块的任意共同旋转，$r$ 及选权不变，故以上结论可在可数稠密角上同时成立，随后用连续性放到全部角。只需对有限维的 $M_A,M_B,D_A(S),D_B(S),T(S)$ 取共同聚点，这些量各有高矩。确实组内二荷实部也是把两轴转动 $\pi/4$ 后的非对角项。

对于 $T$ 的任意极限值 $T_*$ 和任意两单位向量 $v,u$，$v^{\mathsf T}T_*u$ 落在零与 $(v\cdot M_A)(u\cdot M_B)$ 之间。在两侧各取一根正交方向，就知 $T_*=\theta M_A M_B^{\mathsf T}$，$0\le\theta\le1$。对于 $D_A(S)$ 的极限，每个角 $\phi$ 下的虚部 $\operatorname{Im}(e^{2\mathrm i\phi}D_A)$ 落在零和 $\operatorname{Im}(e^{2\mathrm i\phi}z_f^2)$ 之间。取使后者为零的角即得同样的比例结论。$D_B$ 亦同。到这里比例仍可以依赖实际角度。

## 消去比例里的角度随机性

先由[径向方差](rotate.md#磁极点上径向表的正总量趋零)得
$$
                   U_A-R_A=o(1),\qquad U_B-R_B=o(1).
$$
在给定 $r$ 后，$\|T(S)\|_{\rm F}^2$ 是非负系数 $w_iw_j S_iS_j$ 乘以下各项之和，
$$
                         (A_i\cdot A_j)(B_i\cdot B_j).
$$
任意两项的条件协方差非负，因为每一块都只用角差余弦，角均值非负，且圆周 Ginibre 给同块的协方差非负。两块给定 $r$ 后独立。故
$$
       \widehat{\operatorname{Var}}(\|T(S)\|_{\rm F}^2)
                   \le\widehat{\operatorname{Var}}(\|T(1)\|_{\rm F}^2).
$$
右侧的均值趋零，因为 $\|T(1)\|_{\rm F}^2=R_A R_B+o(1)$。同一证明用于 $|D_A(S)|^2,|D_B(S)|^2$，只需将各项换成一块上二倍角差的余弦，右侧的两份全表分别逼近 $R_A^2,R_B^2$。于是每一份范数与其条件二次均值的平方根相差 $o(1)$。这是由 $|\sqrt x-\sqrt y|^2\le|x-y|$ 及高矩插值得到的。

对 $T$，取 $\widehat{\|T(S)\|_{\rm F}^2}^{\,1/2}/\sqrt{R_A R_B}$ 在 $[0,1]$ 内的截断作为比例。分母为零时取零。$R_A,R_B$ 趋于独立的 $\chi^2_2$，故可先在两者远离零时用上一节的聚点结论。这样在每个共同极限中所取比例一定等于 $\theta$。同样对 $D_A,D_B$ 取各自范数之比，得到 (1) 形式的逼近，三比例只读 $r$ 及用于选权的随机数。

最后在 $T$ 的第一行第一列乘 $X_fZ_f$ 再取条件均值。左端成为 $\sum_i w_i S_i m_i$，右端为所取比例乘 $R_A R_B/4$ 再加 $o(1)$。在 $D_A$ 中，取虚部的一半，乘 $X_f Y_f$ 再平均，用 $\widehat{X_f^2Y_f^2}=\widehat{U_A^2}/8=R_A^2/8+o(1)$。$D_B$ 同理。因此
$$
       \sum_i w_i a_i=R_A^2/8+o(1),\qquad
       \sum_i w_i b_i=R_B^2/8+o(1),\qquad
       \sum_i w_i m_i=R_A R_B/4+o(1).
                                                                    \tag{2}
$$
三份有界比例可分别换为 $\nu_A(S),\nu_B(S),\nu(S)$，即得 (1)。若均匀性失败，取一列违反的选权并重复同一聚点论证即可。

## 两张输运表的极限

对格点矩阵 $P$ 写
$$
          [P](S,V)=\sum_{ij} w_i w_j S_i V_j P_{ij},
$$
$V$ 是另一份允许的选权。沿用[输运式 (1)、(6)](rotate.md)的 $C,L,K$，则
$$
  \boxed{\begin{aligned}
     [K](S,V)&=\tfrac14 R_A R_B\,\nu(S)\nu(V)+o(1),\\
     [L](S,V)&=\tfrac18 R_A^2 R_B\,\nu(S)\nu(V)+o(1),\\
     [C](S,V)&=\tfrac18 R_A^2 R_B\,\nu_A(S)\nu(V)+o(1).
  \end{aligned}}                                                     \tag{3}
$$
例如 $[L](S,V)$ 为 $2X_fY_f T(S)_{11}T(V)_{21}$ 的条件均值，$[C](S,V)$ 是 $X_f Z_f\operatorname{Im}D_A(S)\,T(V)_{21}$ 的条件均值。代入 (1)，用两块转角不变及径向逼近即可。对 $B$ 块交换相应记号。组内二荷表 $\widehat{X_i Y_i X_j Y_j}$ 同理给 $\tfrac18R_A^2\nu_A(S)\nu_A(V)+o(1)$。这里 (3) 已经取过条件均值，所以可在误差的期望内对 $S,V$ 取上确界。确实格点有限，最大绝对值可用两张零一表达到，按 $r$ 可测选取即可。

两张输运表的差满足
$$
       \mathbb E\sum_j(C_{ij}-L_{ij})\partial_j\psi(r)=0
$$
对每一个 $i$ 及每个固定图上的光滑测试都成立。但只由 (3) 不能在给定 $r$ 后将两张表相等。若要以此消去 $\nu_A-\nu$，还需处理以 $r$ 选取 $S_i$ 时其空间导数与表差的配对。

## 取两份递增逼近的斜率

取[单向热流逼近](lipschitz.md#秩一增边后)给出的光滑 $F_*(r)$，逼近 $U_A/2$，在 $w_i>0$ 的位置用
$$
                S_i=\partial_i F_*/w_i,\qquad 0\le S_i\le1 ,
$$
其余位置置零。记 $M=(X_f,Y_f,Z_f,W_f)$。则对任意固定连续且至多多项式增长的实测试 $g$，
$$
          \boxed{\qquad
             \mathbb E[(\nu(S)-\tfrac12) g(M)]\to0 .
                  \qquad}                                         \tag{4}
$$
这里只给出对磁向量的弱结论，未断言 $\nu(S)$ 的方差趋零。

确实令 $\mathcal R X=Z,\ \mathcal R Z=-X$，则
$$
        \mathcal R F_*=2T(S)_{11}=2\nu(S)X_f Z_f+o(1),\qquad
                    \mathcal R (U_A/2)=X_f Z_f .
$$
在有限图共同旋转不改变原律，故乘任意光滑紧支 $g(M)$ 以后，两导数之差的均值可将 $\mathcal R$ 换到 $g$ 上，利用二阶逼近即得零极限。在 $X_f Z_f$ 远离零时可在测试中除去该因子。由磁向量的连续高斯极限、全部固定阶矩及 $0\le\nu(S)\le1$ 去截断，即得 (4)。此证明只用梯度有界及原函数的二阶逼近，故也适用于[多仿版本](lipschitz.md#还可令每个坐标至多一次)。

## 保持整个磁向量不变的转动

以下是辅助的二阶恒等式。令 $J(x,y)=(-y,x)$，
$$
        e_A=JM_A,\quad e_B=JM_B,\qquad
        p_i=e_A\cdot A_i,\quad q_i=e_B\cdot B_i .
$$
令 $\mathscr R$ 同时在每一点作用为
$$
        \mathscr R A_i=e_A q_i,\qquad
                    \mathscr R B_i=-e_B p_i .
$$
它的生成矩阵为实反对称矩阵，且 $\mathscr R M=0$。给定 $M$ 以后原律对所有固定 $M$ 的正交变换不变。例如可以先将原样本另乘独立的 Haar 正交矩阵，条件到其磁方向后还剩下稳定子群的 Haar 律。因此沿此流的分部在每一固定有限图上成立。也可直接把生成矩阵写成四个固定旋转，系数分别是 $(e_A)_a(e_B)_b$，这些系数在相应的 $a,b$ 两轴旋转中都是常数。

对任意光滑 $F(r)$ 以及任意有界的磁向量测试 $g(M)$，
$$
  \mathbb E g(M)\left[
      \sum_i\partial_i F\, (U_A q_i^2-U_B p_i^2)
         +2\sum_{ij}\partial_{ij}F\,p_iq_i p_jq_j\right]=0 .         \tag{5}
$$
因为 $\mathscr R r_i=2p_iq_i$，$\mathscr R p_i=U_A q_i$，$\mathscr R q_i=-U_B p_i$，对 $F$ 求两遍导数即可。

若 $F=F_*$，在第一项还可用 (1) 得到
$$
 \begin{aligned}
  \sum_i\partial_i F_*(U_A q_i^2-U_B p_i^2)
     =U_A U_B\left[
        -\sum_i w_i S_i(r_i-\tfrac12)
                 +\tfrac12 U_A\nu_A(S)-\tfrac12 U_B\nu_B(S)
                    \right]+o(1).
 \end{aligned}                                                       \tag{6}
$$
的确 $2p_i^2=U_A r_i-\operatorname{Re}(\bar z_f^{\,2}z_i^2)$，另一块同理。对于第二项，$p_iq_i$ 的每个允许的选区和都趋零，因为 $e_A^{\mathsf T}T(S)e_B=o(1)$。但 $\partial_{ij}F_*$ 在除以 $w_iw_j$ 后未有一致界，不能直接将 (5) 第二项略去。
