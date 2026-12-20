# 首达历史下的零场背景与全阶荷矩

沿用[整带比较](invisibility.md)的三维最近邻铁磁 XY、正场 $h$、$H=(hM)^{-1/3}$、$v=1/(mH)$。吸收过程在第 $t$ 层首达，事件为 $E$，记首达点 $i$ 和这一刻的削弱图参数 $p$。下面研究**去掉全部场**后同一组普通边的荷矩。对有序带号列表 $J$，用该文的 $F_J(p)=\prod_l p_{x_l}z_{x_l}^{\sigma_l}$ 和 $w_u(J)=(k!)^{-1}\prod_l(u_{x_l}/2)$。令
$$
 C_p^a(J)=\langle F_J(p)\rangle_{p,a},
 \qquad Z_p(a)=\text{边强 }\beta p_xp_y\text{、纵场 }p_x a_x\text{ 的配分函数}.
$$
这里上标 $0$ 指真正零场。$C_{\mathbf1}^0(J)\ge C_p^0(J)\ge0$ 由 Ginibre 比较成立。

## 结论

取 $\beta=\beta_\chi$。若 $Q=hM\xi^3$ 一致有界、$v$ 充分大，令 $b=\lfloor H v^{3/5}\rfloor$。对固定 $A>0$，取任意探针 $0\le u\le h$，支撑在 $|x_1-t|\le b$，满足 $M\sum_x u_x\le A$。则
$$
 \boxed{\quad
 \limsup_{t\to\infty}\limsup_{\Lambda\uparrow\mathbb Z^3}
 \mathbb E\left[\sup_u\sum_J w_u(J)
     (C_{\mathbf1}^0(J)-C_p^0(J))\ \middle|\ E\right]
      \le C_A v^{-2/5}.
 \quad}                                                               \tag{1}
$$
特别地，在任意 $D\subset\{|x_1-t|\le b\}$、$|D|\le AH^3$ 上同时有
$$
 h^2\sum_{x,y\in D}\big(G_{\mathbf1}(x,y)-p_xp_y G_p(x,y)\big)
$$
的上确界的同一条件均值至多为 $C_A'v^{-2/5}$，其中两个点积都在有限盒零场下读取。取 $u=h\mathbf1_D$，只保留二阶异号项，便得此式。与[稀疏探针](patchprobe.md)合用，在刚度发散的假设下，根的归一化零场响应要趋零，同时整个零场背景的所有固定尺度荷矩都须保留下来。

## 撤掉整个层带的配分损失

先固定任意 $b\ge1$。在有限自由盒上，$S=\{|x_1-t|\le2b\}$，置 $a=h\mathbf1_{S^c}$，定义
$$
 L(p)=\log\frac{Z_{\mathbf1}(h)}{Z_{\mathbf1}(a)}
        -\log\frac{Z_p(h)}{Z_p(a)}\ge0.
$$
它随径向参数降低而增加。令 $Z$ 为路径终点，$p^*$ 为终止标记后的径向参数。由[有标记路径的密度](clock.md)，
$$
 \mathbb E_h\,[\mathbf1_{Z\notin S}e^{L(p^*)}]
    =m_{\mathbf1,a}(0)/m_{\mathbf1,h}(0)\le1.
$$
可以先给 $S$ 留正场再取极限，固定有限图上配分比一致有界，若 $a$ 全为零则两边均零。于是
$$
 \mathbb E_h\,[\mathbf1_{Z\notin S}(e^{L(p^*)}-1)]\le\Pr_h(Z\in S).
$$
在 $E$ 上记 $\epsilon$ 为首达时的条件终点概率 $\Pr_h(Z\in S\mid\mathcal F_\tau)$。用 $p^*\le p$ 后在首达处条件化，得
$$
 \mathbb E_h[\mathbf1_E(1-\epsilon)(e^{L(p)}-1)]\le\Pr_h(Z\in S).
