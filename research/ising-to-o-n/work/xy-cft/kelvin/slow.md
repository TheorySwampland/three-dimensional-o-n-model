# 近处的四点差迫使正比例慢弦

**研究推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$。用[折线长度](../separated/length.md)的二进母半径 $R$、$Q_{DR}$ 内的 $x=-R e_1,y=R e_1$、内部盒 $B=Q_{\lfloor R/4\rfloor}$。仍以 $G$ 表全格二点，
$$
  g_s=G(0,s e_1),\qquad X_s=\sum_{Q_s}G(0,v),\qquad
  A_s=X_s/s,\qquad a_s=X_s/s^3.
$$
母半径满足 $g_{2R}\ge c_0 a_R$，$D$ 取充分大的固定数。$\gamma$ 取[过标记的开迹](palm.md) $M_{xy}$ 除以有限盒二点后的概率。$E$ 表示对此桥取期望。欧氏范数用于弦长，其余距离可用最大范数。

## 局部条件

取 $1\ll r\le R/32$，设在二进半径上
$$
              A_s\le C_0 A_r\qquad(r\le s\le R).                    \tag{1}
$$
向上补到相邻二进半径只改变固定常数。设有不少于 $c_1 R^3$ 个 $u\in B$，在下列壳中满足
$$
 \begin{gathered}
      V_u=\{z:r/2\le |z-u|_\infty\le 3r\},\\
 \sum_{\substack{z,w\in V_u\\z\ne w}}
       \big[ |T_{x,+}T_{y,+}-T_{x,-}T_{y,-}|-H_x H_y\big]_+
                        \ \ge\ c_1 a_R^2 X_r^2 .                    \tag{2}
 \end{gathered}
