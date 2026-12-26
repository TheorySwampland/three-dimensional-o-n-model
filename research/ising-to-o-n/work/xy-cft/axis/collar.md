# 用有号源极大图的整行势控制得到逐点三半下界

**研究推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，$G$ 为全格点积二点，$g(n)=G(ne_1)$，$Q_r=[-r,r]^3\cap\mathbb Z^3$，$X_r=\sum_{Q_r}G$。本页给出
$$
 \boxed{\qquad
       G(x)\gtrsim
           (1+|x|_\infty)^{-3/2}
           \big(1+\log(2+|x|_\infty)\big)^{-9/2} .
 \qquad}                                                          \tag{1}
$$
不要求真二荷盒和次幂增长。与[普通盒和的严格超三半下界](../growth.md)不同，这里直接控制每个分离点，但指数还有对数损失。

## 不关闭外腿的极大图

设 $w,h$ 非负有限支撑，$\varepsilon>0$。有有限点集 $D$、其上平方半径 $0<q_i\le1$ 及铁磁耦合 $0\le J_{ij}\le\beta_\chi$，只取格边。令 $p_i=\sqrt{q_i}$，$B$ 是耦合 $p_i J_{ij}p_j$ 的单位圆二点，$F(i,j)=p_i p_j B(i,j)$，均在 $D$ 外延零。可使
$$
 \begin{aligned}
  G(w,w)-F(w,w)+\sum_{i\in D}h_i G(i,h)
                  &\le 2G(w,h)+\varepsilon ,\\
    \sum_j B(i,j)p_j h_j&\le\sum_j B(i,j)p_j w_j\quad(i\in D).
 \end{aligned}                                                      \tag{2}
$$

