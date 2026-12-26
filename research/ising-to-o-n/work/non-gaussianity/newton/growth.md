# 首交处三荷的四阶矩约束两种上增长指数

**研究推导，待复核。** 三维零场最近邻铁磁单位球面模型，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 先取[周期热力学极限](../../continuity/sphere.md)。以下不需 W、二荷纪录或红外振幅正下界。

## 结论

记 $z=s^1+\mathrm i s^2$，$G(i,j)=\langle z_i\bar z_j\rangle$，$b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle$，$X_R=\sum_{j\in Q_R} G(0,j)$。设
$$
   x=\limsup_{R\to\infty}\log_R X_R,\qquad
   p=\limsup_{R\to\infty}\log_R(R^3 b_R).
$$
则
$$
                 \boxed{\quad 13x\le 27p-6 .\quad}                   \tag{1}
$$
特别若 $x=2$，则 $p\ge32/27$。这还不足以保证 $p>3/2$ 所给的可积二荷纪录。

只在第一处接触使用[同终点两桥的几何](../returnpath/window.md#留下第一条整路)。在共同角图上把接触处三荷和剩下一段的角二点同时保留，先做不同次数的矩比较，再恢复物理图。精确地，令
$$
   A=(X_R/R^3)^{1/2},\qquad B_l=\max_{1\le h\le l}(h/l)^2 b_h .
$$
有
$$
 X_R\lesssim 1+R^3 B_R+
        R^3 B_R^{11/12} A^{-1/6}
            \sum_{\substack{l\le R\\l\ {\rm 二进}}} l^3 B_l^{4/3}.     \tag{2}
$$
这里和下文的常数可依赖固定模型及盒的固定倍数。

## 保留三荷的共同角图

取非负窗 $w$ 支在 $Q_R$，高度至多 $C/(R^3 A)$。在充分大的偶周期图抽第一平面平方振幅 $a$。给定 $a$ 后用含实际半径的零场 XY 图，角期望记为帽号。令 $g_a(k,y)=\widehat{z_k\bar z_y}$，$\mu^a_{w y}$ 是[普通角桥](../continuation/shift/angle.md#一张角图上从首达到平方)的未归一测度。$\mathcal C$ 限制整路留在固定大盒 $D=Q_{C_0 R}$。以下所有角图不等式在体积极限前使用。

选一枚更大的均匀窗 $W\ge w$，高度为 $C/(R^3 A)$，覆盖每个 $k\in D$ 的 $k+Q_R$。记 $k,y\in D$，$d=1\vee|k-y|_\infty$，$B=B_R$，$L=B_{d\wedge R}$。有
$$
 \begin{aligned}
 G(k,W)&\asymp A,\qquad G(W,W)\lesssim1,\\
 \langle z_k^2\bar z_W^2\rangle&\lesssim B,\qquad
 \langle z_k^2\bar z_y\bar z_W\rangle\lesssim A L,\qquad
 \langle z_k^2\bar z_y^2\rangle\lesssim L^2 .
 \end{aligned}                                                       \tag{3}
$$
这是[无内端纪录的两窗和单腿估计 (3)–(4)](../replica/collar.md#不在内尺度要求纪录)取指数二的形式，也见[原三荷估计](../returnpath/window.md#窗的三荷估计)。只有内窗，所用证明不涉及额外的外尺度纪录。$B\le L$ 由轴向单调。固定半径时，这些上界沿热力学上极限使用。

置
$$
       Z=\widehat{z_k^3\bar z_W^2\bar z_y},\qquad g=g_a(k,y).
$$
我们证明
$$
 \mathbb E_a Z\lesssim B L,\qquad
 \mathbb E_a Z^4\lesssim B^3 L^2/A^2,\qquad
 \mathbb E_a g^4\le \langle z_k^2\bar z_y^2\rangle .
                                                                    \tag{4}
$$
第一式按[钉点后的同号源 (2)](../reconnect/pin.md#钉点后的同号源)以 $k$ 作钉点，背景窗为 $W$，另加 $W,y$，故
$$
       G(k,W)\,\mathbb E_a Z\lesssim
       \langle z_k^2\bar z_W^2\rangle
                 \langle z_k^2\bar z_W\bar z_y\rangle .
$$
第三式是[条件双角比较](../reconnect/cluster.md#固定半径的两窗双角比较)，多余的半径因子至多一。

为证第二式，在角图中给 $Z$ 取两份窗位置。对两表的整数荷 $P,Q$ 使用双角比较 $C(P)^2 C(Q)^2\le C(P+Q)C(P-Q)$。开根乘回实际半径后按两份位置求和作 Cauchy，得
$$
      Z^4 \le \widehat{z_k^6\bar z_W^4\bar z_y^2}\,
                    \widehat{|z_k|^6 |z_y|^2 |z_W|^4}.
$$
第二因子至多为 $\widehat{|z_W|^4}$。按 XY 余弦 Ginibre 将两表合入同一角期望，因为 $|z_W|^4$ 内两符号组的排列等权，和荷与差荷给相同的总和。故
$$
    \mathbb E_a Z^4
       \le\langle z_k^6\bar z_W^4\bar z_y^2 |z_W|^4\rangle .
$$
在物理图上从两枚正 $W$ 腿分别与真空作[标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)。若共抽去了 $j$ 枚负 $y$ 腿，$0\le j\le2$，至多付
$$
            C A^j\langle z_k^6\bar z_W^{4+j}\bar z_y^{2-j}\rangle .
$$
在 $k$ 钉点，纯 $m$ 枚 $W$ 的矩由逐次比值不增至多 $C_m B^{m-1} A^{2-m}$，$m\ge2$。从这 $4+j$ 枚 $W$ 开始，每加一枚 $y$ 用同号源比较，保留一枚共同的背景 $W$。由 (3) 的混合矩除以 $G(k,W)$，每次至多付 $C L$，得到
$$
         C A^j L^{2-j} B^{3+j} A^{-2-j}\le C B^3 L^2/A^2.
$$
这证明 (4)。由 Hölder，
$$
       \mathbb E_a[Zg]
          \le(\mathbb E_a Z)^{2/3}(\mathbb E_a Z^4)^{1/12}
                                     (\mathbb E_a g^4)^{1/4}
          \lesssim B^{11/12}A^{-1/6}L^{4/3}.                        \tag{5}
$$

## 逐对取第一次相交

在同一张角图上取两条独立的 $w\to y$ 留盒桥 $P,Q$。按 $Q$ 的顺序取首次遇到 $P$ 整条迹的位置 $k$。到达 $k$ 后直接积分 $Q$ 的剩余部分，质量至多为 $g_a(k,y)$。保留 $Q$ 入 $k$ 的步权，首个 $k$ 停留归入刚积分的部分。$Q$ 此前停留与 $P$ 分离，故可按[异点配分比](../continuation/shift/angle.md#两条独立角桥在首次公共点以前)改成同表扣量的上界。这一步不再读取后段。

当 $k\ne y$，删 $P$ 首次入 $k$ 和 $Q$ 入 $k$ 两步。若两步均在，留下两条从窗到邻点的臂和一条 $k\to y$ 的臂。所有靠 $k$ 的腿取正号，其余腿取负号，保留停留后可放开配对，得到 $Z$ 的两个正腿在邻点的版本，外乘 $g_a(k,y)$。该项的振幅平均仍受 (5) 控制。确实可在这两个点及 $k$ 的半径都至少 $1/2$ 时将标签移回 $k$，按[指定步的删边](../continuation/velocity.md#指定步的删边)只损固定常数。限制半径以前的被积函数是两项非负角矩的乘积，按 Ginibre 随振幅不减，初图振幅律在固定这几颗星以外后给上述条件的概率有正下界。故先作此限制也只损固定常数。移动后再放开，并未把 $g_a(k,y)$ 换成物理二点。

缺一或两次入步时，相应的起点就是 $k$，用 $g_a(k,y)\le1$，按 (3) 每对至多分别付 $Cw_k A L$ 或 $Cw_k^2G(k,y)$。$k=y$ 时保留 $P$ 不切，只在 $Q$ 上删入步，平均后付 $C(B+w_k A)$。所有邻点选择都只有固定多种，给定各臂和这些选择可唯一接回原次序。

把 (5) 及余项在 $k,y\in D$ 上相加，
$$
 \limsup_{\rm vol}\mathbb E_a\sum_{y\in D}\mu^a_{w y}(\mathcal C)^2
   \lesssim 1+R^3 B_R+
        R^3 B_R^{11/12} A^{-1/6}
           \sum_{\substack{l\le R\\l\ {\rm 二进}}}l^3 B_l^{4/3} .     \tag{6}
$$
缺一臂项用 $\sum_l l^3 B_l\lesssim R^3 B_R$，因为 $B_l\le(R/l)^2 B_R$。两臂皆缺项用 $X_{C R}\lesssim X_R$。若 $R$ 非二进，只需把最后一档延长固定倍数。

取 $w=\mathbf1_{Q_R}/(R^3 A)$。只要 $C_0$ 充分大，[留盒和普通盒和的比较](../returnpath/window.md#普通盒和的比较)给左侧至少 $c X_R$，得 (2)。最后 $1\le p\le x$，前者见[角流下界](../twoplane/current.md#结论)。对任意 $\eta>0$，$B_l\lesssim_\eta l^{p-3+\eta}$，故 (2) 末项在 $X_R=R^{x+o(1)}$ 的列上至多为
$$
            C_\eta R^{6+9(p-3+\eta)/4+(3-x)/12+o(1)} .
$$
若 $x>p$，必须有 $x\le6+9(p-3)/4+(3-x)/12$。若 $x=p$，(1) 直接成立。两者合计证明了 (1)。
