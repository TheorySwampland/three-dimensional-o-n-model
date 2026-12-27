# 额外留出的坐标可在平均后给出有号二次型余量

**研究推导，待复核。** 任意有限零场铁磁球面图。写自旋列为 $(Z,B,U)$，其中 $Z$ 有 $k$ 列、$B$ 有 $m\ge1$ 列、$U$ 有 $d\ge2$ 列。给定 $Z$ 后，后两组列仍共同旋转不变；以下甚至只需这一事实。对任意实对称测试矩阵 $A=A(Z)$，取
$$
       C_D=\operatorname{tr}(U^{\mathsf T} A U),\qquad
       C_B=\operatorname{tr}(B^{\mathsf T} A B),\qquad
       W=E[(T^{\mathsf T}AY)^2\mid Z,B],
$$
$T,Y$ 为 $U$ 两列。则
$$
 \boxed{\quad
       E\operatorname{Var}(C_D\mid Z,B)
                \le 2d(1+d/m) E W .
              \quad}                                               \tag{1}
$$
实际上可在给定 $Z$ 后使用。$m>2$ 时，(1) 相当于[单列判据](column.md#一列可见时的平方公式和消除剩余信号的二次型判据)上的系数
$$
               r=\frac{2(1+d/m)}{d+2}<1 .
$$
允许 $A$ 自适应读 $Z$，但要留出 $B$ 不读。这里测试矩阵不必支在实际边上，没有[边计数](risk.md#另给一份确定系数的能量比较)中的同副本误差。

确实用 $(d/m)C_B$ 作预测。任意两根不同的后组列的单列二次型之差，平方均值都等于 $4E[W\mid Z]$，只须把这两列转过 $\pi/4$。$C_D-(d/m)C_B$ 是系数和为零的线性组合，系数平方和为 $d+d^2/m$。故其条件平方均值为 $2d(1+d/m) E[W\mid Z]$，证得 (1)。

## 标量测试

取 $k=1$、$Z=z$，$A=\nabla^2\psi(z)$。定义
$$
     \widetilde L_U\psi
       =\sum_i z_i\psi_i-\frac{C_D}{d},
       \qquad L_U\psi=E[\widetilde L_U\psi\mid z,B].
$$
在给定 $B$ 后，$z$ 与 $U$ 之间仍能共同转动，不要求各点总长度为一。[球面平方式](column.md#只读一根轴)原样适用，故
$$
 \boxed{\quad
    \|L_U\psi\|_2^2
      \ge \Gamma_U(\psi)+(1-2/m)\, E W ,
      \qquad
    \|\widetilde L_U\psi\|_2^2
       =\Gamma_U(\psi)+(1+2/d)\, E W ,
        \quad}                                                     \tag{2}
$$
$\Gamma_U(\psi)=E[(\sum_i T_i\psi_i)^2]$。对 $m>2$ 于是有一致的二阶估计，且不需逐图检查隐藏角体系的有号条件。

与[从单列消去共同不变量](column.md#从单列消去共同不变量)相比，缺口是像空间。$L_U\psi$ 一般仍然读 $B$。若按给定 $B$ 使用像的稠密性，解出来的 $\psi$ 也会读 $B$，从而失去 (1) 的假设。若先将 $L_U\psi$ 投影回 $z$，平方范数可能再下降，(2) 不再是该投影的下界。故这里不能直接得到四轴更新的全体积谱隙。
