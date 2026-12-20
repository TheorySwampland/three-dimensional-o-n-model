# 两条普通单端链实际反复相遇的二点判据

**研究稿，待复核。** 三维最近邻零场铁磁 XY，固定自由态的磁化率发散阈值 $\beta_\chi$。下文用最大范数。写 $Q_R=\{|x|\le R\}$，$z_x=e^{\mathrm i\theta_x}$，点名在荷表中表示一枚单位荷，
$$
 \begin{gathered}
 C(U)=\langle z^U\rangle,\quad G(x)=C(x-0),\quad K(x)=C(2x-2\cdot0),
 \quad H_{ab}(x)=C(2x-a-b),\\
 g(t)=G(te_1),\quad k(t)=K(te_1),\quad
 \mathcal B_R=\sum_{Q_R}G^2,\quad \mathcal K_R=\sum_{Q_R}K .
 \end{gathered}
$$
从原点独立抽两条[普通单端链](ordinarytail.md) $\gamma,\gamma'$，各在一份有向物理流中对所有入出半边连同外腿逐点均匀配对。先取固定两端 $0,b$ 的自由盒穷竭，再送 $|b|\to\infty$，最后放大观测区。记
$$
 P(x)=\Pr(x\in\gamma),\qquad q(x,y)=\Pr(x,y\in\gamma),\qquad
 N_R=|\gamma\cap\gamma'\cap Q_R|.
$$
保留原配对，只数不同点。

## 结论

无条件有
$$
 \boxed{\qquad \mathbb E N_R^2\lesssim \mathcal B_R\mathcal K_R .\qquad}       \tag{1}
$$
将不同壳分开估计，得到
$$
 \boxed{\quad \sum_{x\in\mathbb Z^3}\frac{K(x)}{\mathcal B_{1+|x|}}=\infty
 \quad\Longrightarrow\quad |\gamma\cap\gamma'|=\infty
                              \quad\text{几乎必然} .\quad}                    \tag{2}
$$
左边可进一步换成只含普通二点的条件
$$
                  \sum_{i\ge1}\frac{i}{\mathcal B_{2^i}^2}=\infty .            \tag{3}
$$
例如 $\mathcal B_R\lesssim \log R\sqrt{\log\log R}$ 对所有充分大的 $R$ 成立即足够。无需四点 Wick 假设。此前[条件均值发散](ordinarytail.md)无条件成立，单靠它不能推出 (2) 右端。

## 切路和反转的两种二访界

先有
$$
               q(x,y)\le C(G(x)+G(y))P(x-y).                                  \tag{4}
$$
对两个不同非零点，按首访次序分成两项。先到 $x$ 时，在进入 $x$ 的边 $u\to x$ 应用[反读切路 (4)](stopcluster.md)，前段权取一，后段要求访问 $y$。在有限自由盒的概率律中，上界为
$$
     \frac{\beta_\chi}2\sum_{u\sim x}
       G^{\rm box}(0,u)\,H^{\rm box}_{xb}(y)/G^{\rm box}(0,b).
