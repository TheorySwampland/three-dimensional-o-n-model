# 两个重叠探针先对短圈积分

**研究推导，待复核。** 有限图上取两份独立的零场铁磁 XY，自旋半径一。取有限张实表 $\lambda$，在格点加权
$$
 e^{\sum_i\lambda_i O_i},\qquad
 O_i=\Re(z_i\bar z'_i),\qquad U_i=(z_i+z'_i)/\sqrt2 .
$$
已有外腿 $H$ 为 $U,\bar U$ 的单项式，允许非负线性组合和非负窗。记
$$
           Z_\lambda[F]=\mathbb E[H F e^{\sum_i\lambda_i O_i}],
           \qquad Z_\lambda=Z_\lambda[1].
$$
下文不除以 $Z_\lambda$，允许为零。用 $+$ 下标表示把 $\lambda$ 逐点改为 $|\lambda|$。取非负窗 $F,G$，支撑互离且都与 $\lambda$ 的支撑不交，记 $O_F=\sum F_i O_i$。目的是在小量 $Z_\lambda$ 前提下，控制两个分离探针 $Z_\lambda[O_F O_G]$。直接用四阶矩会出现两处平方泡图。本页把它降到三项**路径**矩，排除只在一处闭合的游离圈。

## 带外腿的有色表示

用[重叠的有符号环表示](../../loop/conditional.md)，写 $z=e^{\mathrm i(\alpha+\delta)}$、$z'=e^{\mathrm i(\alpha-\delta)}$，则
$$
 U=\sqrt2\,e^{\mathrm i\alpha}\cos\delta,
      \qquad O=\cos2\delta .
$$
边指数为 $2J_{ij}\cos(\alpha_i-\alpha_j)\cos(\delta_i-\delta_j)$。按边重数展开，在 $\alpha$ 层按给定外荷读定向数，$\delta$ 层按实二色读无向配对。开迹都是第一色，因为外端全为 $\cos\delta$，与原正负荷无关。闭圈各有两种颜色。在每点给配对段及一个空位分配参数全为一的 Dirichlet 权。记开迹合计的份额为 $T_i$，各闭圈为 $L_i(\ell)$，空位为 $L_i(0)$。这定义带权非负测度 $\nu$，质量 $Z_0$。在给定这些数据下，另取独立公平符号 $\sigma_\ell$ 及独立的反正弦律 $A_i$（均匀角的余弦），则 $O$ 的联合读数如下，
$$
               O_i=T_i+\sum_\ell L_i(\ell)\sigma_\ell
                             +L_i(0)A_i.                              \tag{1}
$$
确实实色指派后，$\cos^2\delta_i$ 的参数是两色的配对数各加 $1/2$。把空位再按两个参数 $1/2$ 拆分，给开迹强制正号，即得 (1)。这是加权泛函的等价正表示，不要求原 $H$ 在角变量上逐样本非负。

记 $D_F(\ell)=\sum_i F_i L_i(\ell)$，$T_F=\sum_i F_i T_i$，允许在这两个线性记号中用一般实表。积分掉符号与空位角，令
$$
 \begin{aligned}
    W_\lambda&=\exp(T_\lambda)\prod_\ell\cosh D_\lambda(\ell)
                     \prod_i I_0(\lambda_i L_i(0)),\quad
                         d\nu_\lambda=W_\lambda d\nu,\\
    M_F(\lambda)&=T_F+\sum_\ell D_F(\ell)\tanh D_\lambda(\ell),\\
    C_{FG}(\lambda)&=\sum_\ell D_F(\ell)D_G(\ell)
                                     \operatorname{sech}^2 D_\lambda(\ell).
 \end{aligned}
$$
$\nu_\lambda$ 质量为 $Z_\lambda$，且
$$
        Z_\lambda[O_F O_G]
           =\int\big(M_F(\lambda)M_G(\lambda)+C_{FG}(\lambda)\big)
                                                       \,d\nu_\lambda.
$$
此处互离使空位的条件协方差为零，与剂量互离使空位均值为零。

## 负剂量只在总质量中保留

记 $M_F=M_F(|\lambda|)$、$C_{FG}=C_{FG}(|\lambda|)$，都是非负量。逐样本有
$$
        W_\lambda\le W_+,\quad |M_F(\lambda)|\le M_F,
        \qquad C_{FG}(\lambda)\le C_{FG}+M_FM_G.
$$
末式将 $1=\operatorname{sech}^2+\tanh^2$ 用在正剂量。因此对 $1<p\le 3/2$，
$$
 \boxed{\quad
   |Z_\lambda[O_F O_G]|
      \le Z_\lambda^{1-1/p}
        \left[\left(\int M_F^{2p}\,d\nu_+\right)^{1/(2p)}
              \!\left(\int M_G^{2p}\,d\nu_+\right)^{1/(2p)}
                     \!\cdot 2+
              \left(\int C_{FG}^p\,d\nu_+\right)^{1/p}\right].
     \quad}                                                         \tag{2}
