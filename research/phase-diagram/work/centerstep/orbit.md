# 只读两根弱轴的平方半径时的散度

**研究推导，待复核。** 取有限简单铁磁图，键强 $J_{ij}$ 对称非负且 $J_{ii}=0$。$N\ge4$，选两张正交平面，写
$$
 z_i=X_i+\mathrm i W_i,\qquad w_i=Y_i+\mathrm i Z_i,\qquad
       a_i=|w_i|^2 .
$$
在各向同性普通键以外加 $h\sum_i X_i-s\sum_i a_i$，$0<h\le1,\ 0\le s\le1$。本页的二次势只压低两根弱轴。令 $V$ 为体积。以下先给出整张 $a$ 表的平方恒等式，再把非局部费用按实际格点的二点核估计。未将随机权从该费用中去掉。

## 恒等式

记
$$
 \begin{aligned}
   \mathcal Z(a)
    &=\prod_i(1-a_i)^{(N-4)/2}
       \int e^{\sum_{i<j}J_{ij}u_i\cdot u_j+h\sum_i X_i}
                                       \prod_i d\sigma_i,\\
   L(a)&=\log Z_{\rm XY}(a)-s\sum_i a_i,\qquad
          \lambda(a)=\mathrm{const}\cdot\mathcal Z(a)e^{L(a)} .
 \end{aligned}
$$
其中 $u_i$ 是除 $Y,Z$ 外的 $N-2$ 根坐标，$d\sigma_i$ 是半径 $\sqrt{1-a_i}$ 的均匀球面概率，$Z_{\rm XY}(a)$ 是以 $a$ 为平方半径的零场弱平面配分。$\lambda$ 正是平方半径表密度。给定 $a$ 后写
$$
 x_i=\mathbb E[z_i\mid a],\qquad U_{ij}=\mathbb E[z_i z_j\mid a],
           \qquad K=xx^{\mathsf T}-U .