$$
这里用[单访恒等式](twotrail.md#单点次数与访问概率)。左边可先读固定步数，过两重极限后再增加步数。右边由[固定平移比和普通单端律](densityfree.md)给 $H_{xb}(y)/G(b)\to P(y-x)$。又 $G(u)\le C G(x)$，按[三角乘积界](schurweak.md#保留全部同边抵消去掉配分比)，$G(x)\ge G(u)g(1)$。交换两点即得 (4)，重合或含零用 $P(0)=1$ 和 $P\le G$ 直接补上。于是
$$
 \mathbb E N_R^2=\sum_{x,y\in Q_R}q(x,y)^2
          \lesssim\mathcal B_R\sum_{Q_{2R}}P^2
          \lesssim\mathcal B_R\mathcal K_R .
$$
末步用[单端与荷二比较 (1)](kernelvisit.md)和 $k$ 递减给出的 $\mathcal K_{2R}\lesssim\mathcal K_R$。

另有，写 $d=x-y\ne0$，$x,y$ 都非零，则
$$
 \begin{split}
 q(x,y)\lesssim{}& K(d)+
  \frac{K(d)+P(d)^2}{G(d)}(G(x)+G(y))\\
 &+P(d)(P(x)+P(y)).
 \end{split}                                                                  \tag{5}
$$
事实上，先到 $x$ 后到 $y$ 时反转两个首次接合之间的链段，物理荷变为 $0-2x+2y-b$。将底边副本统一编号后逐个求和方向，拆掉这两个接合并各加同号两腿。固定新标签次序可从输出指定开段恢复输入。若切口原有 $m$ 对，输出有 $m+1$ 对，配对权的比为 $m+1$。与[三标记的首访反转 (4)](ordinarytail.md)一样，在输出源下用[有界重数矩](twotrail.md#单点次数与访问概率)支付两处比值乘积，故该次序的概率至多
$$
                  C\, C_{\rm box}(2x-2y+b-0)/G^{\rm box}(0,b).
$$
这里第一个 $C$ 为常数。仍先截断左边的步数。取自由极限，对分子用[六点交换 (7)](pointmirror.md)及四点配对上界，得到
$$
 \limsup_{|b|\to\infty}\frac{C(2x-2y+b-0)}{G(b)}
 \le K(d)\left(1+\frac{G(x)}{G(d)}\right)
                 +\frac{H_{y0}(x)}{G(d)}P(d).
$$
再用[单端三角 (2)](ordinarybubble.md)
$H_{y0}(x)\le P(x)G(d)+P(d)G(x)$，合并两种次序即为 (5)。

## 同时保留两种荷的尺度

记 $r_i=2^i$，固定 $\eta=1/4$，置
$$
 \begin{gathered}
 a_i=r_i^{3/2}g(r_i),\qquad v_i=r_i^{3/2}\sqrt{k(r_i)},\qquad
 B_i=\sum_{h=0}^i a_h^2,\qquad Y_i=\sum_{h=0}^i v_h^2,\\
 L_i=\max_{0\le h\le i}2^{-\eta(i-h)}a_h,\qquad
 V_i=\max_{0\le h\le i}2^{-\eta(i-h)}v_h .
 \end{gathered}
$$
[反射位置比较](pointmirror.md)按最大范数作上界、按一范数作下界，给
$B_i\asymp\mathcal B_{r_i},\ Y_i\asymp\mathcal K_{r_i}$。这两列相邻比有界。(2) 左端等价于 $\sum_i v_i^2/B_i=\infty$，同样按两种范数的壳求和即可。由[平滑荷比 (1)](chargeratio.md)，
$$
                         V_j/L_j\lesssim V_i/L_i\qquad(j\ge i).                \tag{6}
$$
该文的普通最大值用 $A_i=r_i^{-3/2}\sum_{Q_{r_i}}G$。因为 $a_i\lesssim A_i\lesssim\sum_{h\le i}2^{-3(i-h)/2} a_h$，其最大值与 $L_i$ 可比。

有固定 $c_0>0$，令
$$
 \mathcal I=\{i:a_i\ge c_0 L_i,\ v_i\ge c_0 V_i\}.
$$
则对所有非负不增权 $w_i$，
$$
             \sum_i w_i v_i^2\lesssim\sum_{i\in\mathcal I} w_i v_i^2.          \tag{7}
$$
只需考虑有限支撑。先有 $\sum_i w_i V_i^2\le C_\eta\sum_i w_i v_i^2$，故 $v_i< c_0 V_i$ 的指标可舍掉至多四分之一总量。令 $h$ 达到 $L_i$ 的最大值，则 $L_h=a_h$，(6) 给 $v_i\lesssim 2^{-\eta(i-h)} V_h$。故 $i-h>M$ 的指标的贡献至多
$C_\eta 2^{-2\eta M}\sum_i w_i v_i^2$，固定 $M$ 充分大使其至多四分之一。对其余指标，若 $h\ge1$，由 $L_h=a_h$ 得 $g(r_h/2)\le 2^{3/2+\eta}g(r_h)$。轴向对数凸性使 $g(2^M r_h)\gtrsim_M g(r_h)$，$h=0$ 用有限距离正性。故 $a_i\gtrsim_M L_i$，进一步减小 $c_0$ 即得 (7)。

## 不同壳的乘积界

取固定长方体 $D=[1/4,5/16]\times[0,1/32]^2$，令 $E_i=r_iD\cap\mathbb Z^3$，$Z_i=|\gamma\cap\gamma'\cap E_i|$。各 $E_i$ 互不相交。对 $\mathcal I$ 中充分大的指标，
$$
 \mathbb E Z_i\asymp v_i^2,\qquad
 \mathbb E Z_i^2\lesssim a_i^2 Y_i,\qquad
 \boxed{\qquad \mathbb E Z_i Z_j\lesssim v_i^2 v_j^2\quad(i<j).\qquad}          \tag{8}
$$
第一式由[纪录单访 (2)、(2a)](kernelvisit.md)。第二式由 (4) 在 $E_i^2$ 求平方和，因为其上 $G(x)\lesssim g(r_i)$，位移的 $P^2$ 和至多 $CY_i$。

对 $i<j$ 取 $x\in E_i,y\in E_j$。有 $3r_j/32\le |x-y|\le |x-y|_1\le r_j$。写 $b_i=\sqrt{k(r_i)}$。由反射位置比较、两个最大值及[单访壳上界 (3)](ordinarytail.md)，
$$
 G(x)\asymp g(r_i),\quad G(y),G(x-y)\asymp g(r_j),\quad
 P(x)\lesssim b_i,\quad P(y)+P(x-y)+\sqrt{K(x-y)}\lesssim b_j .
$$
特别是 (5) 的分母有下界。由 (6)，
$b_j/g(r_j)\lesssim b_i/g(r_i)$，故
$$
                q(x,y)\lesssim b_i b_j+b_j^2 g(r_i)/g(r_j)
                            \lesssim b_i b_j .
$$
平方求和即得 (8)。同壳极近点没有在这里套用这个乘积界。

## 只在同壳支付普通平方泡图

设 $S_n=\sum_{i\le n}v_i^2/B_i$，用 (8) 的指标组成
$T_n=\sum_{i\le n,\,i\in\mathcal I,\,i\ge i_0}Z_i/B_i$。由 (7) 和 (8)，
$$
 \mathbb ET_n\ge cS_n-C,\qquad
 \mathbb E T_n^2\lesssim S_n^2+\sum_{i\le n}\frac{a_i^2 Y_i}{B_i^2}
                              \lesssim S_n^2+S_n .                            \tag{9}
$$
最后一步展开 $Y_i$，对每个 $h$ 用
$\sum_{i\ge h}a_i^2/B_i^2\le 2/B_h$，首项直接估计，其余由 $1/B_{i-1}-1/B_i$ 控制。若 $S_n\to\infty$，二阶矩法给 $T_\infty=\infty$ 有正概率，故交点无穷也有正概率。

由[唯一无穷根线](../embedding/association/aligned.md#恢复颜色与振幅)，在满测集上对任一侧的有限区域重抽只改变有限个访问点，见[条件均值的尾部论证](ordinarytail.md#尾平凡如何用于条件均值)。故给定一条链，另一条链的无穷相遇事件属于完备化的尾代数模零，按[单源含配对的尾平凡](../embedding/association/source-tail.md)其概率是零或一。依次对两侧使用，事件指示几乎处处既只依赖第一侧又只依赖第二侧，由独立性为常数。这证明 (2)。

最后用[乘积下界 (1)](kernelgain.md)，$Y_i\gtrsim(i+1)^2/B_i$。分部求和得
$$
 \begin{aligned}
 S_n &=Y_n/B_n+\sum_{i<n}Y_i(1/B_i-1/B_{i+1})\\
     &\gtrsim (n+1)^2/B_n^2+
               \tfrac12\sum_{i<n}(i+1)^2(1/B_i^2-1/B_{i+1}^2)
      \gtrsim \sum_{i\le n}(i+1)/B_i^2 .
 \end{aligned}
$$
这就得到 (3) 的推论。临界性通过单端律、平滑荷比、纪录单访、尾平凡及最后的乘积下界使用。尚未证明 (2) 的级数无条件发散。在 $\mathcal K_R/\mathcal B_R$ 很快下降时，(8) 的同壳二阶矩仍可能过大。本文没有从普通链相遇推出全尺度平方泡图比较或非高斯性。
