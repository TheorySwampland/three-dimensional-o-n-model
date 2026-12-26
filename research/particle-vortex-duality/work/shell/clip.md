# 截断前先用正关联，消去簇判据的对数

**条件推导，待复核。** 在[同一尺度](same.md)的三维临界自由 XY 及非零全格距磁场极限下，取任意 $\Delta/D_2<\theta<1/2$。$T=T_R$ 为标准柱曲率，$w=W_R$ 为同半径立方盒全正边界的中心磁化。$Z_R$ 是按两个端权乘积取样的真实横向 FK 贯穿簇在中面中央方块上的平均绝对横向质量，除以 $a_R$。有
$$
 \boxed{\begin{aligned}
      \frac{c}{1+T}
          &\le \mathbb E_{uv}\min(1,a_R Z_R/w)
           \le \frac{C}{\sqrt{1+T}},\\
      \frac{c'}{1+T}
          &\le \mathbb E_{uv}\min(1,Z_R)
           \le C'(1+T)^{\theta-1/2}.
 \end{aligned}}                                                     \tag{1}
$$
第一行还可将中面分母 $w$ 换成标准柱本身在该方块上的平均纵磁化。由此第一行只需读取这一根柱的纵、横两项。上界只用[单臂磁化 (1)](palm.md#不带加项的比较)及[同半径一臂 (2)](same.md#中面的一臂单位)。下界的核心是在对两端使用正关联**以前**就截断每簇的质量。

## 任意递增的簇读数

取一般有限图的 $f\ge0$。给每个横向簇 $C$ 读
$F_C=\sum_{i\in C} f_i|Y_i|$。任取递增函数 $0\le L(x)\le x$ 于 $x\ge0$。令
$$
         D_u(L)=\sum_C U_C L(F_C),\qquad
         D_v(L)=\sum_C V_C L(F_C).
$$
则
$$
   \boxed{\qquad
      T\mathbb E_{uv} L(F_A)^2
        \ \ge\ \mathbb E D_u(L)\,\mathbb E D_v(L)-M(f,f)/2 ,
      \qquad M_{ij}=\langle X_iX_j-Y_iY_j\rangle_h .
   \qquad}                                                         \tag{2}
$$
两和均随横向绝对值和开边递增，因并簇后各项的 $L$ 因子不减。按[两端的协方差证明](criterion.md#一个有限图下界)，有
$$
       \mathbb E\sum_{C\ne C'} U_C V_{C'}F_C F_{C'}\le M(f,f)/2 .
$$
在 $\mathbb E D_u(L)D_v(L)$ 的分解中，不同簇项仍受此界控制。再用正关联即得 (2)。

取 $L(x)=\min(x,z)$，$z>0$。有
$$
  \begin{aligned}
     0\le K_h(u,f)-\mathbb E D_u(L)
       &\le z^{-2}\mathbb E\sum_C U_C F_C^3
        \le z^{-2}\langle Y_u Y_f^3\rangle_h\\
       &\le 3z^{-2} K_h(u,f)G(f,f).
  \end{aligned}                                                     \tag{3}
$$
首项按原图的独立簇号展开，末项先抽 $u$ 插入到三枚 $f$ 腿之一的真实路，再将余下横向二点放大到原图撤场核 $G$。对 $v$ 同样成立。

## 放到中面

取[中面方块的排列](same.md#窗口中不能没有簇质量)，$s$ 使 $a_s\asymp w$，$s\le R/100$，方块边长是 $s$ 的充分小固定比例。由[同层点裂 (4)](same.md#在同一张平面上点裂)，可使每块的均匀概率 $f$ 都有
$$
         M(f,f)\le w^2/100,\qquad K_h(u,f)=K_h(v,f)\ge w/6,
                  \qquad G(f,f)\le C w^2 .
$$
选 $z=C_0w$，其中 $C_0$ 充分大，按 (3) 使两端均保留至少 $3/4$。代入 (2) 得
$$
          T\mathbb E_{uv}\min(1,F_A/w)^2\ge c .                    \tag{4}
$$
故 $T\ge c$。先把平方去掉，再按各块面积占比作平均，利用 $\min(1,x)$ 凹得到 (1) 第一行下界。第二行再用 $w\gtrsim a_R$。小半径用正性并入常数。结合 (1) 第一行，当 $T\ge1$ 时有同一半径的多项式比较
$$
          c\,D_R\le 1+T_R\le C\,D_R^2,\qquad
          D_R=\left[\mathbb E_{uv}\min(1,a_R Z_R/W_R)\right]^{-1}.
$$
这不预设该读数的上界。

## 每个小块都可保留固定门槛

还可固定 $c_1,c_2>0$，使每个充分大的 $R$ 及上述每个方块，在把边长比例选得更小以后，都有
$$
               \boxed{\qquad
                   T\Pr_{uv}(F_A\ge c_1 w)\ge c_2 .
               \qquad}                                            \tag{5}
$$
这里的门槛在小块自己的平均单位上。不能把 (5) 的小块直接改成整个中面。

为证，在边长 $l$ 的小块上用[以一个磁端为根的横向簇 (1)](../../../ising-to-o-n/work/xy-cft/arm/cluster.md#单窗与任意远端)，另一端取 $u$。它给
$$
          \mathbb E\sum_C U_C F_C
                     \mathbf1_{\{F_C\ge c_3 a_l\}}
                                   \ge c_3 K_h(u,f) .               \tag{6}
$$
说明常数可在选定 $l/s$ 以前固定。所需条件是[归一的第四迹和小磁化](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)及[局部四阶亏损和二点下界](../../../ising-to-o-n/work/xy-cft/arm/fold.md#结论)。统一把自旋乘小常数除以 $a_l$。本柱撤场核的行和上界和第四迹上界均可由全格的[平面输入](../../../ising-to-o-n/work/xy-cft/arm/power.md#每个小窗上的输入)继承，使用 $2\Delta<3/2$。本柱完整邻域的半径至少为 $R/2$，所以小块上任意一对撤场二点从全格到本柱的损失至多为 $C g_{\lfloor R/4\rfloor}$，用[留盒路径](../../../ising-to-o-n/work/xy-cft/arm/transfer.md#保留软端占据)或[出盒折叠](../../../ising-to-o-n/work/xy-cft/arm/lower.md#一个体窗的误差量)。相对于 $a_l^2$，损失随 $l/s$ 一致趋小。撤场的 $X_f^4$ 随增边不减，因其复词展开非负。因此普通二点下界及全格平面第四累积量的严格负上界都能保留固定余量。$m_i/a_l\le w/a_l$ 也可任意小。若分块时边长相差一格，先用内接的正方形，其面积比有统一下界，$m_i$ 和 $K_h(i,u)=m_i/2$ 在块中均与 $w$ 可比。故 (6) 对这些块同样适用，常数至多缩小固定倍数。对 $v$ 同理。

由 (3)，以 $C_1 a_l$ 作上截断，$C_1$ 充分大时 (6) 右侧仍保留一半。因此在 (2) 中可取
$$
             L(x)=\mathbf1_{\{x\ge c_3a_l\}}\min(x,C_1a_l).
$$
再将块的比例固定得充分小，使 $M(f,f)/2$ 低于两个保留均值之积的一半。得到 $T(C_1a_l)^2\Pr_{uv}(F_A\ge c_3a_l)\ge c w^2$，而固定比例后 $a_l\asymp w$，遂得 (5)。上界方向由 (2) 以前的[第一矩](palm.md#不带加项的比较)立即给 $\Pr_{uv}(F_A\ge c_1 w)\le C/\sqrt T$。目前未消去这两种幂之间的差距。