$$
这三种量都为实数，$U_{ij}\ge0,\ K\succeq0$，见[强平面同号荷](trace.md#二元表示)，每点的固定半径只须吸收入边和场。

令 $f_i$ 为开立方体上的光滑紧支函数，$\partial_i$ 表示对 $a_i$ 求导。置
$$
 \begin{aligned}
     D(f)&=-2\lambda^{-1}\sum_i\partial_i(\lambda x_i f_i),\\
     g_i&=2\partial_i f_i+2 f_i\partial_i L-\sum_j J_{ij} f_j .
 \end{aligned}
$$
则
$$
 \boxed{\quad
   \mathbb E D(f)^2=
    \mathbb E\left[
       g^{\mathsf T} K g+
       4\sum_{ij}U_{ij}\big(
           \partial_i f_j\partial_j f_i-f_i f_j\partial_{ij}L
                                 \big)\right].
       \quad}                                                         \tag{1}
$$
在梯度表上第一组导数是平方。若按固定次序，$f_i$ 只读至 $i$ 的平方半径，第一组导数只剩对角。这时可允许 $f_i$ 仅对自己的坐标在端点邻域为零，并要求用到的偏导在闭立方体有界。只在 $f_i$ 或 $U_{ij}$ 随分部出现的对应端点需要消项。

确实，由圆盘散度得
$$
 \begin{aligned}
   -2\partial_i(\mathcal Z x_i)
                  &=\mathcal Z (h+\sum_j J_{ij}x_j),\\
   -2\partial_i(\mathcal Z U_{ik})
                  &=\mathcal Z (h x_k+\sum_j J_{ij}U_{jk}).
 \end{aligned}                                                     \tag{2}
$$
例如在第 $i$ 点暂时保留 $u_i$ 中除 $X_i,W_i$ 外的实坐标。在这些坐标的 Lebesgue 测度下，余下的圆周半径平方为 $1-a_i$ 减去已保留坐标的平方和。该球面切片的 Jacobian 已由 $\mathcal Z$ 中的幂吸收。截面缩到零时含 $z_i$ 的分子为零，故移动边界无贡献。在圆周内对 $X_i,W_i$ 用散度定理，$\partial_{X_i}+\mathrm i\partial_{W_i}$ 打到指数给 $h+\sum_j J_{ij}z_j$，打到第二枚 $z_k$ 为零，即使 $k=i$ 也成立。

由 (2)，有 $D(f)=h\sum_i f_i-x\cdot g$，并且
$$
        h x_j\sum_i f_i-\sum_i U_{ij}g_i
                     =-2\lambda^{-1}\sum_i
                                \partial_i(\lambda U_{ij}f_i).
$$
把 $D(f)^2$ 写为
$$
       h D(f)\sum_i f_i-
       \sum_j g_j \left(h x_j\sum_i f_i-\sum_i U_{ij}g_i\right)
              +g^{\mathsf T}K g .
$$
前两项分部，给
$2h\sum_{ij}x_i f_i\partial_i f_j-2\sum_{ij}U_{ij}f_i\partial_i g_j$。
展开后一项，对含 $\partial_i\partial_j f_j$ 的项再按 $j$ 分部。$\partial_j L$ 项直接抵消，$h,J$ 项由 (2) 的第二行相消，得到 (1)。

## 剩下的非局部项

设度数与键强有固定上界。对角 $L_{ii}=\partial_i^2 L\le0$。事实上把点 $i$ 删除，$\mathbf H=\sum_k J_{ik}(\Re w_k,\Im w_k)$ 在余图有旋转对称性。加回该点的配分比为 $\mathbb E_{\setminus i}\exp(\sqrt{a_i}\,H_1)$。以 $\sqrt{a_i}$ 为变量，这是偶的指数型整函数，全部零点在虚轴，由[球面锥管定理](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)并用 Hurwitz 消去零场点。按相反根成对取 Hadamard 乘积，作为 $a_i$ 的函数是常数乘 $\prod_l(1+c_l a_i)$，$c_l\ge0$，对数凹。

在 $s=0$ 时取 $N\ge4$，在 $s>0$ 时取 $N\ge6$。记
$$
  M_i=\mathbb E X_i,\quad G_{ij}=\mathbb E[W_iW_j],\quad
   B_i=\{i\}\cup\{k:J_{ik}>0\},\qquad
   G^*_{ij}=\sum_{k\in B_i,l\in B_j}G_{kl},\quad
   M_i^*=\sum_{k\in B_i}M_k .
$$
则对任意 $i\ne j$ 有
$$
 \boxed{\qquad
  0\le\mathbb E\big[U_{ij}a_i a_j\,\partial_{ij}L\big]
                    \le C M_i^* M_j^*(G^*_{ij})^2 .
       \qquad}                                                       \tag{3}
$$
这里的核是原模型在当前场和二次势下的实际二点。

为证 (3)，在弱平面上用角期望 $\langle\cdot\rangle_a$，记 $E_{ik}=\Re(w_i\bar w_k)$。逐点求导给
$$
 4a_i a_j\partial_{ij}L=J_{ij}\langle E_{ij}\rangle_a
             +\sum_{k,l}J_{ik}J_{jl}
                  \operatorname{Cov}_a(E_{ik},E_{jl}) .
$$
第一项非负，第二项中的协方差由[角能量精确比较 (1)](../../../ising-to-o-n/work/embedding/energy.md#精确比较)在零和
$\tfrac12\langle w_i w_k\bar w_j\bar w_l\rangle_a$ 之间，乘回了四个半径。若 $J_{ij}>0$，则 $G_{ii}$ 是 $G^*_{ij}$ 的一项且由单点有界作用有统一正下界。这时用有界读数以及 $\mathbb E U_{ij}\le M_i M_j$ 即可。

余下只需估计
$$
          \mathbb E[z_i z_j w_i w_k\bar w_j\bar w_l] .             \tag{4}
$$
在实配对中，两枚 $z$ 各自走到一枚场腿，两枚 $w$ 各自接到一枚 $\bar w$，其余连接在对颜色求和后为零。暂且标明四条路。去掉两枚场腿后保留位置和系数 $h$，普通真空图不动。对 $s=0$，四条路都可以任意改标为空轴标签。对 $s>0$，把两条弱平面路改到其余 $N-2$ 根轴的标签，权只会增大。为看这一点先写
$-sa_i=-s+s|u_i|^2$，对后一项的指数按非负级数展开。设在某点强块原有 $d$ 对、弱块有 $e$ 对，要移动其中 $v\le e$ 对弱端头。真实项的 $n$ 次方在普通球面积分分母之外带来的因子为
$$
                 \frac{((N-2)/2+d)_n}{(N/2+d+e)_n},
$$
其中 $(b)_n$ 为升阶乘。移动后只把分子里的 $d$ 改成 $d+v$。两块中的各个配对同时用同一个全维球面分母，故无其它代价。这里与[换成额外标签](../center/weaker.md#真实路径与额外标签)一样，以颜色无关的标号区分各路。外腿的固定收缩倍数纳入常数。

用[三个未来零向量](../anisotropy/null.md#指定匹配)，三组表取 $\mathbf1_{B_i},\mathbf1_{B_j},h\mathbf1$，组间路数依次为 $2,1,1$。这时需要八阶项。正 $s$ 时在未受二次惩罚且垂直 $X$ 的三根轴上取零向量，锥管的实轴取其中之一。其余二次惩罚仍为负半定，三组横向同时反号给偶性，所以同一系数比较有效。具体地，三组参数取成使三个成对的 $q_b q_c G(f_b,f_c)$ 相等，八阶系数至多为共同值的四次方乘常数；在左边只取指定的 $2,1,1$ 重数，除去 $q_1^3 q_2^3 q_3^2$ 即得
$$
                (4)\ \le C (G^*_{ij})^2 M_i^* M_j^* .
$$
这里用了 $h\sum_k G_{ik}=M_i$，由强平面共同转动得到。这就证明 (3)。

## 三维格点和随机权

在三维齐次偶周期立方图上，由[横向泡图的求和](../center/factor.md#二次谐波行和)及 (3)，
$$
     V^{-1}\sum_{i\ne j}
        \mathbb E[U_{ij} a_i a_j\partial_{ij}L]
                 \le C M^2 \sqrt{M/h}+o_V(1).
$$
确实非零频率处 $\widehat G(k)\le C/|k|^2$，零频率为 $M/h$，所有频率又由非负性而至多 $M/h$。取截断 $\sqrt{h/M}$ 即可，$B_i$ 只涉及固定多个位移。若 $|f_i|\le a_i$，且 $f_i$ 仅支在与自旋独立、各点按概率 $p$ 独立取入的集合内，这项每体积至多支付 $C p^2 M^2\sqrt{M/h}+o_V(1)$，权可在给定支撑后依赖整张表。

(1) 不含符号记录的交叉预测项，但会留下 (3) 的带权和。上述界在每处用的是 $|f_i|/a_i$ 的上确界。若将其换成平均平方费用，输入可能依赖同一份平方半径表，不能直接把 (3) 乘以这份平均费用。
