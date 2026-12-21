# 受限柱中的端点访问代价

**研究推导，待复核。** 用[受限穿越](seam.md)的 $\Lambda,\Sigma,A,B,a,b,d$。取 W 且没有纯接触子列，故有[格点近腿和区间比较](../clock/dipole.md#格点输入)。$b_j$ 为荷二二点轴值的平方根，单个字母 $b$ 仍是右切口外点。只读中段离散步列 $\sigma$，记 $n_v(\sigma)$ 为它的顶点访问次数，含终点和重复访问。令
$$
    I(\sigma)=
       \sum_{c\in\{a,b\}}\sum_{v\in c+Q_d}
           b_{1\vee|v-c|}\log(1+n_v(\sigma)).
$$
则存在只依赖于模型及固定柱形的常数 $C$，使
$$
 \boxed{\qquad
          \int \exp(-C I)\,d\Sigma\le C/g_r .
       \qquad}                                                     \tag{1}
$$
这里 $\Lambda$ 可在柱与切口测试块外任意削弱，但不超过原临界强度。结论尤其适用于辅助外盒和全格真空。若 $g_r\Sigma(1)$ 无界，则沿它趋于无穷的子列，在按受限柱质量取样的中段上，$I$ 必趋于无穷（依概率）。只需考察中段在两个切口邻域的带权访问，不需考察整个中段。

## 两端的检验路

从 $a$ 向 $A=a+Q_d$ 内的终点求和，使用全格普通桥，另要求整条路留在 $A$ 内。总质量 $V$ 满足
$$
          c X_r\le V\le X_r,\qquad
          \mathbb E_\mathrm{test} n_v\lesssim b_{1\vee |v-a|},       \tag{2}
$$
其中按 $V$ 归一后取期望。$b$ 端同理。

下界只保留与 $a$ 相距不超过 $\epsilon d$ 的终点。由[六面出盒界](../mirror/window.md#穿过窗口与绕开窗口)，每个这样的终点在全格穷竭时因出盒损失至多 $C g_{\lfloor d/2\rfloor}$。用[轴值比较](../../continuity/prediction.md#逐点的尺度比较)取 $\epsilon$ 足够小，这至多为全格二点的一半。故总和至少为 $c X_{\lfloor\epsilon d\rfloor}\gtrsim X_r$，有界小半径用零步路线。固定有限盒内的受限步列和可按[受限柱的极限](slab.md#保留柱外的真空)传递。

对访问数上界，先去掉留在盒内的要求。具有两个不同端点 $a,z$ 且 $v\ne a,z$ 时，在一次访问处切口，或直接把实际时间换回访问次数，得
$$
          \int n_v\,d\mu_{az}
             \lesssim H_{az}(v).
$$
例如在 $v$ 作单次标记后，使用[有源局部重数矩](../../large-charge/finitebridge.md#在最长边断开欧拉路)来支付标记时的局部配对数。$v=a$ 或 $v=z$ 及 $a=z$ 时也可以保留所有标号，用相同的时间切口。具体地，给定一份带源流和配对，点上 $D$ 对半边与空位的均匀单纯形给出 $\mathbb E[T_v\mid\text{配对}]=n_v/(D+1)$。把这个标记切开并反转后段得到 $2v-a-z$ 的带标签质量的一半，局部配对数变为 $D+1$，恢复 $n_v$ 至多再乘输出图上这一点的局部配对数。有限荷下它的均值有一致上界，同址情形同样成立。

令 $l=1\vee|v-a|$。当 $|z-v|\ge l$ 时近腿上界为 $C b_l g_{|z-v|}$，对 $z$ 求和至多 $C b_l X_r$。当 $1\le|z-v|<l$ 时用 $C b_{|z-v|}g_l$，利用 $b_j\lesssim(l/j)^\rho b_l$ 的某个 $\rho<3$ 得总和至多 $C l^3 b_l g_l\lesssim b_l X_r$。$v=a$ 时三点为 $G(a-z)$，$z=v$ 时为 $G(a-v)$，后者由 $l^3b_l\gtrsim1$ 吸收。故按 $V$ 归一后得 (2)。

## 对中段保留访问次数

固定中段及其全部时间。对左侧检验路 $\eta$，把原图改为中段后 $\Lambda^\sigma$，并在其一枚终点乘半径因子。按[实际时间密度](../../os/vector/suffix.md#时间密度)，在相对时间变量上每次访问至少保留一个 $p_v^2$ 的权重。确切地说，边强和外端因子恰给 $\prod_v p_v^{2 n_v(\eta)}$，其余真空配分比因为减边只增。这里 $p_a=1$，测试块内原始边强不变，故还可先把无削弱时的步列权从 $\Lambda$ 降到全格权。于是
$$
  \ell_-(\sigma)\ge
       \frac{V}{X_r}\mathbb E_\mathrm{test}
                   \prod_{v\in A}p_v^{2 n_v(\eta)}
       \ge c\exp\left(-C\sum_{v\in A}
                      b_{1\vee |v-a|}(-\log p_v^2)\right).
$$
最后一步用 Jensen 和 (2)。对右侧同理。

固定中段步列，不固定其时间。由单纯形体积及配分比，若 $n_v(\sigma)=m>0$，给定其余点的剩余时间后，$q=p_v^2$ 的密度正比于
$$
                        (1-q)^{m-1} Z_\Lambda(p),\qquad 0<q<1 .
$$
最后因子随 $q$ 不减，所以 $-\log q$ 的条件均值至多是基准 Beta 律下的均值 $\sum_{j=1}^m 1/j\lesssim\log(1+m)$。若 $m=0$ 就取 $q=1$。对乘积 $\ell_-\ell_+$ 的下界再作一次 Jensen，把各次 $\log p_v^2$ 积掉，得到
$$
        \mathbb E_\Sigma[\ell_-\ell_+\mid\sigma\text{ 的步列}]
                              \ge c\,e^{-C I(\sigma)} .
$$
代入[加权穿越上界 (1)](seam.md)即得 (1)。这给出了发散的必要条件，尚未建立 $I$ 在受限穿越下的紧性。
