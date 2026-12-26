# 稀疏整链中格胞重叠的任意剂量

**研究推导，待复核。** 取[镜像重叠](mirror.md)的三维最近邻自由 XY 非高斯伸缩协变磁极限，二点无接触、$1<q=2\Delta<3/2$。可用同一场或两份独立场。取 $n$ 个单位立方体，按一根时间轴排序，相邻立方的时间投影间隙至少一。每个立方分成等体积 $v$ 的小立方 $Q_i$，读双分量窗
$$
                          U_i=v^{-1/2}\Phi(\mathbf1_{Q_i}).
$$
在两份场的情形将副本号也列入 $i$。令 $J$ 为逐项非负对称矩阵，行和至多一，且只连接同一单位立方中的指标，可连接不同副本。则
$$
  \boxed{\quad O=\tfrac12\sum_{ij}J_{ij}U_i\cdot U_j,\qquad
      \log E e^{t(O-EO)}\le C n t^2(1+t)^A\qquad(t\ge0).
                              \quad}                                \tag{1}
$$
$C,A$ 不依赖立方体数、间距或格胞大小。单位立方可等比换成固定边长及相应间距。这里要的是对链长至多线性的界，因而不能将整条链当成一个大盒用单个最高特征值。

## 立方体总磁量的联合尾

写 $M_b=\sum_{i\in b}\sqrt v\,U_i^1$，$b$ 遍历单位立方及副本。由[固定幂增压 (1)](../coboundary/power.md#结论)，存在 $1<\alpha<2$，使任意实系数满足
$$
          \log E e^{\sum_b z_b M_b}
                     \le C\sum_b(1+|z_b|^\alpha).                   \tag{2}
$$
确实把 $|z_b|$ 分为 $[0,1]$ 及 $(2^{k-1},2^k]$，$k\ge1$。取和为一的权 $w_k=c2^{-k\omega/2}$，以 Hölder 按档分开，$\omega$ 是所引增压中的幂。每档只需统一强度 $2^k/w_k$ 乘以大小至多一的可变磁窗，单个立方费用
$Cw_k^{\omega-1}2^{k(2-\omega)}\le C' 2^{k(2-\omega/2)}$。两份场独立。取 $\alpha=2-\omega/2$ 即得。

令 $p=\alpha/(\alpha-1)>2$。对任意非负整数表 $l_b$ 及符号 $\epsilon_b$，在 (2) 取 $z_b=c\epsilon_b l_b^{p-1}$、$c$ 充分小，得事件 $\epsilon_b M_b\ge l_b$ 同时发生的概率至多
$\exp(Cn-c'\sum_b l_b^p)$。逐坐标取整数部并求和，得
$$
                  \log E e^{c''\sum_b|M_b|^p}\le Cn.                \tag{3}
$$

## 在迹中多取一次新增边

记 $P(t)=\log E e^{t(O-EO)}$，$C_t(i,j)=E_t U_i^1 U_j^1$，增权按 $e^{tO}$ 归一。固定所有格胞后应用[第一次用新增边 (2)](mirror.md#先在固定光滑表上送格距)得
$0\le C_t-C_0\le t C_0 J C_t$，两副本就是原图先取不交并。按分量对称及逐项非负性，
$$
 \begin{aligned}
     0\le P'(t)
       &=\operatorname{Tr}(J(C_t-C_0))\le t\operatorname{Tr}(J C_0 J C_t)\\
       &\le t\operatorname{Tr}(J C_0 J C_0)
                          +t^2\operatorname{Tr}(J C_0 J C_0 J C_t).
 \end{aligned}                                                      \tag{4}
$$
把 $i$ 的立方时间序号记为 $k(i)$，$a_j=(1+|j|)^{-q}$。由纯幂二点和 $2q<3$，
$$
        \left(\sum_{i':k(i')=l} C_0(i,i')^2\right)^{1/2}
                         \le C\sqrt v\, a_{k(i)-l}.
$$
同一立方可先对每对小胞的平均用 Jensen，再对第二个位置积分平方核。不同立方按投影间距。因此 $\|C_0\|_{\rm HS}^2\le Cn$。又因 $J$ 在每块上二阶算子范数至多一，按中间块 Cauchy 得
$$
              (J C_0 J C_0 J)_{ij}
                         \le C v\,(a*a)_{k(i)-k(j)} .                \tag{5}
$$
最外两枚 $J$ 在此用行列和。故 (4) 首项至多 $Cnt$。第二项按块求和时，$v C_t$ 的块和正是 $E_t M_b M_{b'}$。用 $2 M_bM_{b'}\le M_b^2+M_{b'}^2$ 及 $a\in\ell^1$，得
$$
                   P'(t)\le C n t+C t^2 E_t\sum_b M_b^2 .
$$

增权相对熵是 $tP'(t)-P(t)\le tP'(t)$，故由 (3) 的 Jensen 熵界及 Hölder，
$$
          E_t\sum_b M_b^2\le C n\big(1+tP'(t)/n\big)^{2/p}.
$$
将上式代回，$P'(t)/n\le C t+C t^2(1+t P'(t)/n)^{2/p}$。分 $tP'(t)/n\le1$ 及其余两种，因 $2/p<1$，得 $P'(t)/n\le C t(1+t)^A$。积分即为 (1)。

## 两副本同位重叠

取 $J$ 在各立方中交换所选同位格胞的副本，其余置零。把第 $j$ 立方的贡献记为
$O_j=\sum_{i\in I_j} U_i\cdot U'_i$。此时 $EO=0$。各混合矩非负，因按颜色及位置展开，真磁矩成平方。于是
$$
        E e^{t\sum_j |O_j|}
            \le\sum_{\sigma_j=\pm1} E e^{t\sum_j\sigma_j O_j}
            \le 2^n\exp\big(C n t^2(1+t)^A\big).                   \tag{6}
$$
每个固定格胞表的绝对展开由[固定表的平方指数矩](mirror.md#先在固定光滑表上送格距)保证。特别对任意正整数 $m$，
$$
           E\prod_{j=1}^n |O_j|^m
                        \le\left[C^m(m!)^{1-\eta}\right]^n,
                    \qquad \eta>0 .                                \tag{7}
$$
用 $x^m\le m!t^{-m}e^{tx}$ 和 $t=m^{1/(2+A)}$ 即可。该界保留整个交替长链的严格阶乘增益。
