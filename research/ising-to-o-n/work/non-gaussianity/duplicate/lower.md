# 旋转流中同一热项的一次和五次

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限。沿用[一枚磁腿的首次相遇](encounter.md)的 $a_r,B_r,\theta_r,p$，即
$$
       x=\limsup_r\log_r(r^3 a_r),\qquad
       p=\limsup_r\log_r(r^3 b_r),\qquad
       \nu=\limsup_r(-\log_r a_r).
$$
结论为
$$
             \boxed{\qquad x\ge p\ge\frac{102}{91}.\qquad}           \tag{1}
$$
不用 W。关键是同一角图的三荷热项，乘一枚体磁腿时读首次相遇，乘五枚体磁腿时只看整数荷，插值得到旋转流所需的两枚。这里仍未排除 $p<3/2$。

## 磁衰减幂的下界

反设 $p<102/91$，固定
$$
       171/91<\beta<1.88,\qquad p<3-\beta .
$$
于是 $B_l\lesssim l^{-\beta}$。我们先说明
$$
                              \nu>3/2 .                             \tag{2}
$$
只在这一步使用[初始角核的算子](../returnpath/initial.md)。若 $\nu\le3/2$，则 $a_l\gtrsim_\epsilon l^{-3/2-\epsilon}$，故对每个 $m\ge2$，一处有 $m$ 枚外接腿、分离半径为 $l$ 的费用按[逐边逐处 (1)](../returnpath/pair.md#结论)可取
$$
       a_l^{m/2}\theta_l^{m-1}
         \ \lesssim_*\ l^{-d_m},\qquad
       d_m=\tfrac m2\beta+(\tfrac m2-1)(\beta-3/2).
$$
特别 $d_3=2\beta-3/4>3$。在[先合末图的方向 (3)](../returnpath/mixed.md#先合末图的方向)直接舍去各初图二点 $A$，即用 $I_1(\sigma)\le I_0(\sigma)$。在左、右边长分别为 $h,l$，间距为 $D$ 的两小胞，固定每侧 $m$ 个分离锚点及首访次序。把末表的角偶极按独立公平号 $\sigma_i$ 合并取几何平均，在桥上按次序删步后接回物理图，每个分离锚点有三根外接腿。在不同侧间实际至少有 $|\sum_i\sigma_i|$ 条边，由 $a_D\lesssim (r/D)a_r$，每条再付 $C\min(1,\sqrt{hl}/D)$。取几何平均后正是该文 (2)，其中 $d$ 换成上述 $d_3$，因 $\mathbb E_\sigma|\sum_i\sigma_i|\ge\sqrt{m/3}$。所以[极大子胞的抽取](../returnpath/mixed.md#取极大的子胞)给所需混合迹。含端点及边长有界的例外照该文处理。由此按[薄片位移](../returnpath/slab.md)与[三次卷积](../returnpath/initial.md#在另一条桥上选一条游程)，初图算子在任意固定多项式留盒上除去任意负幂例外后至多付任给小正幂。位移只需 $8\beta/5>3$ 和 $3-4\beta/3<1$，见[普通上指数](../newton/before.md#普通上指数)。

现在套[在普通磁纪录上比较](../returnpath/slow.md#在普通磁纪录上比较)及该节以后的求和。这里只用其中 (3) 的初图算子输入，取 $B_l\lesssim l^{-\beta}$。所引稿此前对 $p$ 的限制用于取得算子。在 (4) 以后，$x\ge3-\nu\ge3/2>p$ 保证 $B_R=o(a_R)$ 于普通磁历史纪录，内档和的指数为 $3-5\beta/3+1/3>0$，外档为 $2-7\beta/3<0$，因此仍给
$$
                        4x\le 21-8\beta<6 .
$$
这与 $x\ge3/2$ 冲突。得 (2)。

## 不要求二荷纪录的尺度

在二进半径选 $R\to\infty$ 满足
$$
           a_R=R^{-\nu+o(1)},\qquad
           g_R\gtrsim a_R,\qquad
             A=\sqrt{a_R}.
                                                                    \tag{3}
$$
确实 $X_l=l^3 a_l\gtrsim l$，故 $\nu\le2$，见[宽纪录及磁盒和](../onset/recurrent.md)所用的初步增长，或直接用[临界点的盒下界](../../continuity/endpoint.md)。$X_l$ 不减及[固定倍率比较](../returnpath/pair.md#两个尺度的比较)允许只读二进。先选 $D$ 使 $a_D=D^{-\nu+o(1)}$。对固定 $\epsilon>0$，
$$
      X_{\lfloor D^{1+\epsilon}\rfloor}/X_D
                   \ge D^{(3-\nu)\epsilon-o(1)} .
$$
故在此段可选二进 $R$ 使 $X_{2R}\ge 2^{1/2}X_R$。由轴向反射上界 $X_{2R}-X_R\lesssim R^3 g_R$，并由 $a_R\lesssim a_D$，令 $\epsilon$ 充分慢地趋零即得 (3)。

取 $v,w$ 为两座半径 $R/32$ 的体盒的均匀概率除以 $A$，中心分别为原点和 $R e_1/2$。二者的同轴方差有界，按 $X_R$ 的定义和固定倍率上界即得。跨盒二点除以 $a_R$ 有正下界，因为各位移的欧氏长度小于 $3R/4$，由[轴向比较和定量转向](../onset/radial.md#最大坐标上的反射)可用 $c g_R$ 下界。令 $\psi$ 在 $v$ 上为一，在 $Q_{R/8}$ 外为零，取值于 $[0,1]$，逐格差至多 $C/R$。取[投影旋转流 (1)](../fock/current.md#有限图恒等式)的 $F_\psi$，则
$$
             \mathbb E[F_\psi X_v]=\mathbb E[X_w X_v]\gtrsim1 .
                                                                    \tag{4}
$$
下面却将证明 $\limsup_{\rm vol}\mathbb E F_\psi^2\to0$。

## 升半径及固定距离

用上页的 $K_{ij},W_{ij},L_i,M_u$，此处 $L_i$ 仍按复二点定标。对 $Q_{R/4}$ 内任一 $i$ 有
$$
          \mathbb E L_i\lesssim_* A,\qquad
          \mathbb E L_i^4\lesssim_* B_R,\qquad
          \mathbb E L_i^2\lesssim_* (a_R B_R)^{1/3}.
                                                                    \tag{5}
$$
第一式用二点。第二式用[角图的另一根磁腿](../fock/annulus.md#另一根磁腿)的证明，得 $\mathbb E L_i^4\lesssim\mathbb E z_i^2\bar z_w^2$。两点窗权同 $i$ 的距离都在 $R$ 量级，用[逐边逐处 (1)](../returnpath/pair.md#结论)，两条边及 $i$ 上的二荷费用是 $C_*a_R^2\theta_R$，窗总权平方为 $A^{-2}$。末式插值即得。因 $\nu+\beta>3$，最近邻项的合计 $O_*(R(a_R B_R)^{1/3})=o(1)$。任何预先指定的有界距离也同样成立，用 $F_i$ 展开为有界多个邻点读数后作 Cauchy 即可。

对其余距离只上控该页 (1) 中乘 $(\psi_i-\psi_j)^2$ 的热项，舍去径向导数乘积前的负号。由[同一角图上的热项 (4)](../fock/current.md#热项的一份三荷)，不等式中保留 $L_i L_j$ 时仍有
$$
       \mathbb E K_{ij}L_i L_j\,\partial_i\partial_j\log{\cal Z}
            \lesssim M_2(i,j)+M_2(j,i).
                                                                    \tag{6}
$$
确实先把 $L_iL_j$ 上界为两平方之半和。该页证明在固定的四颗星把平面半径升至一，将角荷换至 $2i-2j$，再降回中间区间。新增 $L_i$ 或 $L_j$ 只含一根非负磁窗和一根真点，升半径用余弦 Ginibre，降回仍用该处有限外荷的星上重数估计，逐项固定窗位置即可。热力学极限先对固定 $R$、固定有限距离范围取，用[远端截断](../fock/current.md#只对有限距离使用热力学极限)送走其余部分。那里的边界误差只用 $Dg_D\to0$，而 (5) 仅用于 $Q_{R/4}$ 内的有界距离。下文估计的尾级数绝对可和。

## 各距离档

距离档 $r$ 取二进。若 $r\ge R/128$，用[远距离档 (2)](encounter.md#远距离档)，固定倍率无碍。位置至多 $O(R^3 r^3)$ 个，由 (6) 总贡献至多
$$
                      C_* R^{6-16\beta/5}=o(1).
$$
其余档的角差平方有 $O((r/R)^2)$ 上界，只需在 $Q_{R/4}$ 内估计
$$
                    R r^5\, M_2(i,j),\qquad |i-j|\asymp r .
$$
取
$$
                 b=(\beta-\nu)_+,\qquad
          a_r\gtrsim_\epsilon r^{-\nu-\epsilon},\quad
          \theta_r\lesssim_* r^{-b}.
$$

当 $r\le R^{2/5}$，直接用[两次的价格 (1)](encounter.md#一次和五次)，得到
$$
        R r^5 M_2(i,j)
          \lesssim_* R^{1-2\nu/3}
               r^{5-7\beta/3-5b/3}.
$$
将 $r$ 写作 $R^\gamma$。在 $\gamma=0$ 时指数由 (2) 严格负，在 $\gamma=2/5$ 至多 $3-8\beta/5<0$，因此有统一负幂。

在 $R^{2/5}\le r\le R$ 上，改用一次和五次插值。把[首次相遇 (1)](encounter.md#一次和五次)中一次上界的三项分别代入。第一项得到
$$
  C_* R A^{7/6} r^5 a_r^{35/12}\theta_r^{11/4}
         \sup_{1\le l\le r}
                 l^{51/20}a_l^{21/20}\theta_l^{69/20}.
$$
在 $r$ 上用 $a_r^{35/12}\theta_r^{11/4}=B_r^{11/4}a_r^{1/6}$，再用 $a_r\lesssim(l/r)a_l$。在 $l$ 上于是有 $a_l$ 的幂 $73/60$，改收 $B_l^{73/60}\theta_l^{67/30}$。合计上界
$$
          C_* R^{1-7\nu/12}
              r^{\,5-11\beta/4-1/6}
                 \max\{1,r^{(163-73\beta)/60-67b/30}\}.
                                                                    \tag{7}
$$
第二项直接得
$$
       C_* R^{1-7\nu/12}
                     r^{\,151/20-119\beta/30-67b/30},
$$
即 (7) 中取第二个幂的情形。末项得
$$
      C_* R^{13/4-67\nu/30}
                  r^{\,53/10-139\beta/60-67b/30}.                    \tag{8}
$$

最后验算严格余量。

* (7) 中取第一项时，$\nu>3/2$，$5-11\beta/4-1/6<0$。在 $\gamma=2/5$ 的总指数至多为
  $$
         \tfrac18+\tfrac25(5-11\beta/4-1/6)<0 .
  $$
* 取第二项时，固定 $\gamma\ge2/5$，因为 $67\gamma/30>7/12$，总指数关于 $\nu$ 在 $\nu=\beta$ 最大。在这一点 $151/20-119\beta/30>0$，故总指数至多为
  $$
             1-7\beta/12+151/20-119\beta/30
                              =(171-91\beta)/20<0 .
  $$
* (8) 在 $\gamma=0$ 的指数严格负。在 $\gamma=1$，用 $\nu+b\ge\beta$，指数同样至多为 $(171-91\beta)/20$。

所以全部二进档之和趋零。结合 (4) 和磁窗的有界二次矩即得矛盾。$x\ge p$ 用 $b_r\lesssim a_r$ 即可，证毕。