先取自由盒使 $w-h$ 的有号二点与全格相差至多 $\varepsilon$，然后按[有号源的极大图](../kelvin/bond.md#紧集上的两个极值)在 $q,J$ 中取极值，始终保留全部有号外腿。每个有效分量上 $F(i,w-h)$ 严格同号。保留所有正分量的并 $D$ 和所取耦合，负分量的并记为 $E$。正分量的有号二点之和至多为 $F(w,w)$，负分量部分至多为 $G^E(h,h)$。由 $G(h,h)-G^E(h,h)\ge\sum_{i\in D}h_iG(i,h)$ 得首行。正分量上的符号除去 $p_i$ 就是第二行。保留该极大图很重要，直接把 $D$ 内全部边恢复到原强度时不再有第二行。

## 同一厚环内的所有试验

固定充分大的整数 $R$。令
$$
 b=g(R),\qquad r=128R,\qquad k=\lceil10\log R\rceil,\qquad
 A=\{z:2r\le |z|_\infty\le(8k+10)r\}.
$$
选一枚 $v$ 在 $Q_{(8k+20)r}$ 以外且充分远，使 $G(v-z)\le2G(v)$ 在 $A$ 上成立，由[固定平移比](../../large-charge/densityfree.md#任意方向的单端与双端)可取。令
$$
                 w=\delta_0+\frac b{G(v)}\delta_v .
$$
于是 $\sup_{z\in A}G(z,w)\le3b$。取规则网 $(r/4)\mathbb Z^3$ 中 $4r\le|c|_\infty\le(8k+6)r$ 的全部中心，数目 $O(k^3)$。每个 $c+Q_r$ 取六个格点边面。对于每个面 $P$ 取
$$
 S=\{z\in c+Q_r:d\le\operatorname{dist}(z,P)<2d\},
       \quad d=1,2,4,\ldots,\ d\le r/16.
$$
另取面本身为一板，此板计算体积时用 $d=1$。这些板总数 $n\lesssim k^4$，每个 $S+Q_d$ 都在 $A$ 中。

令 $U_C$ 为有限非空集合 $C$ 上的均匀概率。取固定的充分小常数 $a>0$，置
$$
       h=\frac a2 U_A+\frac a{4n}\sum_S(U_S+U_{S+Q_d}) .
$$
在 (2) 取 $\varepsilon=ab$。右边至多 $7ab$。第一项至少为 $2b[1-F(0,v)/G(v)]$，故
$$
        0,v\in D,\qquad B(0,v)\ge F(0,v)\ge G(v)/2 .               \tag{3}
$$
又因 $G(z,U_{S+Q_d})\ge X_d/|S+Q_d|$ 对 $z\in S$，同一首行给出
$$
         \frac{|D\cap S|}{|S|}
          \lesssim n^2 b\,\frac{r^2d}{X_d} .                       \tag{4}
$$
隐常数可依赖已经固定的 $a$。这些式子允许负源的不同板重叠。

还有对每个试验盒及 $x\in c+Q_{r/4}$ 都成立的整行上界
$$
          \sum_{z\in c+Q_r} B(x,z)\lesssim k^3 r^3 b .              \tag{5}
$$
只须考虑 $x\in D$。由 (2) 第二行和 $G(x,w)\le3b$ 得
$\sum_{z\in A}p_z B(x,z)\lesssim |A| b$，图外取 $p=0$。若 $x\ne z$，在普通桥的末边切开，用 Ginibre 去掉已走部分的削弱，有
$$
           B(x,z)\le C \sum_{u\sim z}p_u B(x,u).
$$
末边的 $p_z$ 用一上界。所有涉及的 $u$ 都在 $A$ 内，对角项一由 $g(R)\gtrsim R^{-2}$ 吸收。这就证明了 (5)。

## 每次通过一个盒

固定上述一个中心 $c$，取 $x\in c+Q_{r/4}$，并令
$$
                      L=\max_{y\in c+Q_r}B(y,v).
$$
则
$$
                B(x,v)\ \le\ C k^9 r^3 b^2 L .                    \tag{6}
$$
只须 $x\in D$。用[浅层切路](../../large-charge/foldcharge.md#浅层用差分)对 $B$ 图的 $x\to v$ 普通桥做六面首停。每面两份独立的原格折叠参数，取覆盖 $D$ 的任意充分大辅助反射盒，逐一穷竭。固定致停面，若致停于 $z$，则 $z\in D$。在 $z$ 的入步切开，后段只放大至 **$B(z,v)$**。前段保留同面另一份参数，再放大到折叠后的原图。故 $z$ 在浅层板 $S$ 时，深度 $j\in[d,2d)$，该点的总费用至多
$$
                         C L\,g(2d)\, b\,d/r .
$$
确实，尾端与起点到致停面的法距分别为 $O(d)$ 和至少 $3r/4$，原图镜像差由轴向凸性给 $C(d/r)g(\lfloor r/8\rfloor)$。致停份付失败均值 $g(2j)$。面上用 $d=1$ 并把 $g(2d)$ 换成一。辅助盒先固定其余参数再送极限，只有有限多个位置。这里不要求 $B$ 自身对称。

由 (4) 和 $d^3g(2d)\lesssim X_d$，每板总费用至多
$$
       C L\,g(2d)\, b\,\frac d r\cdot r^2 d
                   \cdot n^2 b\,\frac{r^2d}{X_d}
             \ \lesssim\ L n^2 r^3 b^2 .
$$
面上相同。当前盒只有 $O(k)$ 块板。对深度至少 $r/16$ 的其它点，丢掉全部生存条件，独立致停份付该点参数小于一的概率上界 $2g(2j)\le2b$。由[普通桥一访](../../switch/visit/ordinary.md)及[同汇次乘](../../switch/visit/bridge.md#软二矩)，所有深点的合计费用至多
$$
      C b\sum_{z\in c+Q_r} H^B_{xv}(z)
                \le C b L\sum_{z\in c+Q_r} B(x,z)
                \lesssim L k^3 r^3 b^2 .
$$
$H^B$ 取 $B$ 所在图的真二荷三点。深层可含起点，按访问而非入步计。合并即证 (6)。

## 沿同一张图反复使用

若 $C k^9 r^3 b^2<1/2$，其中 $C$ 取 (6) 的常数，则对每个 $|x|_\infty=(4k+5)r$，有
$$
                     B(x,v)\le 2^{-k}\,2 G(v).
$$
事实上只要 $5r\le|x|_\infty\le(8k+5)r$，就能在指定网内选取 $|x-c|_\infty\le r/4$。每次选取达到最大值的下一点，移动至多 $2r$，连续 $k$ 次均可作 (6) 的试验，末项用 $B(y,v)\le G(v-y)$。不必在选点以前固定极大分区以外的附加资料。

对从 $0$ 到 $v$ 的 $B$ 图普通桥，在上述中间壳作一次访问并界，得
$$
       B(0,v)\le\sum_{|x|_\infty=(4k+5)r}B(0,x)B(x,v)
                    \lesssim (kr)^2 2^{-k}G(v)=o(G(v)),
$$
与 (3) 矛盾。因此 $k^9 r^3 b^2\gtrsim1$。再由 $G(x)\ge g(|x|_1)$ 得 (1)。