$$
先对 $\nu_\lambda$ 用 Hölder，随后才在高矩中换为 $\nu_+$。若两边各测度都除以同一正常数，(2) 不变。特别每个环的真空配分对正负剂量相同，因单层整体反号。

## 正剂量的标记

在 $\nu_+$ 上给每个闭圈独立抽偶数枚标记，条件概率为
$$
   \Pr(n_\ell=2k)=\frac{D_{|\lambda|}(\ell)^{2k}}
                         {(2k)!\cosh D_{|\lambda|}(\ell)} .
$$
可按各点对 $D$ 的贡献分配标记位置。开迹取通常的 Poisson 标记，空位用 $I_0$ 的偶次展开。记此增广测度为 $\widetilde\nu_+$。于是
$$
        \int C_{FG}^{3/2}\,d\nu_+
           \le\int\left(\sum_{\ell:n_\ell=0}
                                       D_F(\ell)D_G(\ell)\right)^{3/2}
                                                      d\widetilde\nu_+ .
                                                                      \tag{3}
$$
因为未取标记的概率为 $\operatorname{sech} D_{|\lambda|}$，大于等于其平方，可用条件 Jensen。右端只读切开全部剂量标记后仍闭合的圈。两个探针互离，故不存在仅在空位的同圈贡献。

再记 $\mathcal E_{ij}$ 为 $Z_+[O_i O_j]$ 中删去以下贡献后的质量。在原有外腿及全部剂量标记都已给定的展开中，两枚新标记同落在未带剂量标记的闭圈上；若同点，还删去两枚都落在该点空位的贡献。这里 $i,j$ 均在剂量支撑外。写 $M_i=M_{\mathbf1_{\{i\}}}$。则
$$
 \begin{aligned}
     \mathcal E_{ij}
          &=\int\left[M_i M_j-
              \sum_\ell L_i(\ell)L_j(\ell)
                (\operatorname{sech}D_{|\lambda|}(\ell)
                    -\operatorname{sech}^2 D_{|\lambda|}(\ell))\right]
                                                          d\nu_+,\\
     \int M_i M_j\,d\nu_+&\le2\mathcal E_{ij},\qquad
     \int M_i M_j M_k\,d\nu_+\le Z_+[O_i O_j O_k].
 \end{aligned}                                                       \tag{4}
$$
第一式是在 (1) 的二阶矩中用 $1/\cosh$ 删去未标记闭圈。第二式用 $u-u^2\le (1-u^2)/2$，$0\le u\le1$，以及 $M_i M_j$ 包含同圈的 $\tanh^2$ 项。末式按每个独立符号分组，任一阶矩都不小于其非负均值的同次幂；空位角均值为零且各阶矩非负。三点可任意重合。

## 与复荷切口的同一测度

在 (3)、(4) 的 $|\lambda|$ 幂级数中固定带编号的位置表。每个剂量标记在 $\delta$ 层切成两枚**同号**外腿，正负两种取法各带系数 $1/2$，在 $\alpha$ 层不插腿。这就是 $O_i$ 的复角展开。切开后仅在 $\delta$ 层均匀配对出入半边，称这些终止于原外腿或剂量标记的迹为开迹。则 (3) 右端读的正是其余闭圈的单纯形份额，$\mathcal E_{ij}$ 是再插两枚同号双腿后，不把它们的四个端口完全互配的质量。这里完全互配指两条线均从 $i$ 的标记直达 $j$ 的标记，中途不经过任何其余标记。

为看这一对应保留了真实配对，可先在未标记图上规定每枚标记落在某一段或空位。按[自环插入](../../sector/residue/fold-moment.md#标号插入)，每个段内插入 $m$ 枚标记可任选它们的次序，给出 $m!$。每枚新标记的两个端口可以互换，抵消其 $1/2$。沿原闭圈，切开标记处要求方向反转，故仅偶数枚时可行，恰有两个原始方向。开迹端的 $\cos\delta$ 允许两种方向，故其标记数不受限制。落在空位的标记自成若干圈，长度均为偶数。每个长度 $l$ 的圈在标记次序的循环排列之外有 $2^{l-1}$ 种接法，两个方向抵消余下的 $1/2$。故空位有 $m!$ 乘
$$
      [t^m]\exp\left(\sum_{l\ge1}\frac{t^{2l}}{2l}\right)
                   =[t^m](1-t^2)^{-1/2}=\mathbb E A_i^m
$$
种带权的排列。连同各点配对分母改变的阶乘比，这正是 (1) 给逐段、逐空位的分配积分。给定已分配的标记后，原 Dirichlet 参数逐段增加标记数；等价于给切开的各小段、空位以参数一，再合并同一原段。未标记闭圈在两种读法中因此仍有同一份额。对于 $i,j$ 的额外两枚标记，它们恰在一个未标记闭圈或纯空圈时才会完全互配。这也解释了为何在 (4) 的删除中必须包括同点空位。
