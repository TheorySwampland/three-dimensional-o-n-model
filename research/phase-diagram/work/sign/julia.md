# 两个实垂直场下空轴二点的平方根差

**研究推导，待复核。** 用[空轴三点比较](bridge.md)的有限图。$X$ 是空轴，普通边、单点二次项相同，垂直场表分别为 $b^0,b^1$，其余相互作用不改。记 $H_i=|b_i^1-b_i^0|$，$T_{xy}^k=\langle X_xX_y\rangle_k$。允许纯纵向 Ising 号点，在它们上面不改垂直场。则
$$
 \boxed{\quad
 \left|\sqrt{T^1_{xy}}-\sqrt{T^0_{xy}}\right|
       \le \min\left\{
          \sum_i H_i\sqrt{T^0_{xi}T^1_{iy}},
          \ \sum_i H_i\sqrt{T^1_{xi}T^0_{iy}}
                 \right\}.
       \quad}                                                       \tag{1}
$$
没有点数或边强系数。两边都在原图测量，不用删点或改小耦合。注意这里是两个和的较小者，尚未把最小值移入逐点求和。

## 多个右半平面的边界比较

设 $F$ 在 $m$ 个右半平面的乘积上全纯且实部非负。在两个边界点 $\mathrm i a,\mathrm i b$ 附近可解析延拓，且在这两点取纯虚值，$a,b$ 为实表。令
$$
       A_j=(\partial_j F)(\mathrm i a),\qquad
       B_j=(\partial_j F)(\mathrm i b).
$$
则 $A_j,B_j$ 为非负实数，且
$$
       |F(\mathrm i a)-F(\mathrm i b)|
                 \le \sum_j|a_j-b_j|\sqrt{A_j B_j}.                \tag{2}
$$
非负性和实值由边界处沿实法向与虚切向取导得到。取两张正表 $u,v$，分别从 $\mathrm i a+t u,\mathrm i b+t v$ 入射。右半平面两点的距离读数取 $|z-w|/\sqrt{\Re z\Re w}$，是伪双曲距离的递增函数。对 $F$ 用 Schwarz–Pick，右边取所有输入读数的最大值。事实上将第一个输入移到多圆盘原点，第二个输入的每个分量都除以最大模即给一条穿过二者的解析圆盘。乘 $t$ 后取 $t\downarrow0$ 得
$$
   |F(\mathrm i a)-F(\mathrm i b)|
        \le\sqrt{(u\cdot A)(v\cdot B)}
                 \max_j\frac{|a_j-b_j|}{\sqrt{u_jv_j}} .
$$
当各项非零，取 $u_j=|a_j-b_j|\sqrt{B_j/A_j}$，$v_j=|a_j-b_j|\sqrt{A_j/B_j}$。若有零项，可先把 $|a_j-b_j|,A_j,B_j$ 都增大同一个正数，在右边优化再取极限。常数函数直接成立。

## 同时在接收端加一个独立变量

先设 $x,y$ 为两个不同 Ising 号点，记号为 $\sigma_x,\sigma_y$。仅在 $H_i>0$ 时置 $e_i=(b_i^1-b_i^0)/H_i$。在这些点让两个独立右半平面变量 $p_i,q_i$ 给出场
$$
       \frac{p_i+q_i}{2}X_i+
        \left(b_i^0+\frac{p_i-q_i}{2\mathrm i}e_i\right)\!\cdot V_i .
$$
这满足[球面场锥](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)。另在 $y$ 把权乘 $1+z\sigma_y$，也取 $\Re z>0$。令 $F$ 为 $\sigma_x$ 的均值。则 $F$ 在整个乘积域全纯且实部非负。事实上，负号权与正号权之比 $w=(1-z)/(1+z)$ 在单位圆盘。除 $z=1$ 直接钉正外，可写成实部为正的纵场。再在 $x$ 加临时纵场并用[辅助号比较](terminal.md#一维半平面界)，撤去零场位置的正则化小场时，实的 $p_i=q_i>0,z=1$ 处配分为正，排除恒零。由两种 $x$ 号的配分比模至多一得所需实部结论。

第一端点取 $p_i=q_i=z=0$。第二端点取 $p_i=\mathrm i H_i,\ q_i=-\mathrm i H_i,\ z=\mathrm i r$，$r>0$。这两处归一分母均严格正，因原两张图中 $\langle\sigma_y\rangle=0$。两端 $F$ 分别为 $0,\mathrm i r T^1_{xy}$，关于 $z$ 的导数为 $T^0_{xy}, T^1_{xy}$。对 $p_i,q_i$ 的偏导还含垂直插入，单独看时未必是简单的纵向二点。由 (2) 前的非负性，它们在每端都是非负实数。故在同一位置两项用 Cauchy 可以合并，只需算两偏导之和，即沿 $X_i$ 的场导数。两端依次为
$$
                 T^0_{xi},\qquad T^1_{xi}+r^2 T^1_{xy}T^1_{iy}.
$$
后式用零场下三枚纵向插入的均值为零，且均值乘积要扣除。故 (2) 给
$$
 rT^1_{xy}\le
       r\sqrt{T^0_{xy}T^1_{xy}}
        +\sum_i H_i
                 \sqrt{T^0_{xi}\left(T^1_{xi}+r^2 T^1_{xy}T^1_{iy}\right)} .
$$
若 $T^1_{xy}>0$，除以 $r\sqrt{T^1_{xy}}$ 令 $r\to\infty$，得 (1) 的第一和控制正向差。否则该差已非正。交换 $x,y$，再交换两份图，得到整个 (1)。

普通球面点作端点时，加两枚新的 Ising 叶，各用强度 $\epsilon$ 的 $X$ 键连到 $x,y$，即使 $x=y$ 也取两枚叶。将 (1) 应用于这两叶。积分叶后带来的公共权趋于一，每个带号的叶插入给 $\tanh(\epsilon X_x)$ 或 $\tanh(\epsilon X_y)$。除以 $\epsilon$ 取极限即得原图结论。这也可用于原来的 Ising 端点。

## 同时增加一个正交方向

在普通点积图上，假设两张图都留出 $X$ 轴，第一图还留出 $Y\perp X$，第二图加 $Y(H)$，$H_i\ge0$。没有二次势。由共同转动及[右半平面比较](wedge.md#一条右半平面曲线)，
$$
           \sum_i H_i T^1_{iy}=\langle Y_y\rangle_1
                       \le\min\left(1,\sum_i H_i T^0_{iy}\right).
$$
故 (1) 直接给出
$$
    \left|\sqrt{T^1_{xy}}-\sqrt{T^0_{xy}}\right|^2
         \le\min\left\{\sum_i H_i T^0_{xi},\sum_i H_i T^0_{yi}\right\}.
                                                                    \tag{3}
$$
若只关心一端 $x$ 对 $H$ 的弱接触，上式不损失另一端的点数。两张非负表 $f,g$ 取代端点也有
$$
 \left|\sqrt{f^{\mathsf T}T^1 g}-\sqrt{f^{\mathsf T}T^0 g}\right|
       \le \sum_i H_i\sqrt{(T^0 f)_i(T^1 g)_i}.
$$
只须将 (1) 看成以 $(x,y)$ 为分量、乘 $\sqrt{f_xg_y}$ 的向量不等式，用三角不等式。交换两端或交换两图亦可。
