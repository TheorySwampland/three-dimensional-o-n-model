# 混合点态矩中每单位净荷的外场费用

**研究推导，待复核。** 取三维临界自由 XY，假设[非零全格距极限](../normalization.md)。仍用[内区二荷](interior.md)与[外场磁表](table.md)的记号。令 $w=W_{\lfloor R/8\rfloor}$，$s\le R/1000$，$w\le\epsilon_0 a_s$。在 $Q_{\lfloor R/16\rfloor}$ 内取直径至多 $s$ 的一组点 $x_i$，各有一枚 $n_i=\pm1$ 或 $\pm2$ 的标签，允许重合。令
$$
        N=\sum_i n_i,\qquad
        d_i=\max(1,\min(s,\min_{j\ne i}|x_i-x_j|_\infty)).
$$
若 $h$ 仅支在 $Q_R$ 外，则
$$
   \boxed{\quad
       0\le \left\langle \prod_i z_{x_i}^{n_i}\right\rangle_h
          \le C_n (w/a_s)^{|N|}
                \prod_{|n_i|=1} a_{d_i}
                \prod_{|n_i|=2} b_{d_i} .
    \quad}                                                        \tag{1}
$$
常数可随标签数 $n$ 变化。允许原普通图是任意自由子图及逐边削弱。因而在[真实外部预测 (3)](table.md#对真实外部读数的后果)的非中性情形，$e_r$ 可换成同一尺度的 $w/a_r$ 并取精确指数 $|N|$，而且对每张点态表亦有相应的最大范数界。对 $N=0$ 这里仅给总矩，不替代该文的差界。

## 当地的三点

把场接到共同自由点 $\star$，用 $C$ 记增广磁矩。$|N|$ 枚场腿同号，恰补足总荷。由 Ginibre 先将普通边补满。下文所有辅助端仍在内部。在至多 $2s$ 的距离上有 $G(x,y)\asymp g_{1\vee|x-y|}$，这里 $G=C(x-y)$，因为点积在正场中的增量至多 $w^2$。中性二荷二点至多 $C b_{1\vee|x-y|}^2$，用[内区界 (1)](interior.md)，至多放宽固定倍率及磁化阈值。

在双荷中心 $x$ 到两枚普通伙伴的距离分别为 $l\le r$ 时，距离下截到一，有
$$
   C(2x-u-v)\lesssim b_l g_r,\qquad
   C(2x-u-\star)\lesssim w b_l,\qquad
   C(x-\star)\le w .                                                \tag{2}
$$
首项由[无场近腿](../../large-charge/onefar.md#结论)及实际配偶分类。只一条直配时用[六个半空间 (1)](face.md)的单腿上界乘另一腿的磁化，至多 $C w^2 b_l$，无直配时付同点二荷乘 $w^2$，至多 $C w^4 b_l/g_l$。第二项用 $l=1\vee|x-u|_\infty$，即所引单腿上界。

## 各自宽度的辅助偶极

沿用[最近距离的行和递推](../row.md#不同长度的辅助偶极)。对各个 $d_i\ge 8/\delta$ 的二荷，以充分小的固定 $\delta>0$ 放置辅助点 $x'_i=x_i+h_i e_1$，$h_i=\lfloor\delta d_i\rfloor$。短二荷拆为普通腿。记
$$
      A_i=g_{h_i},\quad B_i=b_{h_i},\qquad
      E_i(I)=
        \begin{cases}
           B_i/\sqrt{A_i},&i\in I,\\
           \sqrt{A_i},& i\notin I .
        \end{cases}
$$
无辅助的普通腿取权 $E_j=a_{d_j}$，场腿取 $E_\star=w/a_s$。对有辅助的中心任取 $u_i,v_i$ 为 $x_i,x'_i$ 的一种排列，取
$$
    Q_I=\sum_{i\in I}(u_i-v_i),\qquad
    L^I(p,q)=C(Q_I+p-q)/C(Q_I).
$$
若 $p,q$ 位于不同中心 $i,j$，且属于 $I$ 的位置须用同号端，即 $p=u_i$ 或 $q=v_j$，则
$$
            L^I(p,q)\le C_n E_i(I)E_j(I).                           \tag{3}
$$
这里含一枚 $\star$ 时同样适用。

先看 $I\subset\{i,j\}$，普通、场端不入 $I$。当两组有辅助时记 $t=|x_i-x_j|_\infty$。此时 (3) 还带一因子 $C\delta^\lambda$，$\lambda>0$ 与 $n$ 无关。空背景用 $g_t/\sqrt{A_i A_j}\le C\delta^\lambda$。一枚偶极用 (2)，仍带同一因子。两枚偶极时，用[六点交换 (7)](../../large-charge/pointmirror.md#两个方向的六点交换)及普通 Wick，
$$
 C(2u_i-v_i-2v_j+u_j)
     \lesssim b_t^2\left(g_t+\frac{A_i A_j}{g_t}\right)+B_i B_j g_t .
$$
右边除以 $B_i B_j\sqrt{A_i A_j}$ 后，第一项与末项的 $g_t$ 已给所需的小因子，中间一项用
$$
 \frac{b_t^2\sqrt{A_i A_j}}{g_t B_i B_j}
       \le C(h_i h_j/t^2)^\lambda .
$$
确实 $D_2>\Delta$，故由[幂次比较](../pole/exponent.md#结论)可取 $0<\lambda<D_2-\Delta$。分母 $C(Q_I)$ 由短偶极内部配对至少为 $A_i A_j/2$，取 $\delta$ 充分小即可。

若另一组为无辅助的普通端，$a_{d_j}$ 支付该端的所需权，因为 $d_j\le t$。若为 $\star$，空背景用 $w$，有辅助的背景用 $C w B_i/A_i$，均被相应的权乘积吸收。普通端互配仍只须 $G(p,q)\lesssim a_{d_i}a_{d_j}$，普通端到场使用 $w$。

对任意辅助集合，其内部偶极两点的积与 $C(Q_I)$ 相差至多固定倍数。这由[短偶极配对](../../large-charge/hardycharge.md#交换及其基本估计)给出，因为跨中心配对比端权乘积小 $C\delta^\lambda$，固定 $n$ 再取充分小 $\delta$。故加入一枚新偶极时 $L^I(u_k,v_k)\ge c A_k$。对 $k\in I\setminus\{i,j\}$，写 $J=I\setminus\{k\}$，有
$$
    |L^I(p,q)-L^J(p,q)|
         \le L^J(p,v_k)L^J(u_k,q)/L^J(u_k,v_k).
$$
两个新辅助端的权乘积恰为 $A_k$。对 $|I|$ 归纳即可得 (3)，固定 $n$ 时不要求分支常数与 $n$ 无关。

## 去掉双荷

每个尚存的双荷付 $B_i$，当地的普通腿付 $\sqrt{A_i}$，外部普通腿和场腿保持上述单位。按[各自单位的去荷](../row.md#按自身单位去掉二荷)，选择一正二荷的中心 $i$，背景取它和全部负二荷中心的短偶极，符号与中心一致。交换对每个可选负终点 $v$ 给
$$
                   C(P)\le\sum_v C(P-x_i+v)L^I(x_i,v) .
$$
所有当地终点的系数和权比照所引文的表用 (3) 消去。若终点在 $\star$，则 $L^I(x_i,\star)\le C_n B_i E_\star/\sqrt{A_i}$，首份少一枚场腿并将该双荷降为普通腿，费用同样消去。全部场腿始终同号，必要时整体共轭，故末步普通 Wick 中不可能有两个场端直接互配。短二荷的拆分只损固定常数。按双荷数归纳即得 (1)。
