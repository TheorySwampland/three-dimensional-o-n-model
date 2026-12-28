# 同一应力的三点分解与 Ward 和式

**研究推导，待复核。** 在三维零场最近邻自由 XY 的 $\beta_\chi$ 取任一归一化共形不动磁聚点，每实分量二点系数一。取 [X627](../xy-cft/oddgain/fixed.md) 的真应力 $T$ 和 $C_T=9\Delta^2/(64\pi^2B)$。记 $T(A,x)=A:T(x)$，$K(x,y,z;A,B',C)$ 为三枚应力的期望，$A,B',C$ 可取任意实矩阵。则有**唯一一对实数** $n_B,n_F$，在所有互异的 $x,y,z$ 和所有极化上同时满足
$$
 \boxed{\qquad K=n_B K_{\rm sc}+n_F K_{\rm Maj},\qquad
          n_B+n_F=\frac{32\pi^2}{3}C_T .\qquad}                     \tag{1}
$$
两列分别为一个自由实标量与一个 Majorana 场的应力 Wick 三角。此处不涉及重合点或系数各自的符号。连续结论逐聚点成立。最后的原格全距离公式用 [W](../xy-cft/uniqueness.md#结论)，无须半径一模板。

## 两个自由单位

写 $S=4\pi$，$P(A)=(A+A^t)/2-I\operatorname{tr}(A)/3$，$I_x=I-2xx^t/|x|^2$。为固定两列的单位，在每个顶点以 $+$、$-$ 区分出边与入边的端点导数。先对各边独立求导，再合并同一顶点的位置。

* 实标量边为 $G(x,y)=1/(S|x-y|)$。顶点取
    $$
      P(A)_{ij}\left(\frac34\partial_i^+\partial_j^-
        -\frac18\partial_i^+\partial_j^+
        -\frac18\partial_i^-\partial_j^-\right).
    $$
    这是无迹极化下改进项 $-\partial_i\partial_j(\phi^2)/8$ 与一阶导数乘积的和。三角取一个环乘八，二点取双边乘二。
* 取 Pauli 矩阵 $\gamma_i$，Majorana 边为 $-\gamma\cdot\nabla_x G(x,y)$，顶点取
    $$
       \tfrac12 P(A)_{ij}\gamma_i(\partial_j^+-\partial_j^-).
    $$
    按顶点、出边依次作矩阵乘法，取迹的实部。三角取两个方向之和，二点取一个方向，每个环均乘 $-1/2$，含闭费米环的负号及 Majorana 半权。

令 $e=e_3$，$N=\operatorname{diag}(-1/2,-1/2,1)$，$D=\operatorname{diag}(1,-1,0)$，定义
$$
 F(A,B',C)=8 S^3 K(-e,0,e;A,B',C),\qquad
 a=F(N,N,N),\quad b=F(D,N,D).
$$
八是距离乘积的三次幂。依[自由场归一化][wick]、[轴上的 Wick 导数计算][reading]和[任意分离构形的核对][identification]，两列的二点系数都是 $C_*=3/(2S^2)$，即二点为
$$
       \frac{C_*}{|x-y|^6}\,P(A):(I_{x-y}P(B')I_{x-y}).
$$
三点的两个轴值满足
$$
       -32
       \begin{pmatrix} a_{\rm sc} & a_{\rm Maj}\\
                        b_{\rm sc} & b_{\rm Maj}\end{pmatrix}
       =\begin{pmatrix}675&540\\126&144\end{pmatrix}.                 \tag{2}
$$
特别是第二列已经按一份 Majorana 的权重计。

## 从轴上到所有互异点

使用 [Ising III 的通用三点引理][expansion]。它的前提只涉及一个实三线性核，具体条件可见[三点限制的六项核对][admissible]。在本模型中，[有限能带及应力辨认](../xy-cft/oddgain/fixed.md#有限带在真球上的矩)给出径向有限能带的有限维性、$B>0$ 和与六对应力的相同性。因此可用[多应力核](../xy-cft/stress/multiple.md)的独立缩宽及各阶微分。所得核光滑，各槽对称无迹、守恒，点与极化同时置换不变，最后一项也直接来自有限宽度磁矩。维三初级律给出共同相似变换的 $r^{-9}$ 权和反演的 $\prod_i|x_i|^6$ 权，极化各由相应的正交微分共轭。相似变换允许整个 $O(3)$。空间反射由磁标量与六对模板的反射律传入，故无须加入反射奇的三点结构。

列出该引理中和 Ward 计算有关的步骤。令 $\Pi=I-ee^t$，先将极化作 $P$ 投影。把一枚无迹对称矩阵分为
$$
       s_A=e^t A e,\qquad u_A=\Pi A e,\qquad
       H_A=\Pi A\Pi+\tfrac12s_A\Pi .
$$
在轴线上将距离因子一并抽出后三槽对称。由 $O(2)$ 的频率 $0,1,2$ 三块，[轴上分类][classification]给
$$
 F(A,B',C)=a\,s_A s_{B'}s_C
  +\sum_{\rm cyc}\left(
       \beta\,s_A\,u_{B'}\cdot u_C
      +\gamma\,s_A\,H_{B'}:H_C
      +\delta\,u_{B'}^t H_A u_C\right).
$$
故 $b=2\gamma$。[中槽散度的两次检验][constraint]为
$$
   \frac{\beta}{12}+\frac{2\gamma}{3}=0,\qquad
   \frac a9-\frac{\gamma}{3}-\frac{\delta}{4}=0 .
$$
于是 $\beta=-8\gamma$，$\delta=4(a-3\gamma)/9$。任一互异三点都可由反演与相似变换送至这条轴，故 $a,b$ 确定全部核。[两列在任意极化上的辨认][identification]使得这里的基底正是上述 Wick 三角。由 (2) 的行列式 $29160$，系数唯一且为
$$
       \begin{pmatrix}n_B\\n_F\end{pmatrix}=\frac{-32}{29160}
           \begin{pmatrix}144&-540\\-126&675\end{pmatrix}
           \begin{pmatrix}a\\b\end{pmatrix}.                         \tag{3}
$$

## 伸缩通量

这里须将包围**应力**的 Ward 式接到同一 $C_T$。在[多应力的局部共形运动 (5)](../xy-cft/stress/seam.md#其余应力点也可作局部共形运动)中取两枚应力、零磁窗。其[有限能带版本](../xy-cft/stress/remove.md#转接三个结论)的条件已由 X627 满足。取速度 $v(x)=\chi(x)x$，光滑紧支的 $\chi$ 在零旁为一，在 $y\ne0$ 旁为零。内端极化为无迹对称矩阵 $A$，外端极化为 $I_y A I_y$。内端的平移和旋转项为零，伸缩给三。外端无作用。因此
$$
 \int K(x,0,y; x(\nabla\chi(x))^t,A,I_y A I_y)\,d^3x
       =3 C_T |y|^{-6} A:A .                                       \tag{4}
$$
梯度中的纯迹项已消去，积分只用互离核。这正是[对角伸缩荷][charge]，故可接[通用 Ward 和式][sum]。

为核对符号与系数，取 $|y|>2$，让径向截断 $\chi$ 从一降至零的环集中在单位球。乘 $|y|^6$ 再送 $y$ 至无穷远，记反演图中外端为 $T(A,\infty)$。具体可选 $2e$ 为反演中心，球面和零的像与无穷远的像互离，且 $|y|/|y-2e|\to1$、$I_{y-2e}I_y\to I$。故由初级反演律在球面上一致取极限。取外法向 $\omega$ 得
$$
 \int_{S^2}\!\left\langle T(\omega\omega^t,\omega)
               T(A,0)T(A,\infty)\right\rangle dS(\omega)
             =-3 C_T A:A .                                          \tag{5}
$$
在五维无迹对称空间的一组标准正交基上对 $A$ 求和，被积函数即与方向无关。取 $\omega=e$，乘回 $S^3$ 后每项为 $F(ee^t,A,I_e A I_e)$。这是[反演图的轴上公式][classification]，也可把外端沿 $Re$ 送远，三边长的乘积为 $R(R-1)$。共轭 $I_e$ 只使 $u_A$ 反号。由于 $P(ee^t)=2N/3$，该项为
$$
             \tfrac23(a s_A^2-\beta |u_A|^2+\gamma H_A:H_A).
$$
由 $A:A=3s_A^2/2+2|u_A|^2+H_A:H_A$，三个平方量在基上的和分别为 $2/3,1,2$。于是 (5) 给
$$
         \frac{4}{9}(a+15\gamma)=-15 S^2 C_T .
$$
用 (2)–(3) 和 $\gamma=b/2$，左端为 $-45(n_B+n_F)/2$。这就证明 (1)，即 $C_T=C_*(n_B+n_F)$。

## 原格的两个轴值

用[原格定标 (7)](measurement.md#任意远距与三点读数)的对角型。可以固定充分大的六对模板，也可直接取[两条轴的键差 (6)](measurement.md#不用预选宽度的原格公式)及 $R=\lfloor\sqrt n\rfloor$。令 $D_{ij}=e_i e_i^t-e_j e_j^t$，按轴置换得 $D_{31},D_{32}$ 的读数，取其半和即得 $N$ 的读数。对 $A=N,D$ 分别计算
$$
     8S^3 E[\widehat T_n(A,-ne)\widehat T_n(N,0)
                                   \widehat T_n(A,ne)] .
$$
由三槽互离极限，两数依次趋于 $a,b$。代入 (3) 即给原格六自旋读数与定标用的二、四自旋期望所决定的 $n_B,n_F$。若只测第一个轴值，配合已测的 $C_T$，置 $s=C_T/C_*$，也有 $n_B=(-32a-540s)/135$，$n_F=s-n_B$。两种测法均不使用面元型模板。若固定用半径一的键差，则此处同样须有 $L_{X_1^D}\ne0$。

[wick]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/stress-tensor-lean/output/StressTensor/IsingIII/TTT/Wick/README.md
[reading]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/stress-tensor-lean/output/StressTensor/IsingIII/TTT/Wick/Reading.lean#L53-L83
[identification]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/stress-tensor-lean/output/StressTensor/IsingIII/TTT/Wick/Identification.lean#L26-L78
[expansion]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/stress-tensor-lean/output/StressTensor/IsingIII/TTT/Wick/Coefficient.lean#L23-L56
[admissible]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/stress-tensor-lean/output/StressTensor/IsingIII/TTT/Realization.lean#L25-L47
[classification]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/stress-tensor-lean/output/StressTensor/IsingIII/TTT/Classification.lean#L51-L71
[constraint]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/stress-tensor-lean/output/StressTensor/IsingIII/TTT/Constraint.lean#L21-L53
[charge]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/stress-tensor-lean/output/StressTensor/IsingIII/TTT/Ward/Charge.lean#L28-L33
[sum]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/stress-tensor-lean/output/StressTensor/IsingIII/TTT/Ward/Sum.lean#L39-L69
