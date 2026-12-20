# 共同形式端点仅接两处时的联合凹性

使用[高斯径向矩](vertex-disk.md#高斯径向矩)中的有限多项式。设 $C=AA^{\mathsf T}$ 有逐项非负分解。单点次幂先取一，设 $h_i\in\mathbb R^2$，$c_i\ge0$，令
$$
         H(v,q)_{ij}=h_i\cdot h_j+(c_i h_j+c_j h_i)\cdot v+c_i c_j q,
                \qquad q>|v|^2.
$$
若 $c$ 的支撑至多有两点，则
$$
            [\textstyle\prod_i z_i]\,
            \frac{\exp\operatorname{tr}(H(v,q)(I-ZC)^{-1}Z)}
                 {\det(I-ZC)},\qquad Z=\operatorname{diag}(z_i),         \tag{1}
$$
在该域联合对数凹。这里允许其余内点及其平面场任意多，也允许 $c_i=0$ 的各处有任意非负整数次幂，直接[重复为克隆](vertex-disk.md#有向圈和路)即可。对支撑上的点，要求计算克隆后的总数至多为二。$C$ 正定且各次幂为一时 (1) 严格正，一般情形按乘性形式理解。

## 两点的矩阵读数

先设 $C$ 正定，$c_a,c_b>0$，其余分量为零。把平面向量视为复数，取中心圆复高斯 $\xi$，协方差 $C$。写
$$
        X=(\xi_a+h_a)/c_a,\qquad Y=(\xi_b+h_b)/c_b,\qquad
        p=\prod_{i\notin\{a,b\}}(\xi_i+h_i).
$$
以 $g(x)=(x,1)^{\mathsf T}$，定义
$$
  T(D)=\mathbb E |p|^2 (g(X)^*Dg(X))g(Y)g(Y)^*,
               \qquad
  K=\frac{K_{ab}}{c_a c_b}.
$$
这里 $K_{ab}$ 为[两探针的普通路权](two-probe.md#有限探针)。由[随机 Wick 泛函推出的探针判据](probe-takagi.md#对双探针的结论)，
$$
           \det T(D)\ge K^2\det D\qquad(\det D<0).                      \tag{2}
$$
平移探针对应输入输出端的行列式一的合同，缩放分别引入 $c_a^{-2},c_b^{-2}$ 的行列式因子，故 (2) 使用的是上面所写的 $K$。

置
$$
       D=\begin{pmatrix}1&v\\\bar v&q\end{pmatrix},
          \qquad J D=\operatorname{adj} D.
$$
则 (1) 除以 $c_a^2 c_b^2$ 后等于
$$
                 \mathcal Q(D)=\operatorname{tr}(D\,T(D))+2K\det D.     \tag{3}
$$

事实上，在真实平面场 $h+c v$ 上按[圈路展开](vertex-disk.md#有向圈和路)加入额外的秩一项 $(q-|v|^2)cc^{\mathsf T}$。被指定到这项上的路只能是 $a,b$ 的单点路，或以这两点为端点的普通路，后者有两个方向。把无指定路与只含指定单点路的情形合并，得到
$$
     \mathbb E |p|^2 (|X+v|^2+q-|v|^2)(|Y+v|^2+q-|v|^2),
$$
即 (3) 第一项。确实，在真实平面上，生成函数由计算
$\mathbb E\exp(\sum_i z_i|\xi_i+h_i+c_i v|^2)$
得到，指数内的场矩阵只读实对称部。取单点路正是删去该点的绝对平方因子。以 $a,b$ 为两端的普通路则给 $2K(q-|v|^2)$。这就证明 (3)。

## 一张不变超平面

以下证明适用于满足 (2) 的任意严格保正映射 $T$，不要求它自伴。严格保正指每个非零半正定输入给出正定输出。上面的 $T$ 具有此性质，因为按正定协方差的密度积分，非零一次多项式的绝对平方几乎处处正。

二阶 Hermitian 实空间上，$J$ 为自伴对合，$[D,E]=\operatorname{tr}(D\,JE)$ 的正负惯性为 $(1,3)$，且 $[D,D]=2\det D$。令 $B=JT$，仍严格保正。取其相对于迹内积的伴随 $B^*$。对任意非零半正定 $L$ 及非零半正定 $D$，
$\operatorname{tr}((B^*L)D)=\operatorname{tr}(L B D)>0$，
故 $B^*$ 也严格保正。在迹一半正定紧凸集上，对
$L\mapsto B^* L/\operatorname{tr}(B^* L)$
用 Brouwer 不动点定理，得到正定 $L$ 使 $B^* L$ 与 $L$ 成正比。

于是 $\mathcal E=\{D:\operatorname{tr}(LD)=0\}$ 是 $B$ 不变的三维实超平面，且其非零元素行列式都为负。因此 $-[\,\cdot,\cdot\,]$ 在 $\mathcal E$ 上正定。对 $D\in\mathcal E$，因 $\det BD=\det T(D)$，(2) 给出
$$
             -[BD,BD]\le K^2(-[D,D]).
$$
在该超平面作 Cauchy–Schwarz 得
$$
        \mathcal Q(D)=[D,BD]+K[D,D]\le0.
$$
故 $\mathcal Q$ 至多有一个正方向。它在正定锥内严格正，由此在该锥内对数凹。具体而言，在 $\mathcal Q(D)>0$ 处，把任意方向按 $\mathcal Q$ 的极化型分成 $D$ 的倍数与正交分量，后者的平方非正。于是对每个方向 $E$，
$\mathcal Q(D)\mathcal Q(E)\le\mathcal Q(D,E)^2$，
代入对数二阶导数即得结论。

将 $D$ 限制在 (3) 中的仿射截面就证明了所需的联合对数凹性。若仅一处为正，(1) 关于 $(v,q)$ 是非负仿射函数，也可添加一枚正系数再让其趋零。半正定协方差可加 $\epsilon I$ 后取极限。此次使用的是已进入 (1) 的形式端点系数 $c$，没有将其与线性变换前的系数混同。
