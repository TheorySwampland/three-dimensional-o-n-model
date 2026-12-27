# 正窗的局部四次亏损与高响应点的共同零点

研究推导，待复核。取任意有限铁磁球面图，零场，$z=X+\mathrm iY$。普通强度非负，允许先给各点固定半径 $r_i\ge0$，将它们乘到键和端点上。固定非负实窗 $f,w$，写
$$
  L=\langle z_f\bar z_w\rangle,\quad
  H=\langle z_f^2\bar z_w^2\rangle,\quad
  V_g=\langle |z_g|^2\rangle,\quad
  d_{f|w}=V_w-\frac{\langle z_f z_w\bar z_w^2\rangle}{2L}.
$$
以下只考虑 $L>0$。$d_{f|w}$ 是一枚 $f$ 腿和三枚 $w$ 腿的四次累积量的负值所给的尺度。特别 $V_w d_{w|w}=V_w^2-\langle |z_w|^4\rangle/2$。

## 窗的比较

对所有 $N\ge2$ 有
$$
 \boxed{\quad H\ge c\,
      \frac{L^4}{L^2+\min(V_f d_{f|w},V_w d_{w|f})} .\quad}          \tag{1}
$$
特别取 $f=\delta_i$，给相应的 $L,H$ 加下标 $i$，有更明确的界
$$
 \boxed{\quad
     H_i\,r_i^2 d_{i|w}\ \ge\ \frac{27}{128} L_i^4,\qquad
     0<d_{i|w}\le\sqrt{V_w d_{w|w}} .
      \quad}                                                       \tag{2}
$$
例如若 $r_i\le1$ 且 $d_{i|w}/V_w\lesssim (L_i/\sqrt{V_w})^\delta$，则
$H_i\gtrsim L_i^{4-\delta}/V_w^{1-\delta/2}$。尚无一般图上这种额外的亏损上界。

