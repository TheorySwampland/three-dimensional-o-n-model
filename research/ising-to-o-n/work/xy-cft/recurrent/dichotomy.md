# 三次幂端点没有间歇饱和

**研究推导，待复核。** 在[两处同心窗](pivot.md)的三维自由 XY 极限上取所有紧支非负光滑概率窗 $q$，每一窗各取 $h\to0$ 的任意子列。沿用
$$
      a_h=|B_h|^{-1}\int_{B_h}G,\qquad
          A_h=G(q_h,q_h),\qquad
      d(q_h)=\mathcal A(q_h,q_h;q_h,q_h).
$$
每个固定形状有 $A_h\asymp_q a_h$，$d(q_h)\lesssim_q a_h^3$。对每一份所得的极限 $G,\mathcal A$，有如下二分。

* 对每个这样的 $q$，$d(q_h)=o(a_h^3)$。
* 对每个这样的 $q$，$d(q_h)\asymp_q a_h^3$，下界还可以依赖 $G,\mathcal A$，但不依赖缩小序列。此时所有[跨组接触](oneleg.md)的后续标量 $c$ 都严格正，任意两个比值至多二。

两项均允许把 $q$ 换成球或方盒的等概率密度，因其上下都可用光滑窗的正常数倍逐点夹住，$\mathcal A$ 为正测度且各位置边缘对体积绝对连续。第二项会给
$$
 \lim_R \frac{D_{\lfloor hR\rfloor}}{D_R}\asymp a_h
$$
在固定 $h$ 先取极限的意义下成立，$h$ 足够小；取 $R$ 的格点列已选到上述两份极限。这里没有排除第二项。

## 混合两列

以 $\alpha,\beta$ 标记两种选择，允许不同的窗和不同的半径列，分别取得[双中心比较 (2)](pivot.md#接触与三种标量)的
$$
      P_h^\alpha,V_\alpha,T_\alpha,c_\alpha,
                     b_\alpha,r_\alpha,d_\alpha
$$
及其 $\beta$ 版本。$P_h^\alpha$ 是所选概率窗的自相关核按其 $G$ 积分归一化；$d_\alpha$ 是双接触的剩余标量，与四次齐次的 $d(q_h)$ 区分。

有
$$
        \boxed{\qquad
           (r_\beta+c_\alpha)^2\le
                   c_\beta(r_\alpha+c_\alpha+d_\beta).
                       \qquad}                                      \tag{1}
$$
为说明两列可在这里交换，先证
$$
                b_\alpha(P_h^\beta)\longrightarrow r_\alpha         \tag{2}
$$
无论 $\beta$ 如何选择。$B$ 是[同组的全列接触](scalar.md#固定中心)，有
$B(B_l(0),J)\lesssim l^3 a_l$ 对每一固定非负大窗 $J$，见[双接触的小球估计](pivot.md#接触与三种标量)。它在剩余两变量满足小相反势。第一位置取 $P_h^\alpha$，第二位置取任一非负连续紧支窗 $F$，得
$$
                    b_\alpha((1+wG)^{-1}F)\ge0
$$
在[变号相反势](signed.md)的许可范围。事实上作用于 $P_h^\alpha$ 的修正在固定紧区至多为 $C d_h^{-1}(|x|+h)^{-31/20}$，按刚才的小球估计积分至多 $C h^{-1/10}/d_h=o(1)$，同[跨组的单腿比较](oneleg.md#从一对腿到单腿)。

于是对任意极限值 $r'=\lim b_\alpha(P_h^\beta)$ 都有 $b_\alpha\ge r' G$。确实用[两座嵌套环](oneleg.md#一根腿的两座嵌套环)中只保留原点一座的证明。各个核可先挖去足够小的内孔，因 $b_\alpha\le2T_\alpha$ 无原子，且 $P_h^\beta$ 各自连续有界。令环数趋无穷，传递系数之和为一。比值有界由 $b_\alpha\le2T_\alpha$ 和[后续标量 (4)](oneleg.md#单腿与两处接触)。把 $b_\alpha\ge r'G$ 用于 $P_l^\alpha$，有 $r_\alpha\ge r'$，反过来用 $b_\alpha\ge r_\alpha G$ 得 (2)。

现在用 $\alpha$ 作[两个中心的压缩 (3)](pivot.md#两个中心)，在外面令两中心的位移按 $P_h^\beta$ 平均。由 (2)、$T_\alpha(P_h^\beta)\to c_\alpha$、$D_{V_\alpha}(P_h^\beta)\to0$，所得不等式为
$$
 V_\beta(F,F)-(u+v)(b_\beta(F)+T_\alpha(F))
       +\tfrac12(u^2+v^2)(r_\alpha+c_\alpha)+uvd_\beta\ge0 .
$$
取 $u=v$，$F$ 用 $\beta$ 的许多同心窗平均。$V_\beta(F,F)$ 的迭代极限为 $c_\beta$，中间两项给 $r_\beta+c_\alpha$。看判别式即得 (1)。

## 回到小窗

因为 $d_\beta\le2r_\beta$、$r_\alpha\le c_\alpha$，(1) 给
$$
              (r_\beta+c_\alpha)^2
                           \le2 c_\beta(r_\beta+c_\alpha),
          \qquad c_\alpha\le 2c_\beta .
$$
如果所有标量为零，每列均可进一步抽列由[共同标量检验 (2)](scalar.md#结论)得到小量，故第一项成立。

否则有与所选窗及子列无关的 $c_*>0$，$V_\alpha(F,F)\ge c_*[(GF)(0)]^2$ 对一枚固定非零非负大窗 $F$ 成立。由 $V$ 的定义及抽列反证，对每个 $q$ 的全部小半径，
$$
    v_h:=\mathcal A(q_h,F;q_h,F)\gtrsim a_h .
$$
写 $u_h=\mathcal A(q_h,q_h;q_h,F)$。由[两对 Cauchy](opposite.md#小窗的一根腿)，
$$
              v_h^2\lesssim u_h,\qquad
                        u_h^2\le d(q_h)v_h .
$$
故 $d(q_h)\gtrsim v_h^3\gtrsim a_h^3$，得到第二项。
