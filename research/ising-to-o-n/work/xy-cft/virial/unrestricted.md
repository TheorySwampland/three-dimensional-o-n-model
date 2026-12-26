# 无分离要求的径向任意阶估计

**研究推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。记号取[任意半径](general.md)及[局部密度费用](price.md)。本页把需另行估计的全部同壳、近距因素写成显式乘积。没有对荷表的点位、重合型或阶数作额外限制。

给定非空不同正中心表 $x_j$，按 $s(x_j)$ 非减排序，重数 $d^+_j\ge1$。负端含 $k$ 枚二荷 $u_i$ 及 $n$ 枚普通腿 $z_l$，$2k+n=\sum_j d^+_j$。所有位置的半径至多 $R$。点下标取该点半径，仍用 $\Lambda$ 计[有界方向损失的纪录](effective.md)，$V=\Lambda^{1/2}$。写
$$
       l_j=\min_{a<j} r(x_j,x_a)\quad(j\ge2),\qquad
       \mathcal N=(u_1,\ldots,u_k,z_1,\ldots,z_n).
$$
在负端表上每个二荷只占一个位置。以标签而非位置计数，令
$$
\begin{aligned}
    b(y)&=\lfloor\log_2\Lambda_y\rfloor,\qquad
    m(y)=1+\#\{z\in\mathcal N:b(z)=b(y)\},\\
    d(y)&=\min\left(s(y),\min_j r(y,x_j),
                        \min_{\substack{z\in\mathcal N\\z\ne y,\ y\text{ 为二荷}}}r(y,z)\right),
                 \qquad e(y)=s(y)/d(y).
\end{aligned}
$$
最后一个最小值只对二荷作，比较的是其它每一枚负标签，普通腿仅取前两个条件。空集最小值取无穷。普通腿同点因此没有额外近距费用。则存在只依赖模型的 $C_*$，使
$$
 \boxed{\begin{aligned}
 &C\left(\sum_j d^+_j x_j-2\sum_{i=1}^k u_i-\sum_{l=1}^n z_l\right)\\
 &\quad\le C_*^{1+k+n}\,V_R
     \prod_{y\in\mathcal N}(m(y)e(y))^{C_*}
     \prod_l\frac{A_{z_l}}{V_{z_l}}\,
     \prod_i\frac{A_{u_i}^2}{\widetilde\Theta_{u_i} V_{u_i}^2}
     \prod_{j\ge2} V_{l_j}
     \prod_j\left(\frac{V_{x_j}}{\widetilde\Theta_{x_j}}\right)^{d^+_j-1}.
 \end{aligned}}                                                       \tag{1}
$$
$V_{l_j}$ 可以换成 $V_{x_j}\min(1,\Lambda_{l_j}/\Lambda_{x_j})$。若 $n$ 固定，$m$ 中计入普通腿只改变常数。

## 负标签的局部归一

对二荷取[局部密度费用](price.md)的 $R_i=s(u_i),d_i=d(u_i),e_i=e(u_i)$，把 $m_i$ 取成 $m(u_i)$。各档 $\sum_i1/m_i\le1$，该文的证明不变。给所有活动二荷配偶极。余下每枚二荷换成两枚同点普通负腿。对这些非活动标记有
$$
                   \widetilde\Theta_{u_i}\lesssim (m_i e_i)^C,
$$
由 $\epsilon_i l_{d_i}\le C_0$ 及[有效荷比 (1)](effective.md)。以下所有标记参数均使用换成普通腿前的值。

记 $I$ 为活动表，置
$$
   H_I(x,y)=
        \begin{cases}
            G_{xy}D(s(x))/D(s(y)),&s(x)\le s(y),\\
            G_{xy}\widehat D(s(y))/\widehat D(s(x)),&s(x)>s(y).
        \end{cases}
$$
传递因子取[局部密度费用 (2)](price.md)。在全表或任一子表中增删一层对 $H_I$ 至多改变固定倍数，用两个半径上的公共外点及该文 (1)–(2)。只要 $x,y$ 都距 $u_i,v_i$ 至少 $d_i/32$，不要求它们是其余层的外点，就有
$$
       H_I(x,u_i)H_I(v_i,y)
             \lesssim W_i\epsilon_i\chi_i(x,y) H_I(x,y).            \tag{2}
$$
用该文 (5) 及传递因子的同一计算即可。此外 $H_I(x,u_i)\asymp H_I(x,v_i)$，这是该文 (4) 的相对梯度。

最终的负源表 $\mathcal A$ 对每枚普通腿取一个标签，对每枚活动二荷取 $u_i,v_i$ 两个标签。$v_i$ 沿用 $u_i$ 的 $m,e$。令
$$
      Z_a=m(a)e(a),\qquad
      \alpha_a=
      \begin{cases}
          1,&\text{普通腿},\\
          \widetilde\Theta_{u_i},&a=u_i,\ i\in I,\\
          W_i,&a=v_i,\ i\in I .
      \end{cases}
$$
对正中心 $p,q$ 与负源标签 $a,b$，允许重复，$P=\{p,q\},N=\{a,b\}$。有固定 $D_0<\infty$ 使
$$
 \begin{aligned}
    K_I(p,a)&\lesssim Z_a^{D_0} H_I(p,a)/\alpha_a,\\
    F_I(P;N)&\lesssim \sigma(P) B_I(E) (Z_a Z_b)^{D_0}
                  \frac{H_I(p,a)H_I(q,b)+H_I(p,b)H_I(q,a)}
                               {\alpha_a\alpha_b}.
 \end{aligned}                                                       \tag{3}
$$

## 证明重合端比较