$$
此处 $T,H$ 取[两处份额 (3)](palm.md#两处份额)的有限盒读数，以 $u$ 为双臂根。任给 $c_0,c_1,C_0,D$，只须对充分小的一个固定 $\epsilon>0$ 另有
$$
                  X_{\lceil\epsilon r\rceil}\le c_2 X_r,            \tag{3}
$$
其中 $c_2>0$ 也可由前四个常数确定。则存在固定 $H<\infty,d,c>0$，在 $\sigma=\pm1$ 中至少一个方向有
$$
 \boxed{\quad E\sum_{i:\,\gamma_i\in B}
      \sum_{d X_r\le t\le X_r}
         \mathbf1_{\{|\gamma_{i+\sigma t}-\gamma_i|\le H r\}}
                        \ \ge\ c X_R X_r.\quad}                     \tag{4}
$$
式 (3) 中可以先确定 $c_2$，再取充分小的 $\epsilon$。无需更早的增长历史。

## 标记后的实际访问

令 $N=X_r^{-1}\sum_{z\in V_u} L_z$，在 $\mu_u$ 上先不归一。由 (2) 和双臂下界有 $\mu_u(N^2)\ge c_1 a_R^2/4$。用 $Q$ 表 $N^2$ 中 $|z-w|_\infty\le\epsilon r$ 的项和。由[双臂上界 (4)](palm.md#两处份额)，
$$
       \mu_u(Q)\ \lesssim\ a_R^2
             \left(\frac{X_{\lceil\epsilon r\rceil}}{X_r}
                         +\epsilon^3\right).
$$
事实上 $A\lesssim a_R,\ h\lesssim a_r$ 可用于该界，依[坐标压缩](../../infrared/scale.md)及增边。在对角上由[两臂命中比较](palm.md#两枚起点都可以移动)有
$\mu_u(L_z^2)\le\mu_u(L_z)\lesssim a_R^2 a_r$。

因此取 (3) 的常数和 $\epsilon$ 充分小，在 $Q\le N^2/12$ 上仍有 $\gtrsim a_R^2$ 的二阶质量。这里 $N^4$ 展开中，四点互距都大于 $\epsilon r$ 的项至少占一半。对这四个点有
$$
              \mu_u(L_{z_1}\cdots L_{z_4})
                              \lesssim_\epsilon a_R^2 a_r^4.       \tag{5}
$$
具体地，按标记所在臂和次序分组，沿每一臂反转第一、二标记之间及第三、四标记之间的 $\alpha$ 方向。若两个臂上的标记数都为奇数，另把各自最后一个标记到远端的段反向。按原次序和标签可逐段恢复。若都是偶数，物理荷变为 $u-x+P,u-y+P$，$P$ 有两正两负标记。若都是奇数，物理荷为 $u+y+P,u+x+P$，$P$ 有一正三负标记。这两类中每份矩的 Wick 上界均只需要一条远腿及两条短腿。所有短腿长度至少 $\epsilon r$，故得 (5)。各点用一枚自环标记，留在开迹上的质量按单纯形份额计，无重数因子。

对 (5) 求和，在 $Q\le N^2/12$ 上四阶质量为 $O_\epsilon(a_R^2)$。又 $\mu_u(1)\lesssim a_R^2$，Cauchy 给固定 $\kappa>0$ 下
$$
                         \mu_u(N\ge\kappa)\gtrsim a_R^2 .
$$
由[切换的标记公式 (2)](palm.md#从单条开迹切到双臂)转回单条开迹。$L_u$ 不超过实际到达次数，每个 $L_z$ 也不超过出现次数。除以有限盒二点并对 (2) 所用的 $u$ 求和，得到
$$
   E\#\{i:\gamma_i\in B,\quad
          \#\{j:\gamma_j\in V_{\gamma_i}\}\ge \kappa X_r\}
                       \gtrsim X_R .                               \tag{6}
$$
这里可以只计真步数区间。没有在多个原位置同时使用同一对重新抽取的外臂。

## 将壳访问拉到近时

按 (6) 中的壳访问时刻分在 $i$ 的前后两侧。选择一侧，使得在期望至少 $c_3 X_R$ 个 $i$ 上，该侧不少于 $\kappa X_r/2$ 次。设为未来，过去则反读。令 $m=\lfloor X_r\rfloor$。若前 $m$ 步内已有 $\kappa X_r/4$ 次，那么已有足量长度不超过 $6r$ 的弦。否则在 $i+m$ 以后仍有 $\kappa X_r/4$ 次。后一种情况下，每个 $1\le t\le m$ 使 $|\gamma_{i+t}-\gamma_i|_\infty>K r$，都给至少 $\kappa X_r/4$ 个不同的有序三时刻
$$
         i<i+t<j,\qquad \gamma_i=u,\quad\gamma_{i+t}=z,
                       \qquad\gamma_j=w\in V_u .
$$
取 $K>10$。对此类三时刻用[三处切口 (5)](../separated/length.md#暂停与三处有序访问)，其期望总数至多为
$$
 C X_R r^3 \sum_{\substack{s\ {\rm 二进}\\ K r/2\le s\le C_D R}}
             s^3 a_s^2
             \ \le\ C' X_R X_r^2/K .                               \tag{7}
$$
三处切口的证明允许中间点 $z$ 超出内盒，甚至与外端相同。确实反转后两份荷为 $x-u+z-w,y-u+z-w$，远端只能同 $u,w$ 配对，$z$ 至这两点的距离都与 $s$ 可比，故仍可用 $C a_R a_s^2$ 计每组三点。切口有重合标签时只付固定阶的局部重数矩。末步用 $s^3 a_s^2=A_s^2/s$ 和 (1)，超过 $R$ 的有限倍另用盒平均比较。

除回 $\kappa X_r/4$，再取 $K$ 充分大，就有 (4) 中 $1\le t\le m$ 的结论。由[一次指定到达的重数界](../separated/pace.md#只读稀疏的时间比例)，$E\#\{i:\gamma_i\in B\}\lesssim X_R$。因此还可去掉 $t<dX_r$，取 $H=2K$ 即可。

## 平方倒数的高斯子列

若沿二进 $R\to\infty$，按 $a_R$ 定标的全格二点为无接触的 $c|z|^{-2}$ 极限，四点为它的复 Wick 配对和，则对每个固定大整数 $k$ 与所有 $j_0\le j\le k$，在
$$
                           r=2^{-j}R
$$
上有 (1)–(3)，其中 $D,j_0$ 及所有正下界均独立于 $k$。这里先固定 $k$ 再令 $R$ 充分大。尤其有
$$
 \boxed{\qquad
       \liminf_{R\to\infty} R^{-1} L_R(X_{2^{-k}R})
                       \ \ge\ c' k
                  \qquad(k\ \text{充分大}).\qquad}                  \tag{8}
$$
$L_R$ 是[几何步长的折线长度](../separated/length.md)。这一条件结论只给下界，尚须排除快弦产生同阶或更大代价。

由盒和的极限 $X_{\lfloor tR\rfloor}/X_R\to t$ 得 (1)、(3)，$g_{2R}\gtrsim a_R$ 由[分离核收敛](../../ward/flux/chart.md)。为证 (2)，取 $z,w$ 在 $u+r e_2,u+2r e_2$ 的小比例盒，相对半径 $\gamma_*$。先看全格，令 $b_r=c a_R(R/r)^2$。依次取 $R\to\infty$、$j\to\infty$、$\gamma_*\to0$，将 $T_{i,+},T_{i,-},H_i$ 分别除以 $G(u,i)b_r$，由四点 Wick 配对和得到
$$
                           5/4,\qquad 2,\qquad 5/4 .
$$
收敛对 $u\in B,\ i=x,y$ 一致。因 $4-2(5/4)^2>0$，小盒内 (2) 的每项至少为 $c_4 a_R^2 a_r^2$。具体地先定 $\gamma_*$ 充分小，再固定 $j_0$，最后在有限的 $j_0\le j\le k$ 上取 $R$ 充分大。

换到 $Q_{DR}$ 的自由边界，每个四点读数的减少至多为 $C D^{-1}a_R a_r$。为此把四点的两条普通开迹按正负标签相配，只保留两条均留盒的步列。其[配分比](../../large-charge/twotrail.md#一条和两条开迹的权)在删去盒外以后不减。损失的项先读出碰到侧面的那一条普通开迹，再用原图二点上盖另一条，见[分组删段](../axis/pack.md#依次断开指定步列)。前者由[单面反射](../drift/image.md)及[滑动红外](../../infrared/scale.md)至多 $C a_R/D$，后者至多 $C a_r$。这里用的是单份普通开迹，未对两份流重配的开迹假设镜面上界。固定 $D$ 充分大即把 (2) 传给有限盒。

最后在[慢弦的逐档亏损](../separated/pace.md)中取 $l=2^{-k}R$，其 $A$ 与 $A_R$ 一致可比。几何步数 $2^{k-j}X_l$ 与 $X_r$ 的比趋于一，空间单位与 $r$ 可比。故 (4) 给该文的慢弦条件，头尾舍去固定多档后得到 (8)。
