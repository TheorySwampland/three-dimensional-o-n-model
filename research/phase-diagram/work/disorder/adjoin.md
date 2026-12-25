# 添一行一列与零场逆矩阵的温度响应

研究推导，待复核。用[零场方阵](resonance.md)的三个数域版本，$N=3,4,6$，$\delta=4,2,1$，$\alpha=N/2=1+2/\delta$。本页不用单点标签。先固定任意有限张非负标签列，允许重复，每列 $v$ 对应物理因子 $|\sum_i v_i s_i|^2$，矩阵中相应列在第 $i$ 点行上的元为模方均值 $v_i$ 的标准化高斯。用[固定重数的零阶律](../inequality/incidence.md#每条边给一列)，即对行数表 $n$ 和方阵 $X$ 按
$$
             \frac{\det(X^*X)^2}
                        {\prod_i n_i!(\alpha)_{n_i}}
$$
乘高斯测度，取 $\sum_i n_i$ 等于列数，最后归一。记 $Y=X^{-1}$，$E_i$ 为第 $i$ 点行投影，$Q_i$ 是在列空间上的对角阵，对角元为各旧标签列在 $i$ 的值，普通边时就是所有接触边的投影。令
$$
            G=Y^*Y,\qquad t=\operatorname{tr}G,\qquad
                         H_i=Y^* Q_i Y.
$$
所有含积迹均取实部。

## 转移公式

添一条给定非负列 $v$，$P=\sum v_j E_j$。记物理配分比为 $Z_v$，新方阵逆的模方和期望为 $\mathbb E_v t'$。则
$$
 \boxed{\begin{aligned}
       Z_v&=\mathbb E\sum_i
          \frac{\alpha v_i}{n_i+\alpha}
                         (v_i+\operatorname{tr} H_i P),\\
       Z_v\,\mathbb E_v t'
        &=\mathbb E\sum_i\frac{v_i}{n_i+\alpha}
           \left[\alpha(v_i+\operatorname{tr} H_i P)t
                 -(\alpha+1)\operatorname{tr}(H_i G P)
                 +(1+\operatorname{tr}H_i)(1+\operatorname{tr}G P)
           \right].
 \end{aligned}}                                                      \tag{1}
$$
尤其原物理读数 $g_{ij}=\langle s_i\cdot s_j\rangle$ 可按**任一端**读
$$
       \boxed{\qquad
          g_{ij}=\alpha\,\mathbb E
                \frac{\mathbf1_{\{i=j\}}+\operatorname{tr}(H_i E_j)}
                     {n_i+\alpha}.
                \qquad}                                             \tag{2}
$$
这里未将 $Q_i$ 按 $n_i$ 局部归一。对单位标签 $v=e_i$，$Z_v=1$，但方阵阶数会增加。

## 按逆元分配删除的行

在增列后的每份可逆方阵上，令新列编号为 $a$。对各行 $l$ 用实权
$$
                      \operatorname{Re}(Y'_{al}X'_{la}) .
$$
这些权相加为一，允许负值。删去行 $l$ 和列 $a$ 后若矩阵奇异，则该行的权为零。事实上可逆线性变换的这些互补子块有相同的零度数；直接看删列后的列空间是否含第 $l$ 个坐标向量即可。把 $l$ 所在点记作 $i$，把它移到最后。$n_i+1$ 种选择抵消行阶乘中的新因子，剩下的点权比是 $1/(n_i+\alpha)$。

于是只须读
$$
   X'=\begin{pmatrix}X&x\\ g&z\end{pmatrix},
   \qquad
   u=gY,\quad w=z-u x,\qquad
   Y'=\begin{pmatrix}Y&0\\0&0\end{pmatrix}
                    +\binom{Yx}{-1}w^{-1}(u,-1).
$$
这里 $x,g^*,z$ 分别是协方差 $P,Q_i,v_i$ 的独立高斯，所用实坐标方差仍为相应对角元除以 $\delta$。只要 $v_i>0$，给定 $X,g$ 后 $w$ 几乎必非零。$v_i=0$ 时该行不计。行列式平方的比为 $|w|^4$，所分的行权为 $\operatorname{Re}(z w^{-1})$。因此作用在一和 $t'$ 上的共同乘子是
$$
                         |w|^2 \operatorname{Re}(z\bar w).
$$
后一读数还有
$$
    t'=t+2\operatorname{Re}(uGx\, w^{-1})
              +|w|^{-2}(1+\|u\|^2)(1+\|Yx\|^2).
$$
以上分项积分合法。可先在新图上用余子式界，$\det((X')^*X')^2$ 与至多三个逆元的模相乘后，绝对值由其余奇异值的一个多项式控制。也可在下文的旧图上使用二次逆矩阵矩，固定重数时行列表的个数有限。

对 $z,x$ 积分，常数读数给
$\alpha v_i(v_i+uP u^*)$，由 $w$ 的四阶矩及线性回归。$t'$ 的中间项要算
$$
       2\mathbb E_{z,x}\left[
              \operatorname{Re}(z\bar w)\operatorname{Re}(u G x\bar w)
                                \right]
              =-2v_i(1+1/\delta)\operatorname{Re}(uG P u^*).
$$
事实上先对 $z$ 积分，非零项来自 $-|z|^2\operatorname{Re}(uGx\,\overline{ux})$ 及
$-\operatorname{Re}(z\,\overline{ux})\operatorname{Re}(uGx\,\bar z)$。
后者多出 $1/\delta$ 的因子。最后一项只须
$\mathbb E_z\operatorname{Re}(z\bar w)=v_i$。
再对 $g$ 积分，用 $2(1+1/\delta)=\alpha+1$，得 (1)。

若只求常数读数并只保留添在点 $i$ 的行，其积分等于
$(v_i/2)\partial_{v_i}Z_v$。确实新列在 $i$ 的全部元随 $\sqrt{v_i}$ 缩放，对行列式平方求导时所分的恰是上面的行权，点分母不随此缩放改变。另一方面 $Z_v=\sum_{ij} v_i v_j g_{ij}$。只比较 $i$ 处的导数项便得 (2)，无需先假定两端对称。

## 周期图的热导数

现在用普通指数图的零场方阵，$d$ 正则，齐次键强 $\beta$。$n_i$ 仍为行数，$Q_i$ 为入射列投影。写 $s$ 为每点平均的单轴磁化率，体积 $V$。设
$$
   L_{ij}=\frac{\alpha(\mathbf1_{\{i=j\}}+\operatorname{tr}H_i E_j)}
                             {n_i+\alpha},
      \quad
   D_i=\frac{H_i}{n_i+\alpha},\qquad
                 b_i=\frac1{n_i+\alpha}.
$$
由[无单点标签式 (7)](resonance.md#磁化率和磁化)，$\mathbb E t=\beta d V s$。有
$$
\begin{aligned}
  2\,\partial_\beta \mathbb E t
      =\sum_{ij\ {\rm 边}}\ \sum_{(u,v)=(i,j),(j,i)}
            \bigg\{&
              \operatorname{Cov}(L_{uu}+L_{uv},t)\\
      &+\mathbb E\left[
            (b_u+\operatorname{tr}D_u)
                         (1+\operatorname{tr}G(E_u+E_v))
               -(\alpha+1)\operatorname{tr}(D_uG(E_u+E_v))
                        \right]\bigg\}.
\end{aligned}                                                       \tag{3}
$$
第一重求和每条无向边一次。事实上在普通指数权中按 $1+C_{ij}$ 展开，求导时添一份这样的因子，也就是 (1) 的 $v=e_i+e_j$ 及额外的 $1/2$；配分归一时减去原均值乘 $1+g_{ij}$。结合 (2) 即得。可先在有限项上求和，绝对可积由 $0\preceq H_i\preceq G$、$t$ 的二次矩及边重数的指数矩保证。对原重数公式微分亦可先把 $\beta$ 提高固定小量作控制。

式 (3) 尚无总的符号。负项含同一逆阵的四次读数，不能只对一次矩使用物理两点的非负性。