先取 $i\in I$，$J=I\setminus\{i\}$，$u=u_i,v=v_i$。对正中心 $p$，或其它活动层的一个端点（该层也从表中暂时去掉），证
$$
         F_J(p,v;u,u)\lesssim Z_u^C
                       K_J(p,u)W_i/\widetilde\Theta_u.              \tag{4}
$$
按[一次近的异号配对 (2)](active.md#一次近的异号配对)的共同分母递推。空表由[近异号腿 (4)](price.md)给出。删除 $\ell$ 时余表为 $L$，误差的第二分子为 $F_L(p,v_\ell;u,u)$。所用[四腿界 (3)](price.md)中新出现的 $U$ 至多 $C e_i^{4\kappa}$，因为所有异号对中都有 $u$，其它活动层端点、正中心离它至少 $c d_i$。其余两点比按 (2) 支付 $\epsilon_\ell\chi_\ell$。
具体地，按原证明的两项，所有误差合计至多
$$
  C e_i^{4\kappa}\frac{W_i}{\widetilde\Theta_u}
   \sum_{\ell\ne i}\epsilon_\ell
        [\chi_\ell(v,u)+\chi_\ell(p,u) B_L(E_\ell)],
$$
其中 $E_\ell$ 是 $\{p,v_\ell\}$ 与 $\{u,u\}$ 之间的间隙，$L$ 暗含依赖删除次序。第一项以及第二项中 $R_\ell$ 在 $s(p),s(u)$ 间隔之外的部分直接按 $\Lambda$ 求和。间隔内第二项用
$B_L(E_\ell)\lesssim\min(\Lambda_{R_\ell}/\Lambda_u,\Lambda_u/\Lambda_{R_\ell})^{1-\eta}$。
各档 $\sum\epsilon_\ell\le\epsilon$，故得 (4)。递推的分母下界仍由[相对变化 (1)](price.md)得到。

由 (4) 及 $K_I(p,u)=F_J(p,v;u,u)/K_J(v,u)$，有 (3) 第一行中 $a=u$ 的情形。$a=v$ 消去该标签，普通负腿直接用 (2) 所引的传递比较。对其余活动层的端点 $p$，若已删该层，亦可照用这一腿式。

两负端皆为外点时，[四腿界 (3)](price.md)的 $U$ 至多 $C(e(a)e(b))^{2\kappa}$，得到 (3)。若有负端 $v_i$，消去并按[重合端比较](active.md#消去背景负端)处理，特别 $b=u_i$ 时剩余两个负端在 $u_i$ 重合，给出所需 $\widetilde\Theta_{u_i}^{-1}$。
若有负端 $a=u$，用同一文的 (3)，即
$$
 F_I(p,q;u,b)\le
 \frac{F_J(p,q;u,b)F_J(p,v;u,u)+F_J(p,q;u,u)F_J(p,v;u,b)}
            {K_J(p,u)K_J(v,u)} .
$$
首项用 (4) 与余表估计，次项中 $b=u$ 时完全相同。否则
$$
  \begin{aligned}
     F_J(p,q;u,u)
       &\lesssim e_i^{4\kappa}\sigma(P) B_I(E)
                       H_I(p,u)H_I(q,u)/\widetilde\Theta_u,\\
     F_J(p,v;u,b)&\lesssim Z_b^C W_i H_I(p,b)/\alpha_b .
  \end{aligned}
$$
首行用负端重合，径向间隙扩大只可把 $B$ 增大一个固定倍率。次行用背景 Wick、一腿式及 (2)，保留真实方向，故即使 $b$ 很靠近 $v$ 也足够。这样每步至少有一个负端从活动位置变为外点。至多两次后终止，所有增长都只是 $Z_a,Z_b$ 的固定次幂，得到 (3)。

## 最终求和

对 $a\in\mathcal A$、任一正中心 $p$，
$$
             G_{pa}\lesssim e(a)^\rho A_{\max(s(p),s(a))},
$$
因 $r(p,a)\gtrsim\max(s(p),s(a))/e(a)$，且 $A_l/A_t\lesssim(t/l)^\rho$ 当 $l\le t$。取 $D_1>D_0+\rho$，用
$$
            \omega_a=\frac{\alpha_a V_a}{A_a m(a) Z_a^{D_1}} .
$$
如[任意半径的额外外端](general.md#额外的一枚外端)再加一枚探针，取 $\alpha=m=e=1$。其距全部原标签充分远，故 (3) 仍适用。源权乘入 (3) 后，新增的 $Z$ 及 $e$ 费用已被吸收，另余每枚 $1/m(a)$。每个 $b$ 档
$$
         \sum_{a\in\mathcal A:b(a)=b}\frac1{m(a)}\le 2.
$$
所以[倾斜的两次求和 (3)–(4)](source.md#倾斜后的两次求和)原样成立，$D$ 的比值仍用[传递 (2)](price.md)。首枚正中心的 $D$ 至多 $C^{1+k}$，由[删除层的相对误差 (6)](price.md#同步归纳中的改动)及传递得到。最后按[同号微分](source.md#同号微分)只取原负标签，每个活动二荷除以含 $W_i$ 的两枚源权并乘回 $C W_i$。每个非活动二荷补出 $\widetilde\Theta_{u_i}^{-1}$ 只需多收 $Z_{u_i}^C$。得 (1)。

若 $N_b$ 是 $b$ 档负标签数，则 $\prod_{y\in\mathcal N} m(y)\le C^{n+k}\prod_b N_b!$。用[局部对数的合计](general.md#换回未缩短的荷比)又可在每个二进半径壳加收实际正负标签数的阶乘固定幂后，按所给稀疏性把 $\widetilde\Theta$ 换回 $\Theta$。这两类计数使用不同的壳，不宜直接混为一项。
