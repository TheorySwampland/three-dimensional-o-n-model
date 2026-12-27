# 四分量不用二荷可积性的弱桥避锥幂

**研究推导，待复核。** 在[有序二访](restart.md#结论)的三维最近邻零场四分量单位球面中，先取偶周期磁化率端点原温度的周期热力学极限。假设 W。取 $3/2<\rho<2$ 的宽二荷纪录、向外幂 $1+\delta>1$ 及[有效尺度](baseline.md#如何取有效尺度极限)，保留[两个平面](tandem.md#结论)、[实际圈的幂和](../fock/stock.md#结论)、[等高](../fock/height.md#同时控制每枚圈)与[弱腿完整张量矩](../overlap/total.md#物理矩)所用固定检验。旧桥以后合格的初表为 $q$，在未动开侧取光滑紧支非负磁窗 $f$，$V_q(W,f)=1$ 归一任意非负弱端 $W$。$\nu=\mu^q_{W,f}$，$B$ 为真实终点除以 $s$，$L$ 是时间除以 $m_s=s^3 b_s$、位置除以 $s$ 后的占时测度。

## 结论

在 $D\Subset\{f>0\}$ 取非负光滑紧支 $\chi$。给定 $0<c<1$，沿用[终点锥](narrow.md#对整段的估计)的 $S_{k,e}$，即对固定充分大的 $j_0$，
$$
    S_{k,e}=\sum_{j=j_0}^{j_0+k-1}
         \frac{X_s}{X_{\lfloor us\rfloor}}
        L\{x:u<|x-B|<2u,\ e\cdot(x-B)>cu\},\qquad u=2^{-j}.
$$
$|\cdot|$ 用欧氏长度，$X_l$ 是普通磁盒和。存在 $C<\infty$、$a,\epsilon>0$，与 $k$ 无关，使
$$
  \boxed{\qquad
       \limsup_s \nu\!\left[\chi(B)
          \mathbf1_{\{\inf_{|e|=1} S_{k,e}\le a k\}}\right]
                                \le C e^{-\epsilon k}.
       \qquad}                                                     \tag{1}
$$
先固定 $k$ 再取极限，方向可在整路读完后才选择。特别是给定任意 $V>0$，将指示换成 $\sup_e e^{-V S_{k,e}}$，至多另加 $\|\chi\|_\infty e^{-V a k}$。这里得到某个严格的幂。尚未给到[可积情形 (6)](propagate.md#以真实终点为中心的锥势)的平方根指数。

## 为负实剂量保留全部闭圈

取磁核共同极限 $G$，记 $U=\alpha G$，$\alpha=1/\sqrt2$。在 $\chi$ 的支撑附近令 $h$ 为[弱端响应](restart.md#结论)的极限。给定光滑非负势 $v$，支在足够小的原点邻域且与原点留有正间隙，使 $\operatorname{supp}\chi+\operatorname{supp}v\Subset D$。令 $v_B(x)=v(x-B)$，
$$
         K=\sqrt v\,U\sqrt v,\qquad
               H(x)=\int(\chi f)(z-x)h(z)\,dz .
$$
把 $v$ 的许可邻域固定在更小的球内。由于 $f$ 在内紧区有正底且 $\int_D f h\le1$，所用 $H$ 的 Lipschitz 范数有与 $W$ 无关的上界。

在 $\nu$ 下读完整条弱桥，给定末图 $p$ 后再取[真空圈](../insert/sample.md#真空圈的大小)，圈时间用 $L_\gamma$。在包含所用位置的固定紧盒内取[联合聚点](../fock/height.md#联合聚点)，以 $\mathbb E$ 记其期望。对 $t\ge0$、$t\|K\|_{\rm op}<1$，
$$
 \boxed{\begin{aligned}
     \mathbb E[\chi(B)e^{-t L(v_B)}]
       &\le \mathbb E\left[\chi(B)e^{-t L(v_B)}
                 \prod_\gamma \frac{\cosh(t L_\gamma(v_B))+
                                         \cos(t L_\gamma(v_B))}{2}\right]\\
       &=\det(I-(tK)^4)^{-1/2}
             \big\{H(0)-\mathbb E_0[H(Z_\tau);\ \tau<\partial]\big\}.
 \end{aligned}}                                                     \tag{2}
$$
这里 $Z$ 是势核 $U$ 的参考过程，$\tau$ 是强度 $t v$ 的首次响铃，$\partial$ 为死亡时间。上界右边不含随机圈，也没有用格点指数矩的一致可积性。

具体地，先以形式参数 $z$ 考虑开桥上的 $e^{zL(v_B)}$。将每个标签的颜色矩阵取为 $\operatorname{diag}(1,-1,\mathrm i,-\mathrm i)$。标在第一实色桥上的每枚都读一份时间。每枚圈独立均匀给色，所以其因子为
$$
                  w(zl)=\frac{\cosh(zl)+\cos(zl)}2
                        =\sum_{j\ge0}\frac{(zl)^{4j}}{(4j)!},
                       \qquad l=L_\gamma(v_B).
$$
这是[同一矩阵与第一轴 (5)](../overlap/total.md#同一矩阵与第一轴)的时间展开。也见[随终点变化的单位根矩母式](../fock/unity.md#逐阶公式)。固定阶时，按[非负标记表 (2)–(3)](../fock/height.md#非负标记表)去掉近对及等高，把各位置和实际终点一起留到极限。先对磁终窗 $f$ 乘固定光滑测试恢复联合测度，再对连续权 $\chi(B)\prod v(x_i-B)$ 作有限份乘积逼近。于是只须在 (5) 的右边计算所有阶。

* 真空标签的 $P_J$ 按[双平面比较](tandem.md#结论)和 W 是分离的 Wick 值。对各位置先减去同一终点，平移不变使真空积分与终点无关。按[行列式 (1)](determinant.md#任意对称无迹方向的分离级数)逐圈求和，一、二阶迹均为零，连通项只留 $4\mid k$ 的 $\frac{4}{2k}\operatorname{tr}(K^k)$。故真空指数是 $\det(I-(zK)^4)^{-1/2}$。这里先算每个固定的非零阶，无二点接触修正。
* 余下是从真实终点倒数的磁链。零次项为 $H(0)$。有标记时，最后一枚时间到终点给第一根 $U$，按原路径顺序最早一枚的相对位置为 $x$，对终点积分给 $H(x)$。故磁链和为
$$
       H(0)+z\left\langle \sqrt v\,U(\cdot),
                      (I-zK)^{-1}\sqrt v\,H\right\rangle .
$$
这里 $U(\cdot)$ 是原点出发的势密度。由于 $v$ 的支撑与原点有正间隙，两列都在 $L^2$。

两种标签的分配数恰给这两个级数的乘积。各项非负，$z=t$ 时和有限，故以单调收敛在联合聚点得到绝对收敛性，再令 $z=-t$。磁链和由[首标记公式](../growth/cone.md#常数项与首个时间标记)成为 (2) 末项，亦可直接用首次响铃前的预解式核。每枚 $w(-tl)$ 为实数且至少一，由此得 (2) 的上界。

## 以首铃费用支付行列式

在一座严格较窄的开锥壳上取[小剂量的试验](ring.md)的 $\varphi$，内外半径取在 $(1,2)$ 中。用该页同一批合格半径和归一化，取相应的 $v$。因支撑留有间隙，对于每个固定 $k$，在格距充分小时有
$$
                       L(v_B)\le C S_{k,e}.
$$
常数与 $k$ 无关。确实[合格壳的盒和比较](narrow.md#壳的归一与二阶计算)给
$X_{\lfloor us\rfloor}/X_s\asymp u^3 U(u)$，$v$ 在这座壳的高度至多 $C/(u^3 U(u))$。

由[首铃界 (1) 及迹费用 (3)](ring.md#壳算子)，固定 $t>0$ 充分小，使 $t\|K\|_{\rm op}\le1/2$ 且 (2) 末行至多 $C \exp(-nt/2)$，$n\ge c'k-C'$ 为合格壳数。在 $S_{k,e}\le ak$ 时乘回 $\exp(t C a k)$，取 $a$ 充分小即得固定方向所需的估计。

精确地，先选有限座较窄的锥，使每座允许的 $e$ 锥都含其中一座的全部测试支撑，且包含留正间隙。若下确界至多 $ak$，可用某个 $S_{k,e}<2ak$。故格点上先由有限个 $\chi(B)\exp(-tL(v_B))$ 的和乘 $\exp(2t C a k)$ 支付。每份均有界连续，可沿共同子列取极限，(2) 对每一份适用。再缩小 $a$ 即证 (1)。固定 $k$ 取极限时可先选共同磁核，再按它给定合格半径，因所有比较常数在给定的增长条件下统一。
