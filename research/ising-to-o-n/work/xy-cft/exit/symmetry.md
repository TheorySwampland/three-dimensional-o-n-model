# 大壳上的对称二阶响应只剩自旋二

**研究推导，待复核。** 以下为[局部二阶算子方法](../separated/tensor.md#局部微分算子)的弱余项版。系数本身可发散，不取常数项，不假定有伸缩展开。对伸缩检测只须一个特殊共形截断。在径向平均后，一整份反对称张量可由它的一条自旋二迹控制。

## 分布余项

置 $\mathcal A=\{1/2<|x|<3\}$，所有微分和壳支撑都按这固定坐标。以 $\simeq$ 表两列分布之差在任意固定 $C_c^\infty(\mathcal A)$ 测试上趋零。允许取固定阶导数及乘固定光滑系数。重复指标求和。设
$$
 \begin{split}
    \mathcal B(u,v)=\int_\mathcal A
       \big(&u_i B^0_{ija}\partial_a v_j
           + u_i C_{ijab}\partial_{ab}v_j
           + (\partial_b u_i) D_{ijab}\partial_a v_j\big),
 \end{split}
$$
积分按分布配对。设对所有固定紧支速度 $u,v$，
$$
                     \mathcal B(u,v)-\mathcal B(v,u)\to0 .
                                                                    \tag{1}
$$
假定 $B^0,D$ 在 $j,a$ 上对称无迹，$C$ 在 $a,b$ 上对称，且
$$
                   2C_{ijjb}-C_{ibjj}\simeq0 .                     \tag{2}
$$
最后一条即 $C$ 与任一 $K_e(x)=2(e\cdot x)x-|x|^2 e$ 的二阶导数收缩为零，允许误差。

取径向 $\chi$，在单位球内为一，两倍球外为零，$v=\chi K_e$。令 $\eta\in C_c^\infty(\mathcal A)$ 在 $1\le|x|\le2$ 的邻域为一。对任一常向量 $p$，考虑
$$
             \mathcal I=\int_\mathcal A
                   p_i\eta\big(B^0_{ija}\partial_a v_j
                                      + C_{ijab}\partial_{ab}v_j\big).
                                                                    \tag{3}
$$
$\mathcal I$ 中**不**对 $\eta p$ 求导。记
$$
       A_{ijab}=C_{ijab}-D_{ij(ab)},\qquad
       \widetilde A_{ijab}=A_{(ij)ab},\qquad
       J_{ib}=\widetilde A_{ibjj}-\widetilde A_{jjib}.
$$
圆括号表示对称平均。若 $A$ 关于壳心按 $O(3)$ 的四阶张量协变，并且 $J\simeq0$，则
$$
                             \boxed{\ \mathcal I\to0.\ }            \tag{4}
$$
不假定 $A$ 的对称无迹四阶部分、纯标量部分或 $B^0$ 的任何一个分量本身收敛。

## 消去一阶

写 $B_{ija}=B^0_{ija}-\partial_b D_{ijab}$，仍在 $j,a$ 对称无迹。将 (1) 左边的导数全部从 $u$ 移去，分别读出含 $v$ 的二阶和一阶导数的系数，得到
$$
        A_{ijab}\simeq A_{jiab},\qquad
               B_{ija}+B_{jia}\simeq2\partial_b \widetilde A_{ijab}.
$$
严谨地，对任一固定 $u$，把 $v$ 的单一分量在其支撑邻域取为常数、坐标一次式、坐标二次式。依次扣去零阶、一次系数，整个过程只取有限个固定测试。因此无需有任何随参数增长的测试族界。第二式依 $i,j,a$ 三种换位相加减得
$$
       B_{ija}\simeq\partial_b L_{ijab},\qquad
           L_{ijab}=\widetilde A_{ijab}
                 +\widetilde A_{iajb}-\widetilde A_{jaib}.
                                                                    \tag{5}
$$
$L$ 在 $j,a$ 对称。因 $D$ 在 $j,a$ 对称无迹，对 $\partial_a K_e^j$ 的收缩恒零，其对 $\partial_{ab}K_e^j$ 的收缩也为零。故由 (2)，
$$
                 L_{ijjb}=2\widetilde A_{ijjb}
                                -\widetilde A_{jjib}\simeq J_{ib}.
                                                                    \tag{6}
$$

置 $E(v)_{ja}=\tfrac12(\partial_a v_j+\partial_j v_a)
                  -\tfrac13\delta_{ja}\operatorname{div}v$，支在 $\eta$ 恒为一处。因此 (3) 中可写
$$
         \mathcal I=\int p_i\big(B_{ija}E(v)_{ja}
                              +\eta A_{ijab}\partial_{ab}v_j\big).
$$
事实上把 $B^0$ 换成 $B$ 的补项是 $-D_{ijab}\partial_b E(v)_{ja}$，正好把 $C$ 换成 $A$。用 (5) 在 $E(v)$ 上分部积分，得
$$
   \mathcal I=
     \int p_i\eta\left[
        (\widetilde A_{ijab}-L_{ij(ab)})\partial_{ab}v_j+
                     \tfrac13 L_{ijjb}\partial_b\operatorname{div}v
                  \right]+o(1).                                    \tag{7}
$$
因 $\partial E(v)$ 也只在 $\eta=1$ 处，右侧不会出现 $\partial\eta$。第二项已由 (6) 控制。第一项的系数
$$
    \tfrac12\left(\widetilde A_{jaib}+\widetilde A_{jbia}
                 -\widetilde A_{iajb}-\widetilde A_{ibja}\right)
$$
只由 $\widetilde A_{ijab}-\widetilde A_{abij}$ 决定。

## 径向配对

固定非零 $x=rn$。在稳定 $n$ 的 $O(2)$ 作用下，三维对称二阶张量分解为 $\delta,n\otimes n$ 两个标量，法向和切向的交叉向量，及切向对称无迹张量。后两块为不同的实不可约表示，且各自的交错面积形式都被反射反号。因此其外平方中不变方向只有 $\delta\wedge(n\otimes n)$。这给出
$$
      \widetilde A_{ijab}-\widetilde A_{abij}
                   =\tfrac13\big(J_{ij}\delta_{ab}-\delta_{ij}J_{ab}\big).
$$
常数由缩并 $a=b$ 得到。分布情形可先对轨道按紧群平均，将任意测试限制到同一径向直线的稳定群不变子空间，因而公式仍成立。也可先在更小壳上作各向同性卷积再取极限。由 $J\simeq0$ 代入 (7) 得 (4)。
