# 带号一阶响应只须删去实色开路

**研究推导，待复核。** 有限连通零场铁磁 XY 图。两份独立副本写成 $\theta=\alpha+\delta,\ \theta'=\alpha-\delta$，置
$$
     X_i=\cos\delta_i,\quad Y_i=\sin\delta_i,\quad
     O_i=\cos 2\delta_i,\qquad
     U_i=\sqrt2\,e^{\mathrm i\alpha_i}X_i .
$$
令 $H$ 是 $U,\bar U$ 单项式的非负线性组合，
$$
  Z_\lambda[J]=\mathbb E\!\left[H J \exp\left(\sum_i\lambda_i O_i\right)\right],
       \qquad Z[J]=Z_{|\lambda|}[J],\quad Z=Z[1] .
$$
全部量可再乘同一正常数。只求一阶带号响应时，[单块扰动](perturb.md)所需的有限图界可用两步直接得到。下面不读任何闭圈。

## 一步删路

存在正测度 $d\nu_\lambda\le d\nu_+$，总质量分别为 $Z_\lambda[1], Z$，和 $0\le M_i\le1$，使
$$
 \begin{aligned}
      |Z_\lambda[O_i]|&\le\int M_i\,d\nu_\lambda,\\
      \int M_i M_j M_k\,d\nu_+&\le Z[O_i O_j O_k].
 \end{aligned}                                                       \tag{1}
$$
第二步将给出 $M_i M_j$ 的积分上界。指标均允许重合。

在每点作恒等展开
$$
             e^{\lambda_i O_i}
      =e^{-|\lambda_i|}\sum_{n\ge0}\frac{(2|\lambda_i|)^n}{n!}
             \begin{cases} X_i^{2n},&\lambda_i\ge0,\\
                            Y_i^{2n},&\lambda_i<0 .
             \end{cases}
$$
把每一对新实腿视为 $\delta$ 层外端，$\alpha$ 层不添荷。展开边重数，$\alpha$ 层按带号普通外腿作定向，$\delta$ 层按实色配对。先读出 $\delta$ 层从**全部外端**发出的开路，以及这些边在 $\alpha$ 层的方向。每条开路两端颜色必须相同，沿路颜色固定。忽略颜色名，实色配对的权与颜色无关。因此所有新腿改为 $X$ 后，原有准许的开路仍准许，另可有更多开路。

在点 $i$ 有 $h_i$ 个已读配对，若另有 $l$ 个剩余配对，以
$$
       \frac{1}{2^{h_i+l}(h_i+l)!}
       =\frac{1}{2^l l!}
             \int_0^1 t_i^l\frac{(1-t_i)^{h_i-1}}{2^{h_i}(h_i-1)!}\,dt_i
                                                                    \tag{2}
