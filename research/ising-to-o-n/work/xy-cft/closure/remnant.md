# 形式磁图的剩余权也在同一三次方向

**原格推导，待复核。** C123 用 [C122](residue.md#结论) 的 $1-r_i$、$y$ 和字母层。原格真律仍记 $P$，$\gamma=\rho/2$。记
$$
                 A_i=r_i\mathbf1_{\{|r_i|>d^{1/5}\}},\qquad
                             B_i=r_i-A_i .
$$
$A_i$ 允许两种符号。$B_i$ 是一处小项，与整只外圈的 $B$ 分开。仍用半宽下标 $m$ 表真实条件预测在四倍自由盒的壁一阶。沿用 [C114 的参数](mark.md#计数和权) 及原来同一份 $a=d^{\gamma+o(1)},v_*$。取 $R\asymp d^{-\alpha}$，$\alpha>0$ 足够小。C122 的 $\beta$ 可另取较大的一份小数，$0<\alpha<\beta/10$。以下的 $\varepsilon$ 损失可在 $\alpha$ 及所需高带后预定，两律的 $\epsilon$ 及 $\xi$ 取得足够小，$\epsilon$ 用于 [C122 (2)](residue.md#第一层去掉全部磁次数)。若该页的外部费用需先于 $\alpha$ 定幂，可用固定损失 $1/100$ 的 [E211](../extended/model.md#结论) 估外项，在内部势处另以任小损失使用该页。高截断次数及所用实图不变。

## 指定位置的壁费用

任取固定 $k$ 及互异的 $i_1,\ldots,i_k$，只需计费壁离所列位置都有足够余量，至少可放一只半宽 $d^{-2\xi}$ 的盒。则
$$
 \boxed{\begin{aligned}
   m(|r_i|)&\le d^{\gamma-\varepsilon},
                 &m(|B_i|)&\le d^{\gamma+1/10-\varepsilon},\\
      m\left(\prod_{\nu=1}^k|A_{i_\nu}|\right)
        &\le C_k d^{k(\gamma-\varepsilon)} .
 \end{aligned}}                                                       \tag{1}
$$
在全格期望亦成立。首行由 $P|r_i|\le d^{2\gamma-\epsilon}$、$|r_i|\le1,\,|B_i|\le d^{1/5}$ 及 [真实二阶起步 (4)](../equator/remainder.md#一枚外部乘子)，支撑与起壁之比的幂可预定充分大。

第二行需留意不同位置选位所看的盒会相交。将每个 $|A_i|$ 分到 $b<|A_i|\le 2b$，$d^{1/5}/2\le b\le1$，共 $O(L)$ 档。不同位置必是不同分量的代表。在任一这样的分量中，遇到地方比违规或正向截断，直接按 [C114 (1)](mark.md#计数和权) 的多圈见证。其余情形合并的 $1-r_i$ 是 $\exp(\sum_{u\in C} U_u)$。至少一处 $u$ 有
$$
                      |U_u|\ge c b\, d^{3\xi} .
$$
确实否则绝对和至多 $b/4$。$U_u$ 使用 [C122 (3)](residue.md#第一层去掉全部磁次数) 的相同地方代表，故这个见证的 $q$ 概率至多 $C b^{-1}d^{2\gamma-\epsilon/4-3\xi}$，先另计 $G_u^c$。各见证相距大于 $d^{-\xi/2}$。每处真二阶起步后切小壁，乘幅度 $2b$ 给 $C b^{1/2}d^{\gamma-\epsilon/8-2\xi}$。枚举 $O(d^{-3\xi})$ 个候选并对 $b$ 求和即可。对 C114 中有很多互离旧异常的一类，原来选的固定多处已给此上盖，按同一方式计入。此证明也容许在同一计费壁上先对各位取绝对值再积分私有数。

给半宽至多 $d^{-\beta}$ 的任意位置集 $I$，有
$$
   P\left|\prod_I(1-r_i)-
            \left(1-\sum_I r_i+\tfrac12\sum_{i\ne j\in I} A_i A_j\right)
        \right|\le C d^{2\gamma+c} .                               \tag{2}
$$
取 $\beta,\varepsilon$ 充分小，$c$ 可为 $1/20$。确实从二次起，凡含一枚小项者，一枚先用 $d^{1/5}$，另一枚付 $P|r_i|$，其余按模界。三枚大项直接用 (1)。展开只须到三枚，保留余下子积时逐值仍有上界二。位置数损失不超过 $C d^{-9\beta}$，故足够。任一同层实测 $G$ 可按模上界使用此式。只在二次以上去掉小项。

## 同方向

令 $t=t(R)$，$\lambda_{h,t}$ 取 [C115](shell.md#单枚的整份系数) 的同一高带，$W_h(t)$ 为该处的实际点列。写
$$
    \widetilde X_t=R^3r_0,\quad
    \widetilde Y_t=\tfrac12 R^3 A_0\sum_{j\ne0}\theta(j/R)A_j,\quad
           f_r(t)=P_{\rm x}\lambda_{3,t}\widetilde X_t .
$$
则
$$
 \boxed{\qquad
            f_r(t)/a\longrightarrow v_* ,\qquad
        m_{cR}\!\big(\widetilde X_t-W_3(t)f_r(t)\big)
                            \le C_c d^{\gamma+\kappa}
                                     \quad (c>0\text{ 固定}) .
              \qquad}                                               \tag{3}
$$
$\kappa>0$ 可依 $\alpha$ 及能隙。$r_0$ 换成 $A_0$ 也成立。第二式只用 (1)、单点真一阶及有限高度，逐行按 [C115 (2)](shell.md#单枚的整份系数) 即得。因 $R^3 m(B_0)=o(d^{\gamma+\kappa})$，两种三次系数还只差 $O(d^{\gamma+\kappa})$。这里的 $B_0$ 指一处小项。

为证方向，使用所问任一轨道 $O$ 的同一份 $\Lambda_j$ 与 $U_J$，见 [C114](mark.md#计数和权)。固定 $0<y'<\alpha/100$ 作 Ga7 的外圈指数，与形式图的参数 $y$ 分开。取 $D'=\lfloor d^{-\alpha-2y'}\rfloor$，$J=\lceil3y'L/\log K\rceil$，$V'_D=\prod_{B_{D'}}(1-r_i)$。在 $R_J$ 的壁上
$$
                       m_{R_J}(U_J V'_D)=O(d^{3\gamma+3}).         \tag{4}
$$
确实每一枚 $r$ 与 [C122 合并分量](residue.md#合并分量) 前的 $z$ 使用相同代表。故任一此种子积逐值至多 $2\prod_{B_{D'}}(1+z_i)$，即使分量穿过边界也成立，因为添入的 $W$ 总和至多 $C (D')^3 d^{1/2}$。对该页重新选取的 $T$ 用 [Ga7 (1)](../gas/filter.md#结论) 即得 (4)。Ga7 的证明只用 Ga3、正驻定端的原律及正环选择。若同时使用旧 $|z|$ 的归一，则 $\alpha,y'$ 及几何按两份 Ga7 同时选定。

由 (4) 有
$$
            r_O^+(t)=\mathcal L_t
                      \left(U_J\sum_{B_{D'}}r_i\right)+o(a).
                                                                    \tag{5}
$$
在此带权配对中，单点小项可先按逐值总模 $O((D')^3d^{1/5})=o(1)$ 处理，付 $b_J\Lambda_J(U_J)=r_O^+(t)=O(a)$，负部为任意高幂。删掉这些项后，乘积与一次截断的差至多 $C\sum_{i\ne j}|A_i A_j|$，按 (1) 的壁费用再乘 $b_J$ 仍为 $o(a)$。所以 (5) 对 $A_i$、$r_i$ 都成立。这里不将单独的 $P|B_i|$ 当作对非磁外测的费用。

令 $a'=\max(a,|f_r(t)|)$，取子列有 $f_r(t)/a'\to v'$。非零时由 (3) 第二项和 [有限高度消去](../extended/admissible.md#结论)，$v'$ 只能在允许的三次正底上。位置对 $r_i$ 取模时，也有
$$
                         m_{cR}(|r_i|)\le C a' R^{-3}.
$$
此处壁心在 $i$。确实 $r_i$ 的负部至多 $C d^{\tau/2}$，真一阶仍不超过 $d^{2\gamma-\epsilon}$，故用真实二阶起步给该部 $O(d^{\gamma+\tau/4-\epsilon})$，在 $\alpha$ 充分小时比 (3) 的误差更小。因此 [Ga11 (1)](../gas/probe.md#结论) 由 (5) 对 $a'$ 归一后原样成立，$\lambda$ 换为 $\langle e_O,v'\rangle$。具体在固定分离位置用 (3) 第二项，随环数的可和尾先舍去最后至多四环，以固定比例 $R$ 小壁上的模界和前段 $U_i$ 在 $m$ 的衰减求和。磁点接近位置一次只缩一张壁，(4) 仍有前面的正环余量。固定几何下该处的 $\delta$ 邻域只付 $C\delta^{3-\beta_0}$，$\beta_0<1$。故完整积分恰是 [Ga12 (2)](../gas/derivative.md#结论) 的 $c_{+,O}$。与旧的 $r_O^+(t)/a\to c_{+,O}\langle e_O,v_*\rangle$ 比较，逐轨道得 $v'=(\lim a/a')v_*$。由 $a'$ 的定义及 $\|v_*\|=1$，必有 $a'/a\to1$，证明 (3)。

## 全三次层的壳差

以 $\widetilde e(t)=\lambda_{3,t}(\widetilde X_t-\widetilde Y_t)$，**不取非磁投影**。由 (1) 及 (3)，[C115 (3)–(4)](shell.md#成对的壳) 的逐项推导给每个固定 $l$
$$
 \boxed{\quad
      \widetilde e(t+l)=T_3(t,l)\widetilde e(t)
                      -2\pi l\,a^2\mathcal C(v_*,v_*)+o(a^2),
      \qquad
             \|P_{\rm m}\widetilde e(t)\|\le d^{2\gamma-10\alpha}.
       \quad}                                                       \tag{6}
$$
两份 $A$ 与 $r$ 的壁差只用在已分离两点的壳源上，误差是 $O(d^{2\gamma+\kappa/2})$。单项的磁分量在 (6) 的换算中一直保留。
