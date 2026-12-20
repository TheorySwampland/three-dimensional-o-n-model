# 只在一张实层上比较两个条件场

沿用[中间分解](latent.md)的两种柱比较，记 $p_j^l$ 为 $X_j$ 在 $P_l$ 中的律，$\lambda=(P_0+P_1)/2$，$r_j(X_j)=\mathbb E_\lambda[\xi\mid s_{D_j}]$，$b_{j+1}=\lambda|r_{j+1}-r_j|^2$。仍假设在 $D_{j_0}$ 上的总变差至少为 $\delta>0$。本页取任意固定 $\beta>0$。各层按相同顺序排列同一水平位置的自旋，若有两臂则用直和。

## 一　相邻预测的对称相对熵

在 $\lambda$ 下记 $\nu_x$ 为给定 $X_j=x$ 后 $X_{j+1}$ 的条件律。因混合只改变最外层上的权，有一份公共正测度 $\alpha$ 使
$$
  \nu_x(dy)=e^{\beta x\cdot y-A(x)}\,d\alpha(y),\qquad
    A(x)=\log\int e^{\beta x\cdot y}\,d\alpha(y),\qquad
                              m(x)=\nu_x(y).
$$
$\alpha$ 可依赖 $j$，$A$ 在整个环境欧氏空间上定义。对 $x,x'$ 令 $d=x-x'$。于是
$$
 \begin{aligned}
   J(x,x')&=D(\nu_x\Vert\nu_{x'})+D(\nu_{x'}\Vert\nu_x)\\
       &=\beta d\cdot(m(x)-m(x'))\\
       &=\beta^2\int_0^1
             \operatorname{Var}_{\nu_{x'+td}}(d\cdot Y)\,dt .
 \end{aligned}                                                       \tag{1}
$$
前式展开对数，末式对 $A$ 求两次导数。

**命题。** 若 $j\ge j_0$，则对 $p_j^0,p_j^1$ 的任意耦合有
$$
 \boxed{\qquad
    \mathbb E J(X_j,X'_j)
         \ge c_\delta\log(1+1/b_{j+1})-C_\delta .
 \qquad}                                                             \tag{2}
$$
在内区长为 $cL$ 的任一确定性区间上，除至多 $\sqrt L$ 个层距外，右侧至少为 $c'_\delta\log L$。由于每个格点的条件均值模至多一，也有
$$
 \inf_{\text{耦合}}\mathbb E\sum_{x\in S_j}|s_x-s_x'|
              \ge\frac{c_\delta\log(1+1/b_{j+1})-C_\delta}{2\beta} .
                                                                    \tag{3}
$$
这是单张层面上的距离。式 (1) 若另有沿所得方向的一致协方差上界，还可把 (3) 的代价改成单层欧氏平方距离。

为证，置
$$
    e_j(x)=\int|r_{j+1}(y)-r_j(x)|^2\,d\nu_x(y).
$$
有 $\lambda e_j=b_{j+1}$。对任一耦合，按[原标签的均值差](rigid.md#二直接使用原来的两份律)，以固定正概率有
$$
     r_j(x)-r_j(x')\ge\delta^2,\qquad
                     e_j(x)+e_j(x')\le C_\delta b_{j+1}.             \tag{4}
$$
若 $b_{j+1}=0$，这与 $\nu_x,\nu_{x'}$ 互相绝对连续矛盾。以 $r_{j+1}$ 为测试，对这两个条件律应用[二元相对熵下界](rigid.md#三恢复同一标量所需的相对熵)，给出 (2)。

## 二　下一层的内积或额外信息

(4) 还给出样本内积的结论。先固定其中的 $x,x'$，写
$$
  R(y)=\log(d\nu_x/d\nu_{x'})(y)=\beta d\cdot y-A(x)+A(x'),
    \qquad l=b_{j+1}.
$$
用事件 $E=\{r_{j+1}(y)>(r_j(x)+r_j(x'))/2\}$。则
$\nu_x(E^c)+\nu_{x'}(E)\le C'_\delta l$。在 $E\cap\{R<\frac12\log(1/l)\}$ 上用 $d\nu_x\le l^{-1/2}d\nu_{x'}$，得到
$$
   \nu_x\{R<\tfrac12\log(1/l)\}
        +\nu_{x'}\{R>-\tfrac12\log(1/l)\}\le C''_\delta\sqrt l
                       \qquad (0<l\le1).
$$
因此对 $\nu_x,\nu_{x'}$ 的任意耦合，
$$
       \Pr\{\beta d\cdot(Y-Y')\ge\log(1/l)\}
                                        \ge1-C''_\delta\sqrt l .     \tag{5}
$$

现给定任意完整的柱耦合 $(s,s')$，不要求逐层因果。定义
$$
       H_j= I(X_{j+1};X'_j\mid X_j)
                            + I(X'_{j+1};X_j\mid X'_j)
$$
为在该耦合下计算的条件互信息之和，允许无穷。则对充分小的 $b_{j+1}>0$，
$$
 \boxed{\quad
  \Pr\{\beta (X_j-X'_j)\cdot(X_{j+1}-X'_{j+1})
                           \ge\log(1/b_{j+1})\}
       \ge c_\delta-\frac{C_\delta(1+H_j)}{\log(1/b_{j+1})}.
 \quad}                                                              \tag{6}
$$
事实上，给定当前两层后的第一个样本下一层条件律记为 $q_{x,x'}$。由链式法则，
$$
 \mathbb E D(q_{X_j,X'_j}\Vert\nu_{X_j})
   = I(X_{j+1};X'_j\mid X_j)
      +\mathbb E_{P_0}D(P_0(X_{j+1}\in\cdot\mid X_j)\Vert\nu_{X_j})
   \le I(X_{j+1};X'_j\mid X_j)+\log 2 .
$$
末项只用 $D(P_0\Vert\lambda)\le\log 2$ 和投影。第二个样本同理。在 (4) 的事件上，对 (5) 前的两个单侧小概率事件分别用二元相对熵移回实际条件律。参考概率至多 $C_\delta\sqrt l$，故转移后的概率至多 $C_\delta(1+D)/\log(1/l)$，其中 $D$ 为相应条件相对熵。再对 $(x,x')$ 积分即得 (6)。

若耦合按层向外生成且各边在给定双方过去后仍使用各自原来的下一层条件核，则 $H_j=0$。对任意耦合，(2) 不付这项代价，但 (2) 读的是条件均值，不是给定两张当前层后实际联合抽得的两张下一层。二者的区别在 (6) 中保留。