$$
删去已读配对。$h_i=0$ 时右边积分取 $t_i=1$ 的单位点质量。故余边耦合为 $J'_{ij}=J_{ij}\sqrt{t_i t_j}$。$\delta$ 层余荷为零，$\alpha$ 层留下偶荷 $2q$，因为原始 $\alpha$ 外腿的奇偶与所读 $\delta$ 外腿相同。两层旋回普通角度后各有荷 $q$。写 $F_0=Z_{J'}(q)$ 为单层**未归一化**配分，余权即 $F_0^2$。上述操作是[同一个删路内积](../../sector/residue/source.md#同一个删路内积)的实色版。具体地，编号边选择读出部分的二项系数与原边阶乘相消，未读部分仍为指数展开。把已读资料、$t$ 的正系数记为 $d\sigma$，连同 $F_0^2$ 组成 $d\nu_+$。$d\nu_\lambda$ 只再限制各开路的两个端头颜色相合。总荷不平衡的原项先删去。

令 $M_i=1-t_i$。在全部外腿为 $X$ 的正表，插入任意 $O_i$ 多项式时可作替换
$$
                    O_i\longmapsto M_i+t_i O_i^{\rm rem},           \tag{3}
$$
其中余项用刚才的余图泛函。证明只需在固定实色边表中按点计算。每个 $O_i^k$ 先用原来的配对求和，再按该点实色幂的角积分比值读取，即在**没有这些探针时**的每个配对上乘同一个比值。若余下 $l_1,l_2$ 个配对分别为两色，且已读的 $h_i$ 个都是第一色，则 $X_i^2$ 的角积分比值为参数
$(h_i+l_1+1/2,l_2+1/2)$ 的 Beta 矩。它正是
$$
            1-t_i+t_i B_i,\qquad
    t_i\sim{\rm Beta}(l_1+l_2+1,h_i),\quad
    B_i\sim{\rm Beta}(l_1+1/2,l_2+1/2)
$$
的矩，右边两个变量独立。$t_i$ 已由 (2) 给出，$B_i$ 是余下的角积分。这个恒等式也可直接用升阶乘展开，故 (3) 包含重合插入。原带号表只需一阶。若已读中两色各有 $h_i^X,h_i^Y$ 个配对，则同一计算把 $M_i$ 改为 $M_i(h_i^X-h_i^Y)/h_i$，$h_i=0$ 时该项取零。

余图的 $O^{\rm rem}$ 奇次矩由整体旋转为零，二次矩非负，由余角的 Fourier 展开即知。代入一次、三次的 (3)，得 (1)。

## 一次 Cauchy 消去平方短边

记 $G=G_{ij}$ 为原单层未加场复二点，用下列普通插入，
$$
 \begin{aligned}
   X_*&=Z[\cos 2(\alpha_i-\alpha_j)],&
   Y_*&=Z[\cos 2(\delta_i-\delta_j)],&
   K_*&=Z[\cos 2(\delta_i+\delta_j)],\\
   T_*&=Z[\cos(\alpha_i-\alpha_j)\cos(\delta_i-\delta_j)],&
   S_*&=Z[\cos(\alpha_i-\alpha_j)\cos(\delta_i+\delta_j)] .
 \end{aligned}
$$
$T_*$ 是两层各自普通偶极的平均。$S_*$ 是两种跨层偶极的平均。则
$$
     \boxed{\qquad
      \int M_iM_j\,d\nu_+
           \le \frac{K_*+Y_*+X_*-2G^2 Z+4G S_*}{2}.
       \qquad}                                                       \tag{4}
$$

沿用同一份 $d\sigma$，设 $p=\sqrt{t_i t_j}$，$F_\pm=Z_{J'}(q\pm(i-j))$。有
$$
 \begin{aligned}
   Z&=\int F_0^2\,d\sigma,&
   X_*&=\frac12\int(F_+^2+F_-^2)\,d\sigma,\\
   W&:=Z[O_i O_j]-\int M_iM_j\,d\nu_+
                 =\frac12\int p^2 F_+ F_-\,d\sigma,&
   D&:=T_*-S_*=\frac12\int p F_0(F_++F_-)\,d\sigma .
 \end{aligned}                                                       \tag{5}
$$
$X_*$ 只改 $\alpha$ 余荷。$W$ 由 (3) 对两枚探针使用，$\delta$ 余角二点只留一正一负的双荷，回到物理层正好一层加偶极、另一层减偶极。最后一式用
$$
           D=2Z[\cos(\alpha_i-\alpha_j)Y_i Y_j].
$$
正表的原实色端全是 $X$，两枚新 $Y$ 腿必彼此相接，因而前面读出的 $X$ 开路可原样保留；(2) 给两枚新腿因子 $p$。余图中 $2Y_iY_j$ 只留 $\cos(\delta_i-\delta_j)$，再乘 $\alpha$ 普通偶极，回到物理层必为仅一层加一枚偶极。此式也允许 $i=j$，这时两枚额外实腿给 $t_i$。这里没有按新腿中途经过多少剂量标记分类。

由 Cauchy 和 $p^2\le1$，
$$
           2D^2\le Z(X_*+2W).
$$
展开 $H$ 和正竖边的物理复荷，逐层用余弦 Ginibre，得 $T_*\ge G Z$，故 $D\ge(GZ-S_*)_+$。于是
$2W\ge2G^2 Z-4G S_*-X_*$，$Z=0$ 时直接用非负性。代入
$2Z[O_iO_j]=Y_*+K_*$ 即为 (4)。

在[另置一块小剂量](perturb.md#正图粗界)中，给每个探针与 $M_i$ 同乘 $2b(h)^2$，使用 (1)、(4) 即可。$X_*,Y_*$ 各可按物理配对扣去一份 $G^2Z$，其余至多一条短边。三次只读互异且分离的位置。一阶、二阶、三阶所用的测度完全相同，因而该处的短对角截断与一阶严格增益均适用。