在场 $2\sqrt t\,X_w$ 中，用下标 $t$ 表期望。按[局部磁窗的实场表](local.md#正交场的两侧界)，
$$
 \frac{\langle z_f\rangle_t}{\sqrt t}
     = \ell_f(t)=\int\frac{d\rho_f(a)}{1+ta},
 \qquad
     \langle z_f^2\rangle_t\le tH/2,                                \tag{3}
$$
其中 $\rho_f$ 是非负测度。第二式由[共同转动和同号比较](../disorder/average.md#角模型的局部导数)应用于 $z_f^2$，再在零处读出首项。这一步适用所有分量数。展开第一式即有
$$
  \rho_f([0,\infty))=L,\qquad
  \int a\,d\rho_f(a)=L d_{f|w}.
$$
特别 $\ell_f(t)\ge L/(1+t d_{f|w})$。若
$$
      \langle e^{2\sqrt t\,X_w}\rangle
          =\prod_{\nu}(1+a_\nu t) ,
$$
则 $\rho_f$ 只支在 $\{a_\nu\}$，因实场函数在虚轴以外解析，各非零极点只能来自配分零点，零处质量由磁化有界排除。这里 $a_\nu>0$ 按重数列出。对 $f=w$，对数微分给 $\rho_w=\sum_\nu a_\nu\delta_{a_\nu}$，故 $d_{f|w}\le\sup a_\nu\le(\sum a_\nu^2)^{1/2}=\sqrt{V_w d_{w|w}}$。

给定 $XY$ 平面上的半径后，把场收在一个角度固定为零的外点。对任意两个单点用[圆周双角 Gram](../disorder/move.md#圆周上的三点)，得
$$
    \widehat z_i\,\widehat z_j\le
             \sqrt{\widehat{z_i z_j}\ \widehat{z_i\bar z_j}},
$$
帽号表示此时的条件角期望。按 $f_i f_j$ 求和，再对半径平均，两次 Cauchy 得到
$$
        \langle z_f\rangle_t^4\le
           \langle z_f^2\rangle_t\,\langle |z_f|^2\rangle_t .
$$
取单点，末因子至多 $r_i^2$，故
$$
           r_i^2 H_i\ge 2t\,\ell_i(t)^4
                     \ge \frac{2tL_i^4}{(1+t d_{i|w})^4}.
$$
选 $t=1/(3d_{i|w})$ 即为 (2)。

对一般窗和 $N\ge3$，沿真实场 $sX_w$ 用[两窗的根速度 (2)](speed.md#结论)的 $k=1$ 情形，横向两窗都取 $f$。由 Cauchy，$\sqrt{2\langle Y_f^2\rangle}$ 关于 $s$ 的导数绝对值至多为 $\langle Y_fY_w\rangle$。后者由整体转动为 $\ell_f(s^2/4)/2\le L/2$。因此
$$
       2\langle Y_f^2\rangle_t\le
                        (\sqrt{V_f}+\sqrt t L)^2.
$$
$N=2$ 时直接用圆周横向比较，右边可仅取 $V_f$。取 $t=1/(d_{f|w}+L^2/V_f)$，有 $\langle |z_f|^2\rangle_t=\langle z_f^2\rangle_t+2\langle Y_f^2\rangle_t\le tH/2+4V_f$，从而
$$
     t^2 L^4/16\le(tH/2)(tH/2+4V_f).
$$
若 $tH/2\le4V_f$，得到 $H\ge tL^4/(64V_f)$。若相反则 $H\gtrsim L^2$。交换两窗得到 (1)。

## 高响应点共享有限个极点

更直接地，在单点式中选 $t=1/s$ 得到
$$
        \rho_i([0,s])\le 2^{3/4}(s r_i^2 H_i)^{1/4}.                \tag{4}
$$
因此在任意一组点上若 $r_i\le1,\ L_i\ge u,\ H_i\le B u^4$，取 $s=1/(128B)$，则 $a_\nu\ge s$ 的那些极点承担每处至少一半的 $L_i$。不同极点的数目至多 $128B V_w$。从而必有同一个极点，在这组点中至少 $1/(256B V_w)$ 的比例上，各自的 $\rho_i$ 质量至少 $u/(512B V_w)$。这由逐点选取最大的一项及抽屉原理直接得到。这里只保证所选比例的点，不指定极点为最靠近原点的一个。

## 在同阶的条件角图上

使用[同窗两桥](overlap.md#去掉正交补标记)的 $N=3,4$、$\lambda_0,b,I$ 和同阶假设，取 $u=R^{-3/16}$。给定角表后将本页的 $w$ 取为 $b$，$f=\delta_i$，$L_i,H_i,V_b,a_\nu,\rho_i$ 都在该角表上计算。则
$$
  \boxed{\qquad
     \mathbb E_{\lambda_0}
        \max_{\{a_\nu\ge R^{-o(1)}\}}
             \sum_{i\in I} \rho_i(\{a_\nu\})^2
                     \ \ge\ R^{3/2-o(1)} .
         \qquad}                                                   \tag{5}
$$
阈值表示可选取一列趋零至多损失任意小幂的正数；无极点过阈值时取零。

若使用[远距响应 (3)](../../../ising-to-o-n/work/non-gaussianity/fock/level.md#饱和条件)的确定权饱和列，则有更具体的结论。以至少 $R^{-o(1)}$ 的初始表概率，可选**同一个** $a\ge R^{-o(1)}$ 和 $R^{15/8+o(1)}$ 个点组成的集合 $S'$，使
$$
 \begin{gathered}
       \rho_i(\{a\})=R^{-3/16+o(1)}\qquad(i\in S'),\\
       \sum_{i\in S'}\rho_i(\{a\})^4=R^{9/8+o(1)},\qquad
       \sum_{i\in S'} b_i\rho_i(\{a\})\le R^{-3/8+o(1)} .
 \end{gathered}
$$
相反，整个窗的质量 $\sum_i b_i\rho_i(\{a\})=n_a a$ 至少为 $R^{-o(1)}$，其中 $n_a$ 是该零点重数。该质量的固定比例需至少 $R^{19/8-o(1)}$ 个点才能承担。确实在所引页的集合 $S$ 上用 (4) 后的抽屉原理即可选取 $S'$，其中 $V_b$ 的限制仍由固定阶矩保证。因 $b_i\lesssim R^{-33/16+o(1)}$ 得最后一项。还可要求整个窗内 $\sum_i L_i^4\le R^{9/8+o(1)}$，由该页的四次幂上界 $L_i^4\le H_i V_b$、真实图的 $\sum_i\mathbb E H_i\le R^{9/8+o(1)}$ 及 Markov 即得。因此任意 $D$ 的质量至多 $R^{-33/16+9/32+o(1)}|D|^{3/4}$，如所需。$S'$ 未必继承 $S$ 中的远距点对数下界。

确实[同窗两桥 (3)](overlap.md#去掉正交补标记)与该页的 $L_i/2\ge x_i(a)$ 给
$$
       \sum_{i\in I}\lambda_0(L_i\ge u R^{-o(1)})
                              \ge u^{-10} R^{-o(1)} .
$$
另一方面 $\mathbb E_{\lambda_0} H_i\lesssim M^2 R^{o(1)}=u^{10}R^{o(1)}$，由真实图的零场同号配对上界和[局部磁窗的包络](window.md#两端的磁化包络)在零场的版本得到。故可在上式中增加 $H_i\le u^4R^{o(1)}$ 的限制，只须取得稍大的损失。再由 $V_b^k\le \widehat{|z_b|^{2k}}$ 和真实窗的固定阶矩有界，可加 $V_b\le R^{o(1)}$ 的限制。精确地，先指定任意小的固定正幂，两处用 Markov，第二处取足够大的固定 $k$，最后按对角列选幂数趋零。现在对每张表上的保留点集用 (4) 后的共同极点结论。每个保留点在平均下至少贡献 $u^2 R^{-o(1)}$ 的平方质量，便得 $u^{-8}=R^{3/2}$ 的下界。此步没有把条件角图的极点改读成原球面图的极点。

## 同一极点的空间读数

给 $a>0$ 记配分中值 $a_\nu=a$ 的重数为 $n_a$。取任意实表 $v$，不必同号，定义 $\rho_v=\sum_i v_i\rho_i$。还可同时比较这些极点的全部空间读数，
$$
  \boxed{\quad
     \sum_{a>0}\frac{\rho_v(\{a\})^2}{n_a}
       \ \le\ \langle z_v\bar z_w\rangle^2
                    -\tfrac12\langle z_v^2\bar z_w^2\rangle .
         \quad}                                                      \tag{6}
$$
求和只遍历实际极点，不重复计数。尤其对 $L_i L_j>0$，
$$
     \sum_{a>0}\frac1{n_a}
        \left(\frac{\rho_i(\{a\})}{L_i}
                       -\frac{\rho_j(\{a\})}{L_j}\right)^2
       \le \frac{\langle z_i z_j\bar z_w^2\rangle}{L_i L_j}
                -\frac{H_i}{2L_i^2}-\frac{H_j}{2L_j^2}.
$$
这可用于加权组合位置，原来的 $\rho_i$ 不必只含一个极点。

证明先取[平衡多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#平面荷的逼近系数)，将负荷源固定为 $w$，正荷源记为 $p$。以零处归一得到非负系数的实稳定多项式 $P(p)$，在紧集上一致收敛于 $\langle e^{z_p+\bar z_w}\rangle$。取次数 $d$，将它齐次化成 $s^d P(p/s)$。由两荷源平衡性，$p/s$ 的替换等于在负荷源用 $w/s$。在 $\operatorname{Im}s>0$ 时，非零负荷源位于下半平面，故齐次化保持实稳定。零源按特化处理。于是齐次式沿严格正方向双曲，取极限仍沿 $(1,0)$ 双曲，因该处值一。

限制到三维实线性空间 $(s,p)=(s,t w+b v)$。按[三元双曲形式的对称行列式表示](../disorder/stable.md#实盒到复盒)，可写成
$$
                \det(sI+t A+b B)
$$
其中 $A,B$ 实对称，$A\succeq0$ 由 $P(t w)$ 在 $t>0$ 无零点。这里不要求 $B$ 半正定。设 $E_a$ 是 $A$ 的本征值 $a$ 的投影，则
$$
 \left.\partial_b \log P(t w+b v)\right|_{b=0}
       = \sum_a \frac{\operatorname{tr}(E_a B)}{1+ta}.
$$
各块用 Cauchy 后，左边分式系数的平方除以相应重数再加和，不超过
$\operatorname{tr}B^2=-\partial_b^2\log P(bv)|_{b=0}$。在极限中，分式本身正是 (3) 的 $\ell_v(t)$，由正负总次数平衡即可见。对任意有限组极点，在各自小圈上将分式乘 $-1/t$ 后取留数和，即得该圈内所有分式系数的和。用 Cauchy 先合并每个圈，再由紧集一致收敛传极限，重数按零点计数传递。最后在零点展开二阶导，并任取极点的有限子集，得到 (6)。


## 条件角图中的近邻

在 (5) 的圆周图内，若 $i,j$ 最近邻，$r_i,r_j\ge c_0>0$ 且原键在正紧区间，则
$$
       \sum_a\frac1{n_a}
        \left(\frac{\rho_i(\{a\})}{L_i}
                       -\frac{\rho_j(\{a\})}{L_j}\right)^2
                       \ \lesssim_{c_0}\ H_i/L_i^2 .                \tag{7}
$$
确实给定每枚窗标签的位置后，用[角荷的局部换位 (3)](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)把一枚正荷从 $i$ 移到 $j$，两端的半径比有固定上界。于是 $L_j\asymp L_i$ 且 $\langle z_i z_j\bar z_w^2\rangle\lesssim H_i$。代入 (6) 即得。特别在一条路上若每个位置均有 $L_i\ge u R^{-o(1)},\ H_i\le u^4 R^{o(1)}$，且半径有固定正下界，任一重数至多 $R^{o(1)}$ 的指定极点在两端承担的比例相差至多路长乘 $u R^{o(1)}$。已有点数下界未给出符合这些条件的连接路。
