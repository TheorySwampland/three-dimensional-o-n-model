# 零漂移分量的第二处近场

**研究推导，待复核。** 在[第一对磁腿缩回一点](touch.md#结论)的三维最近邻模型、取态、W 和零漂移平稳分量，先送格距，再按回归列缩去一对。得到的正测度 $\mu_z$ 依赖缩走的窗及子列。以下说明第二对磁腿不能再次达到同一量级，即使先前缩成的点就在待测区域内。

## 结论

取非负光滑紧支权 $w$，定义
$$
                  H(f,h)=\int w(z)\,\mu_z(f,h)\,dz .
$$
记 $p(r)=\int_{B_r}G,\ q(r)=r^3/p(r)$，$\beta\in(1,2]$ 为磁盒和的双向增长幂。在任意固定紧集 $K$，存在 $\sigma>0$ 使
$$
 \boxed{\quad
     \int_K \mu_z(B_r(x),B_r(x))\,dx\lesssim r^{3+\sigma}p(r),
          \qquad
         H(B_r(x),B_r(x))\lesssim r^{3+\sigma}p(r)\quad(x\in K).
      \quad}                                                        \tag{1}
$$
首项对 $z$ 在另一个固定紧集上一致。此式只对第二处取平均。通过同时平移，固定一个球心对另一个球心平均也一样。具体在第一处使用 $e_{z,s}$、第二处使用 $e_{x,r}$ 的[小球单位](touch.md#结论)，有
$$
           \lim_{s\downarrow0}\int_K
              S(e_{z,s},e_{z,s};e_{x,r},e_{x,r})\,dx
                           \lesssim r^\sigma .                       \tag{2}
$$
$s$ 走给出 $\mu_z$ 的那列，$r$ 在该极限以后才趋零。若只取 $x=z$，按[原点附近的下界 (3)](touch.md#结论)，第一个极限后被积式为 $\asymp1/q(r)$，故不能删掉这里的平均。

取足够大平坦环面上的模一指数 $e_j$ 和固定光滑内支实窗 $\chi$，写 $h_j=\chi e_j,\ p_j=p((1+|j|)^{-1})$。有
$$
  \begin{aligned}
       |H(h_j,\bar h_l)| &\lesssim_k
                 \sqrt{p_jp_l}\,(1+|j-l|)^{-k}\qquad(k\ge0),\\
       \frac1{L^3}\sum_{|j|\le L}\frac{H(h_j,\bar h_j)}{p_j}
                  &\lesssim L^{-\sigma},\\
       s_n(\chi H\chi)&\lesssim n^{-(\beta+\epsilon)/3}
                          \qquad\text{某个 }\epsilon>0 .
  \end{aligned}                                                      \tag{3}
$$
第三行是二阶空间上奇异值的估计。第二行的改进取频率平均，未在第一行对每一频率获得同一改进。

## 再一次用三壳

先令 $z=0$，写 $\mu=\mu_0$。按[报告后的两个输入 (4)](touch.md#从同一份报告读两根标记)和其 (5)，对每份非负窗 $f$ 以及 $b_{x,r}$ 有
$$
         0\le\mu(f,b_{x,r})\lesssim\mu(f,a),
$$
$a$ 是一份在所涉紧集的较大邻域上为一的固定窗，只用 $G b_{x,r}\lesssim1$。因此对任意子紧集上的近对，
$$
                      \mu\{|y-y'|\le 4r\}\lesssim p(r).
$$
确实用有界重数的半径 $8r$ 球覆盖，同时读两点的质量至多为 $C p(r)$ 乘一份球指示与 $a$ 的配对。取光滑截断 $\zeta$，在 $K$ 上为一。于是
$$
               M(r)=\frac1{q(r)}
                 \int\zeta(x)\mu(b_{x,r},b_{x,r})\,dx\lesssim1 ,
$$
因为 $\int b_{x,r}(y)\,dx\lesssim q(r)$。这里 $\zeta$ 取非负紧支。

对 $4s\le t$，$G b_{x,t}$ 在 $b_{x,s}$ 的支撑上有固定正底。再用同一比较即得
$$
             \mu(b_{x,s},b_{x,s})\lesssim\mu(b_{x,s},b_{x,t}).
$$
按[平移平均 (6)](gain.md#平移平均后沿半径比较)，对 $s\le u\le s^{1/2}$ 得
$$
                         M(s)\lesssim M(u)+s^{1/2}.
$$
具体在 $u\ge32s$ 时取 $t=u/8$，小窗和大窗的相交体积至多为 $C s^3$，换中心权的误差由上面的近对质量给出。$u<32s$ 直接以有限多平移覆盖并用半正定性。

若 $M(r)$ 没有正幂上界，则可原样使用[回归筛选 (7)](gain.md#在许多可回归处择一)，其中 $\delta$ 可取固定小正数。取 $r=2^{-k}\downarrow0$ 使
$$
        m=M(r)\ge2^{-o(k)},\qquad
        M(2^i r)\le C m
$$
对每个固定 $i\in\mathbb Z$ 最终成立，$C$ 与 $i$ 无关，且 $G_r=q(r)G(r\,\cdot)$ 回归到磁核 $G$ 的固定正常数倍 $G_*$。这里只要求原样本为典型回归样本，$\mu$ 随之选好后保持不动。

在差变量上置
$$
       \nu_r(\varphi)=\frac1{m p(r)}
              \int\zeta(y)\varphi((y'-y)/r)\,\mu(dy,dy').
$$
用距 $Lr$ 以内的两枚点一同放进 $2^i r\in[2Lr,4Lr)$ 的球，得
$$
       \nu_r(B_L)\lesssim
              \frac{p(2^i r)M(2^i r)}{p(r)m}+O_L(r/m).
$$
故有子列极限 $\nu$，对任意 $L>0$，$\nu(B_L)\lesssim\int_{B_L}G_*$，常数一致。[中心积分 (8)](gain.md#以所选质量作单位)仍成立，左边将 $S(a,a;\cdot,\cdot)$ 换作 $\mu$ 即可。取两窗为 $b_{x,r}$ 使用的同一形状，左边为一，故 $\nu$ 非零。

对 $G_*$ 取三壳测试，精度按 $1/p(r)$ 缩到每个中心 $x$。在 $\mu$ 上直接使用[两列非负 (4)](touch.md#结论)，不再有三比一的展开余项。$G_r$ 在固定盒上局部一次收敛，故报告的逆式在连续空间收敛。替换输入的误差按上面的 $M(2^i r)\lesssim m$ 去掉。于是 $\nu$ 的转动平均是非零的正径向差核，对全部三壳测试非负，见[三壳检验 (2)](shell.md#设定与结论)。$G_*$ 的 $\int_0^L tG_*(t)\,dt$ 在无穷远的增长指数为 $\beta-1>0$，这与该引理矛盾。由此得 $M(r)\lesssim r^\sigma$。

$\mu_z$ 是 $\mu$ 的同时平移，在上面的紧集取两个所涉紧集之差的固定邻域，就得到 (1) 两式。(2) 直接由缩窗的定义得到，固定 $r$ 后 $s$ 的极限可过积分，因为[第一对收缩](touch.md#先把各邻域用同一标准比较)对平移紧集一致。

## 两根横色控制一枚实际频率

令 $a$ 是在所涉支撑的固定邻域上为一的光滑非负窗，令 $u$ 为该邻域内支的实连续窗，满足
$$
                           u G u\le a G a/2
$$
逐点成立。由[把窗放到横色](pump.md#把指定的有号窗放到一根横轴)，在两根横色上取
$$
    F=(u,a),\quad D=(-u,a),\qquad
                    Q=\frac{D D^\top}{a G a-uG u}.
$$
$u$ 消失的地方只须在第二横色取 $a/Ga$，这给出连续紧支的非负定表。此时 $(I+Q G)F=(0,2a)$。对[接触后的双线性检验 (4)](touch.md#结论)用两份输入 $(2a,0,2a)$ 和 $(2a,0,-2a)$，得
$$
          0\le\mu_z(2a+u,2a-u),\qquad
                         \mu_z(u,u)\le4\mu_z(a,a).
$$
零方向分量只读第一根横色。该式右边在所用球心紧集上一致有界。

对 $h_j$ 的实部和虚部，按[磁谱单位](projection.md#频率平均)的分圈分部积分有 $\|G h_j\|_\infty\lesssim p_j$。所以用它们各除 $C\sqrt{p_j}$ 作 $u$，得到
$$
                         \mu_z(h_j,\bar h_j)\lesssim p_j .
$$
任一固定光滑包络均可用，故 $\mu_z(h_j,\bar h_l)$ 可用 Cauchy。按 $z$ 积分后，将共同平移移到 $w$ 及两份 $\chi$，每个固定阶的导数仍有同样的估计；指数函数给频率差，得到 (3) 首式。

由 (1) 对 $H$ 的估计取中心平均，再按[小窗折回磁谱](projection.md#折回磁谱)用 Fourier 变换在单位频率球上有正底的非负小窗，可得
$$
                  \sum_{|j|\le L} H(h_j,\bar h_j)
                          \lesssim L^{3-\sigma}p(1/L).
$$
这就给了 (3) 次式。最后将正算子按 $|j|\le L$ 和余下两块压缩，原算子至多是两块和的两倍。对低频块用刚才的迹上界，对高频块用 (3) 首式的行列和，得
$$
         s_n(\chi H\chi)
             \lesssim p(1/L)\big(1+L^{3-\sigma}/n\big).
$$
可取 $0<\sigma<1$，再令 $L=n^{1/(3-\sigma)}$，由 $p(r)=r^{\beta+o(1)}$ 得 (3) 末式，任取 $0<\epsilon<\beta\sigma/(3-\sigma)$。
