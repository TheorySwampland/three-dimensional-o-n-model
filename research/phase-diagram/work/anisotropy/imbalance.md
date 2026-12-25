# 在所有压缩阶数保留同一张整数表

**研究推导，待复核。** 取[严格正定压缩](nonnull.md)的普通有限连通图，$N=3,4,6$。仍以 $L$ 为电导 Laplace。以下的重数使用普通点积的指数展开，不在每条边上增加常数。

## 选择独立的方向

每条正边 $ij$ 给两个严格正参数 $p_{ij},p_{ji}$，和为一。令
$$
          J_{ij}(v)=J_{ij}
                    [p_{ij}e^{(v_i-v_j)/2}
                              +p_{ji}e^{(v_j-v_i)/2}],
            \qquad \widehat x_i=x_i e^{-v_i/2}
$$
其中 $v$ 是任意实列。以 $Z(J)$ 记普通指数配分，$C_{ij}=s_i\cdot s_j$，$g_{ij}=\langle C_{ij}\rangle_J$。先取各边的重数 $k_e\ge0$，联合律为
$$
         Z(J)^{-1}\, \mathbb E_0\prod_{e} C_e^{k_e}
                                     \prod_e\frac{J_e^{k_e}}{k_e!}.
$$
非负性来自球面偶矩，每点的总度须为偶数。每个边副本独立以概率 $p_{ij}$ 定向为 $i\to j$，对每个点记
$$
              \partial_i=\tfrac12(\text{出度}_i-\text{入度}_i).
$$
于是 $\partial$ 是**整数**表，和为零，且
$$
           \mathbb E e^{v\cdot\partial}=Z(J(v))/Z(J).
                                                                    \tag{1}
$$

