# 削弱图中远端和短边的同号代价

**研究推导，待复核。** 取[全方向幂降](cone.md)的三维最近邻零场自由 XY、$\beta_\chi$，保留 $G,H,X_s,a_s,B(s),\rho,\delta$ 的记号。有限自由子图上取任意随机耦合 $0\le L_e\le\beta_\chi$，外部补零，当前图的读数记为 $G^L,H^L$。固定 $|u-t|\ge4s$，置
$$
      W=\max_{|z-t|\le s}\mathbb E G^L_{uz}.
$$
存在 $\nu>0$，与图、耦合律和所取两点无关，使得
$$
 \boxed{\quad
       \sum_{|y-t|\le s}\mathbb E H^L_{ut}(y)
                  \lesssim s^{-\nu} X_s W .
 \quad}                                                              \tag{1}
$$
这里的 $W$ 是取期望后的最大值。特别是即使 $W$ 远小于原格二点，也完整保留一次 $W$ 的代价。

## 在求矩时先取出远腿

对 $2\le l\le s$，设 $E_l=\{y:l/2<|y-t|\le l\}$，取当前图的第一色单链测度 $\mu^L_{ut}$。用[单链换色 (3)–(4)](../../large-charge/orderhit.md#单链的次序恒等式)的 $P_y$。对 $n$ 个互距至少 $r$ 的标记 $y_i\in E_l$，$1\le r\le l/2$，有
$$
      \mathbb E\int\prod_{i=1}^n P_{y_i}\,d\mu^L_{ut}
                          \lesssim_n W B(r)^{n-1}.                 \tag{2}
$$
换色后展开得到至多 $2^{n+2}$ 个整数荷项，两端是普通腿，各标记为 $\pm2$ 荷。对每个中性项，从 $u$ 的指定腿抽走一条普通链。若与位于 $z$ 的异号标签相接，按[单流逐步删除](../../sector/fold.md)及 Ginibre，其贡献至多 $G^L_{uz}$ 乘删掉两标签的当前图读数。确实，走完该链后，未配标签带的点因子至多一，余荷矩是在逐边削弱的图上计算。原图耦合放大只用于余荷矩。

若 $z=t$，余下 $n$ 个完整标记。若 $z=y_i$，余下 $n-1$ 个完整标记及两个普通端。将余荷矩放大到临界全格，再用[逐腿包络 (1)](../../non-gaussianity/twoplane/envelope.md#分离多点)，各完整标记付 $B(r)$，普通端付常数，最后对保留下来的 $G^L_{uz}$ 取期望，即得 (2)。

按[小锥分格](cone.md#原图只付一次远腿损失)，取 $n$ 充分大，$\xi=n(3-\rho)-3>0$。有
$$
  \mathbb E\int\Big(\sum_{E_l}P_y\Big)^n d\mu^L_{ut}
             \lesssim_n W B(l)^{-1}(l^3 B(l))^n .                  \tag{3}
$$
具体地，对边长 $b$ 的半开格子分成边长 $r=b/L_0$ 的子格，$L_0$ 为固定充分大整数。分离 $n$ 元组费用在所有 $b$ 格上相加至多
$$
 C_{n,L_0} W(l/b)^3 b^{3n} B(r)^{n-1}
    \le C_{n,L_0} W B(l)^{-1}(l^3 B(l))^n (b/l)^\xi .
$$
这里用了 $B(r)\le (l/r)^\rho B(l)$。单位格对应的 $n$ 阶矩和至多 $C l^3 W$，由 $B(l)\gtrsim l^{-\rho}$ 也满足右侧。对不分离的样本仍按原来的确定性不等式处理，取 $(54n^2)^n L_0^{-\xi}<1/2$ 向上迭代即可。由总质量至多 $W/2$ 及 Hölder，
$$
   \sum_{y\in E_l}\mathbb E H^L_{ut}(y)
      \lesssim_n W l^3 B(l)^{1-1/n}
      \lesssim W l^{-\delta/2} X_l ,
$$
末步取 $n>2\rho/\delta$，用 $B(l)\lesssim l^{-\delta}a_l$。从 $s$ 起向下反复折半取整。半径不大于 $s^{1/4}$ 的内盒用普通配对，代价至多 $C W X_{\lfloor s^{1/4}\rfloor}\lesssim W s^{1/2}$。因 $X_s\gtrsim s$，其余各壳几何求和得 (1)。

## 隔开远边界的短腿

令 $\alpha\in(0,1)$ 足够小，使[任意两条远腿 (1)](cone.md)的指数可取为 $\alpha$。若 $|p|\le h/2$，则
$$
    G^{Q_h}(0,p)\ge G(p)-C h^{-\alpha}.                              \tag{4}
$$
$Q_h$ 内取原耦合及自由边界。对全格用有限自由盒逼近，保留走在 $Q_h$ 内的普通开迹。删去其余边时，保留步列的权不降，见[步列权 (3)](../../large-charge/twotrail.md#一条和两条开迹的权)及真空配分比单调性。舍弃步列的总权过极限后至多
$$
           \sum_{a\in\partial Q_h} H_{0p}(a)
             \lesssim h^2 h^{-\alpha}g(\lfloor h/2\rfloor)^2
             \lesssim h^{-\alpha}
$$
，由[单流访问](../../switch/visit/ordinary.md)及 $g(j)\lesssim j^{-1}$ 得出；$p=0$ 可直接处理。特别在 $|p|\le h^{\alpha/4}$ 有 $G^{Q_h}(0,p)\ge G(p)/2$，只须 $h$ 充分大。这一步用 $G(p)\gtrsim(1+|p|)^{-2}$。

再取任意有限削弱图 $L$，$|i-y|>2m$，$m>4h$。从 $i$ 到 $y$ 的单链在首次进入 $y+Q_h$ 后离开 $y+Q_m$ 的权至多
$$
         C h^2 m^{-\alpha}\max_{b\in y+\partial Q_h} G^L_{ib}.
                                                                         \tag{5}
$$
更精确可把 $h^2\max G^L_{ib}$ 换成 $\sum_b G^L_{ib}$，故取期望后最大值也可放在期望外。确实，按首次进入点 $b$ 切开，前段权和至多 $C G^L_{ib}$，因在新到达的 $b$ 即刻终止时有一致正的权，见[单点删减 (3)](../../large-charge/deletion.md)。余段是在更弱的图上从 $b$ 到 $y$ 的普通开迹，端点因子至多一。对它用单访式，出盒部分至多
$$
          \sum_{a\in y+\partial Q_m} H_{by}(a)\lesssim m^{-\alpha}.
$$
这里对余图的整项三点用 Ginibre 放大。若在 $b$ 与 $a$ 之间再切一次，分别放大成两个二点，就会失去这个严格幂次。
