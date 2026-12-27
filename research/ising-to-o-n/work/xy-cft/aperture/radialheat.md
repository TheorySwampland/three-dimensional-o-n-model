# 径向双白表的同阶转移，无例外输出

**原格推导，待复核。** 对[有限段标记](radialmark.md)的有空隙径向环，附加一整张逐点横色白表后，从纵色传递只读纵色的事件。两组确定精度，逐点报告数任意。代价按环数指数增长，指数系数随横向增益趋零。本页不再像[自适应表 (5)](radialcost.md#保留确定增益的输出集)那样要求去掉高权输出，代价是纵色增益按自身环的单位也须充分小。

## 结论

在三维临界最近邻零场自由 XY 上取 $R_i=16^i R_0$，$0\le i<J$，$A_i=\{x:R_i\le |x|_\infty\le 2R_i\}$。$R_0$ 为正整数，$X_l$ 为全格无场点积盒和。先读

* 第一色逐点高斯表 $D_*$，第 $i$ 环上精度至多 $v/X_{R_i}$；
* 第二色逐点高斯表 $U$，第 $i$ 环上精度至多 $\eta/X_{R_i}$。

两份表取同一自旋，表中各噪声独立标准高斯。用两组独立的私有标准高斯 $N_1,N_2$ 再作
$$
             D=r_1 D_*+\sqrt{1-r_1^2}N_1,\qquad
             S=r_2 U+\sqrt{1-r_2^2}N_2 .
$$
固定 $1<p<\infty$，令 $q=(1+p)/2,\ u=p/q$。有常数 $c_p,C_p>0$，只要
$$
                  0<v,\eta\le c_p,\qquad 0\le r_1,r_2\le c_p ,
$$
对任一只读 $D$ 的事件 $H$，若每个 $D_*$ 的实函数 $h$ 满足
$$
              \|\mathbf1_H E[h\mid D]\|_u\le\epsilon\,\|h\|_u ,
$$
则对任一 $g=g(D_*,U)$ 有
$$
   \boxed{\quad
      \|\mathbf1_H E[g\mid D,S]\|_p
       \le C_p e^{C_p\eta^{2/9}J}\,
                            \epsilon^{1/(2q)}\|g\|_p .
          \quad}                                                   \tag{1}
$$
不要求 $g$ 有高于 $p$ 的矩。两表均可在事先选定的位置令精度为零。本页先取含所有环及其固定扩大区的有限完整自由图，常数与外部无关；全格版本由固定有限报告表的自由穷竭得到。

## 只按相交位置选择区间

在 $D$ 已知后取
$$
     K_{ij}^2=\sum_{x\in A_i,y\in A_j}
           \frac{\Gamma_{xy}^2}{X_{R_i}X_{R_j}},
                 \qquad \Gamma_{xy}=E[Y_xY_y\mid D].
$$
$K_{ij}$ 用[只读本段的 $L_{ij}$](radialmark.md#试验与结论)上盖。给 $B\ge1$，称 $[i,j]$ 为坏段若
$L_{ij}>B(1+j-i)^{-4}$。从最长的坏段起依次选取，每次删掉与已选段相交的候选；平局用固定次序。得到不交的段族 $\mathcal J$。令 $F$ 为选取的每一段向两侧各扩一段自身长度后的并，截断到现有环号。令 $G$ 为其补集。则每一坏段都在 $F$ 内，
$$
            |F|\le3\sum_{I\in\mathcal J}|I|,\qquad
            K_{ij}\le B(1+|i-j|)^{-4}\quad(i,j\in G).
$$
以下对每一种可能的段族分别计算，$F,G$ 取该种选择给出的确定集合。选择事件记作 $E_{\mathcal J}$。不在这一事件内假设各段独立。由[不交段 (2)](radialmark.md#试验与结论)，有
$$
          \Pr(E_{\mathcal J}\mid D_G)
                 \le\prod_{I\in\mathcal J}C B^{-2}e^{-c|I|}.
                                                                    \tag{2}
$$
用到的只是被选段确实坏，选择的其它限制均可丢去。

给 $D$ 后，写 $U$ 相对纯噪声的联合密度为 $a_D$，其 $G$ 边缘为 $a_{D,G}$。若 $\eta B$ 充分小，在 $E_{\mathcal J}$ 上对任一事先指定的有限组实数 $s$ 有
$$
             \int a_{D,G}^{s}\,d\gamma_G
                        \le e^{C_s(\eta B)^2 J}.                   \tag{3}
$$
确实每一环的点精度至多 $\eta/X_{R_i}$，横向二点的块范数至多 $\eta K_{ij}$，故直接由[分块重叠 (6)](bands.md#条件高斯密度)得到。此处给定的是全部纵色输出，先验中没有再给横色资料。

## 被选环的费用保留在条件平均中

把 $F$ 中各环按自身半径向内外加厚固定小比例，仍不碰别的环。记这些加厚区以外的全部真角为 $\xi$。给 $\xi,D$ 之后，$U_F$ 和 $U_G$ 独立，前者的相对密度只用 $\xi,D_F$，记为 $b_{\xi,D_F}$。给定 $D,U_G$ 后，$U_F$ 的密度为这一密度的后验平均。对 $s>1$ 或 $s<0$，由 Jensen 及 Cauchy，
$$
 \begin{aligned}
      \int a_D^s\,d\gamma
      &\le E\left[a_{D,G}(U_G)^{s-1}
                   \int b_{\xi,D_F}^s\,d\gamma_F\ \middle|\ D\right]\\
      &\le\left(\int a_{D,G}^{2s-1}d\gamma_G\right)^{1/2}
           \left(E\left[\left(\int b_{\xi,D_F}^s\,d\gamma_F\right)^2
                                               \middle|D\right]\right)^{1/2}.
 \end{aligned}                                                      \tag{4}
$$
右端第二因子记为 $W_{s,F}(D)$。对任意固定 $l\ge2$，不限制 $D$ 属于选择事件，有
$$
       E[W_{s,F}^l\mid D_G]\le\exp(C_{s,l}(v+\eta)|F|).             \tag{5}
$$
确实按 Jensen 及塔式法则，只需控制给定 $\xi,D_G$ 后
$\int b_{\xi,D_F}^s d\gamma_F$ 的 $l$ 阶矩。给定 $\xi$ 后，$D_G$ 与该段局部抽样无关。以 $p_\xi$ 表 $(D_F,U_F)$ 相对两份纯噪声积的密度，$d_\xi$ 为其第一份边缘密度。用 $b_{\xi,D_F}=p_\xi/d_\xi$ 及 Jensen，上述矩至多
$$
       \int p_\xi^{sl}\,d_\xi^{\,1-sl}\,d(\gamma_{D_F}\otimes\gamma_F).
$$
两因子由 Cauchy 及[纵横逐点表的固定阶界](radialmark.md#保留无号事件的全部一阶小量)的 (6) 第一项证明控制，每环只付 $e^{C_{s,l}(v+\eta)}$。各环在给 $\xi$ 后独立，得 (5)。这一步允许正负实阶，因为所需二阶重叠可先把原始增益放大任意固定倍。

## 两次降级

给 $D$ 后记 $b=E[g\mid D,U]$。用[偏转号转移](../column/flip.md#一般转移)的证明，在标准高斯测度上取 $P_{r_2}$。置 $u_0=(1+q)/2$。取 $r_2$ 足够小，由[高斯超收缩](thinning.md#小信噪比)，
$$
 \begin{aligned}
   E[|E[g\mid D,S]|^p\mid D]
       &=\int |P_{r_2}(b a_D)|^p(P_{r_2}a_D)^{1-p}\,d\gamma\\
       &\le \|b a_D\|_{u_0}^p
                    \left(\int a_D^{2-2p}\,d\gamma\right)^{1/2}\\
       &\le f(D)^u
            \left(\int a_D^{u_0(q-1)/(q-u_0)}\,d\gamma\right)^{p(1/u_0-1/q)}
                    \left(\int a_D^{2-2p}\,d\gamma\right)^{1/2},
 \end{aligned}
$$
其中
$$
           f(D)=E[|g|^q\mid D]=E[h(D_*)\mid D],
                       \qquad h(D_*)=E[|g|^q\mid D_*].
$$
第二行对密度的负阶用 Jensen，最后用 Hölder 和条件收缩。$f$ 的后一表示利用纵色降级不另读 $U$。

由 (3)–(5)，在 $E_{\mathcal J}$ 上，以上最末行至多
$$
                 e^{C_p(\eta B)^2 J} f(D)^u W_F(D),
$$
其中 $W_F$ 是所需两份 $W_{s,F}$ 的固定正幂的乘积，对任一固定 $l\ge1$ 有
$E[W_F^l\mid D_G]\le e^{C_{l,p}(v+\eta)|F|}$，由 Hölder 即得。

对纵色的降级还要一次局部的高阶换元。它只用 $F$ 中的报告。
$$
              E[f(D)^{2u}\mid D_G]
                     \le e^{C_p v|F|}
                              \left(E[h^u\mid D_G]\right)^2 .       \tag{6}
$$
给定 $D_G$，以 $X=D_{*,F}$ 为输入，$D_F$ 由它作私有高斯降级，$h$ 可先换为 $h_1=E[h\mid D_G,X]$。$X$ 的相对密度 $a$ 的任意固定正负阶积分至多 $e^{C_l v|F|}$，由给定 $\xi$ 后的局部界再混合。令 $u_1=(1+u)/2$，将 $r_1$ 取小到可从 $u_1$ 升到 $4u$。与本节第一式完全相同，先对 $P_{r_1}(a h_1)$ 作超收缩，再对 $a^{2-4u}$ 用 Jensen，最后以 $E[|h_1|^u\mid D_G]$ 配 $a$ 的固定正阶，得 (6)。

## 对全部选择求和

按 (2)、(5)、(6)，给定 $D_G$ 后使用次数 $2,4,4$ 的 Hölder，
$$
 \begin{aligned}
 E[\mathbf1_{E_{\mathcal J}} f^u W_F^2\mid D_G]
    &\le e^{C_p(v+\eta)|F|} E[h^u\mid D_G]\,
                        \Pr(E_{\mathcal J}\mid D_G)^{1/4}\\
    &\le E[h^u\mid D_G]\prod_{I\in\mathcal J}
                                     C_p B^{-1/2} e^{-c' |I|}.
 \end{aligned}                                                      \tag{7}
$$
此处把 $v,\eta$ 取成只依赖 $p$ 和尺度常数的充分小正数，用 $|F|\le3\sum |I|$ 吸收每段的指数费用，$B$ 尚未选定。再对实际律作 Cauchy，
$$
 \begin{aligned}
       E[\mathbf1_H \mathbf1_{E_{\mathcal J}} f^u W_F]
        &\le \big(E[\mathbf1_H f^u]\big)^{1/2}
                  \big(E[\mathbf1_{E_{\mathcal J}}f^u W_F^2]\big)^{1/2}\\
        &\le \big(E[\mathbf1_H f^u]\big)^{1/2}
                   \|g\|_p^{p/2}
                       \prod_{I\in\mathcal J} C_p B^{-1/4} e^{-c'' |I|}.
 \end{aligned}
$$
空族的乘积为一。对所有不交段族的这份乘积求和，至多为
$$
          \prod_{I\subset[0,J-1]\text{ 为非空段}}
                 (1+C_p B^{-1/4}e^{-c''|I|})
                           \le e^{C'_p J B^{-1/4}} .
$$
因此
$$
     \|\mathbf1_H E[g\mid D,S]\|_p^p
       \le e^{C_p J[(\eta B)^2+B^{-1/4}]}
                   \|\mathbf1_H f\|_u^{u/2}\,\|g\|_p^{p/2}.          \tag{8}
$$
取 $B=\eta^{-8/9}$，$\eta B$ 足够小使 (3) 可用。再以假设替换 $\|\mathbf1_H f\|_u$，用 $\|h\|_u\le\|g\|_p^q$，证明 (1)。

固定所有报告位置后，有限图的 (8) 先对有界标记传到全格。实际上每个有限输出密度及带标记密度由原角有限边缘和高斯核得到，原角有界，分母处处正，故可逐点极限并按高斯尾积分。再以截断传到 $L^p$ 标记，无须在有限图上预设全格的 $\epsilon$。该推导没有把带间隙的几何换成无间隙的整张细网，也没有给出只读 $D$ 的事件本身的概率或强弱条件上界。