对每个锚点 $o$，可以将上述 $\partial$ 与[共同随机迹类算子](wishart.md#一个随机算子族)的 $B_i$ 联合取样。高斯行 $G$ 仍独立于联合数据。令 $A_{o,r}=I_r$、$A_{i,r}=G_r B_i G_r^*$、$A_r(x)=\sum x_i A_{i,r}$。则同时对所有 $r\ge1$ 及实列 $v,x,y$，
$$
 \boxed{\quad
   \mathbb E\big[e^{v\cdot\partial}\det A_r(x)\det A_r(y)\big]
     = e^{r v_o}\frac{Z(J(v))}{Z(J)}
          \frac{\langle z(\widehat x)^r\bar z(\widehat y)^r\rangle_{J(v)}}
               {\langle|z_o|^{2r}\rangle_J}.
       \quad}                                                       \tag{2}
$$
只规定 $\partial$ 时再取重数及定向的原条件律即可。没有规定给定全部重数时 $B_i$ 的条件分布。定向概率的选择也可改变这些算子的律。

## 让列标签带变量

在[复制高斯模型](nonnull.md#高斯模型与列数)中把 $W$ 换成
$$
       W_{ij}=\frac{J_{ij}p_{ij}}{2m}\quad(i\ne j),\qquad
                W_{ii}=1-\frac{L_{ii}}{4m}.
$$
缺边取零。若需所有元严格正，可把缺边位置改成 $m^{-D}$，$D$ 为固定的充分大整数，例如 $D=3V+3$。有 $W^{\mathsf T}W=I-L/(2m)+O(m^{-2})$。固定图及任意固定键强下，[球面极限](../inequality/frame.md#还原单位球面)不受这一改动影响，精度矩阵只改 $O(1/m)$，单点半径的 Gamma 集中与任意固定指数矩允许该误差。

前文中 $n_i$ 是标签 $i$ 的列数，$b_i=n_i-m$，$\sum_i b_i=-r$。把每个标签 $i$ 乘 $e^{v_i}$，弧协方差变为
$W^{\mathsf T}\operatorname{diag}(e^v)W$。用 $\operatorname{diag}(e^{-v/2})$ 在两侧作合同，所得矩阵为
$$
 I+\frac1{2m}\big[J(v)-\operatorname{diag}(L_{ii})\big]+O_v(m^{-2}).
$$
这里 $J(v)$ 表示零对角的对称矩阵。全体弧还原合同因子时，每行的两半分别贡献其位置的 $e^{v_i/2}$，半弧若缺失则用外部源补上，须把原来的源换成 $\widehat x,\widehat y$。提出的总因子 $e^{m\sum v_i}$ 正好将列数的指数改为 $b$ 的指数。于是[两侧行列式的高斯配对](../inequality/frame.md#配对证明-2)给出极限
$$
 \int e^{v\cdot b}\det M(x)\det M(y)\, d\nu_r
       =\frac{Z(J(v))}{Z(J)}
          \frac{\langle z(\widehat x)^r\bar z(\widehat y)^r\rangle_{J(v)}}
                         {\langle|z(\mathbf1)|^{2r}\rangle_J}.        \tag{3}
$$
说明零阶的归一比。高斯还原中原来每列的精度矩阵为 $2m I+L$，现在为 $2m I+\operatorname{diag}(L_{ii})-J(v)+O_v(1/m)$。两套普通高斯归一常数的比趋于一，剩余独立半径积分中的同点系数未变，极限为两个球面配分之比。相同的理由和齐次次数给 (3) 的一切固定系数。若用[有场的高斯还原式](../inequality/frame.md#还原单位球面)，该式将源另乘 $2m$ 倍协方差，这个矩阵在合同后趋于单位阵。可先取其逆像指定所需的源。

取 $x=y=\mathbf1$ 时，右端在每个固定 $v$ 有界，因而在复制逼近中 $b$ 的任意固定指数矩一致有界。这里可在每个正交象限选一个参数，控制 $\exp(\theta\sum |b_i|)$。故可以同时保留 $b$ 取子列极限及 (3)，也可用该界替代[列数紧性](nonnull.md#高斯模型与列数)的证明。该页其余正定性及逆矩证明逐项保留，(5) 至 (9) 只需 $W_{ii}=1+O(1/m)$、非对角 $O(1/m)$、每个正邻点 $W_{ij}\ge c/m$。即使列和不是一，(8) 中 $z=\mathbf1$ 的普通行因子仍为 $O(1)$。在最后的 (10) 中有向边的迹主项改成 $-a J_{ij}p_{ij}\operatorname{tr}(M_i^{-1}M_j)/2$，记号 $a=\delta/2$。反向的正幂项仍能由迹吸收，因每条正边两个方向参数都严格正。于是极限仍有严格正定及全部逆矩。

### 降阶时不改变整数记录

在[同一压缩 (3)](../inequality/compress.md#矩阵如何压去一维)的两边保留额外的 $b$。加一列的标签为 $o$，故到低一阶时 $b$ 变为 $b+e_o$，$b+r e_o$ 不变。有限阶中 $n_o/m\to1$ 可由上述指数矩使用，行块协方差极限仍是 $M_o$。以 $\det M_o^2$ 重权并共同作锚点合同后，[角落定律](nonnull.md#无余项的锚点公式)给出对 $b+r e_o$ 联合成立的一致性。由 (3) 在 $x=y=e_o$ 处的值，锚点律下 $b+r e_o$ 的矩母函数正是 (1)，即 $\partial$ 的律。

在[共同高斯行的极限](wishart.md#由角落取极限)中把这一张整数表也保留，联合紧性及高斯独立性不变。因为每个有限阶的矩阵与整数表已有固定联合律，(3) 经锚点合同即为 (2)，无需再对大阶数使用矩母函数的一致估计。

## 二点与改键

以 $A_i=A_{i,1}$ 记一阶标量，$A_o=1$。特别有
$$
  \boxed{\quad
    \mathbb E[A_i A_j e^{v\cdot\partial}]
      = e^{v_o-(v_i+v_j)/2}\frac{Z(J(v))}{Z(J)}g_{ij}(J(v)).
      \quad}                                                       \tag{4}
$$
在 $v=0$，$A_i^2$ 是均值一的权。给定 $\partial$ 后 $A_i^2$ 的均值就是平移后的概率与原概率之比。记 $p(k)=\Pr(\partial=k)$，由 (4) 给
$$
      \mathbb E[A_i^2\mathbf1_{\{\partial=k\}}]
                  =p(k-e_o+e_i),\qquad
      g_{ij}\le\sum_k\sqrt{p(k)p(k+e_j-e_i)}.                       \tag{5}
$$
第二式对给定整数表用 Cauchy。这一上界用的是普通点积幂展开里**包括在正次数图中的所有边**都独立定向，和[有限重数可达性](../inequality/anchor.md#精确亲和度及其支持上界)中只在补集独立定向的分布有别。

另有 (4) 的一次微分形式。$\nu_{ij}$ 表示以 $A_i A_j/g_{ij}$ 重权后的概率。沿每条有向边把 $p_{kl}-p_{lk}$ 记为 $\epsilon_{kl}$，右侧无向边任选一个方向。则
$$
 \mathbb E_{\nu_{ij}}(v\cdot\partial)-\mathbb E(v\cdot\partial)
       =v_o-\tfrac12(v_i+v_j)
          +\frac12\sum_{kl}J_{kl}\epsilon_{kl}(v_k-v_l)
                         \partial_{J_{kl}}\log g_{ij}.             \tag{6}
$$
在二部图上可取 $v$ 在两部上分别为 $\pm1$，令第一部到第二部的方向有固定 $\epsilon\in(0,1)$，便能读出总变温导数。取全部定向公平时，第一次微分看不到边。在这时二次微分给
$$
    \operatorname{Var}_{\nu_{ij}}(v\cdot\partial)
        -\operatorname{Var}(v\cdot\partial)
      =\frac14\sum_{kl}J_{kl}(v_k-v_l)^2
                             \partial_{J_{kl}}\log g_{ij}.
$$
这些恒等式没有判定导数非负。