$$
因 $\mathbb E_h[\mathbf1_E\epsilon]\le\Pr_h(Z\in S)$，在 $\epsilon\le1/2$ 及其补集上分开即得
$$
 \boxed{\quad \mathbb E_h[1-e^{-L(p)}\mid E]
       \le4\Pr_h(Z\in S)/\Pr_h(E).\quad}                              \tag{2}
$$
此处去掉全部横向位置的场，没有面积因子。权重 $\mathbf1_{Z\notin S}$ 不可在第一步省略。

## 从撤场图回到零场

令 $R_p^a(u)=Z_p(a+u)/Z_p(a)$，故 $R_p^a(u)=\sum_J w_u(J)C_p^a(J)$。因 $a\le a+u\le h$，由 Ginibre 对磁化的比较，
$$
 0\le\log(R_{\mathbf1}^a(u)/R_p^a(u))\le L(p),\qquad R_{\mathbf1}^a(u)\le e^A.
$$
后式用上场 $h$ 的全格磁化。因此带背景场 $a$ 的全列表差至多为 $e^A(1-e^{-L(p)})$。每个列表的差均非负。

现在只对总荷为零的列表，另有
$$
 0\le C_p^a(J)-C_p^0(J)\le
 \sum_{l:\sigma_l=+1}\sum_{j:\sigma_j=-1}
       m_{p,a}(x_l)m_{p,a}(x_j) C_p^a(J\setminus\{l,j\}).              \tag{3}
$$
为证，用[实场单腿抽取 (4)](fieldpair.md)的实内积配对展开。若全部标记腿配往其它标记，固定配对并逐条抽出这些链，余图的配分比为 $Z_{p'}(a)/Z_p(a)$，$p'\le p$。此比至多为 $Z_{p'}(0)/Z_p(0)$，由沿场插值的磁化比较得到。链上及标记上的其余因子不涉及场。故这部分至多是零场的矩。否则，因总荷为零且标记间只能异号收缩，必同时有一条正腿和一条负腿接至场。对这两条腿作并集上界。先抽正腿的链，再在余图中抽负腿的链，最后读其余标记。每步的余图磁化或余图荷矩均至多为原图读数，额外的径向参数至多一，给出 (3)。同点腿仍按标号计数。

在 $u$ 支撑上有 $m_{p,a}(x)\le F_b(h)$，即未削弱全格只保留半径 $b$ 盒外场时的中心磁化。对总荷为零的列表以 $w_u$ 加权求和，(3) 的右侧至多为
$$
 \tfrac14\left( F_b(h)\sum_x u_x\right)^2 R_p^a(u)
          \le\tfrac14 A^2e^A (F_b(h)/M)^2.
$$
这是因为选择有序的两腿抵消了阶乘的两个因子。其余列表放大到所有荷。总荷非零的列表在零场读数均为零。因此先把 $C_{\mathbf1}^0$ 放大到 $C_{\mathbf1}^a$，再用上面的两项差，给出逐记录界
$$
 \sup_u\sum_J w_u(J)(C_{\mathbf1}^0(J)-C_p^0(J))
 \le e^A[1-e^{-L(p)}+\tfrac14 A^2(F_b(h)/M)^2].
$$

固定 $h,b$ 送自由盒穷竭，再送 $t\to\infty$。由[远层尾比](detector.md)，(2) 右侧的上极限至多为 $4[e^{2mb}-e^{-m(2b+1)}]$。因此在 $m(b+1)\le1$ 时，(1) 的左侧无条件至多为
$$
                C_A[m(b+1)+(F_b(h)/M)^2].
$$
这些有限图比较适用于任意正逆温度。最后在临界点用 $Q$ 有界和[撤场估计](localprobe.md)中的红外比较得到 $F_b(h)/M\le C(H/b)^{1/3}$，代入选定的 $b$ 即得 (1)。上述结果没有给出单个首达点在这一近乎未变的背景中的归一化局部磁化率下界。
