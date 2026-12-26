# 单侧任意历史下的触面桥和长游回返

**研究推导，待复核。** 三维最近邻零场铁磁 XY，临界自由态取 $\beta=\beta_\chi$。沿用[镜像公式](../drift/image.md)的 $G,H,\mu_{xy},X_R,a_R=X_R/R^3,D_R=a_RX_R$ 及最大范数。$J$ 允许为逐边不超过 $\beta$ 的任意自由图，$J^p_{ij}=p_i p_j J_{ij}$。普通桥测度的总质量为 $G^J(x,y)$，端点算访问。全变差范数取绝对质量之和。以下不要求整条旧路在镜面的一侧。

## 改变一条边

对边 $e=ij$ 有
$$
 \boxed{\quad
   \left\|\frac{\partial\mu^J_{xy}}{\partial J_e}\right\|_{\rm TV}
       \le 2\langle z_xz_y\bar z_i^2 \cos(\theta_i-\theta_j)\rangle_J
       \lesssim H_{xy}(i).
 \quad}                                                          \tag{1}
$$
可保留[配对积分](../../sector/fold.md#带参数的-simon-判据)中的全部逐次标记。若只恢复一组点 $A$ 上的 $p$ 到一，则还可用更直接的上界
$$
     \|\mu^{J^{p'}}_{xy}-\mu^{J^p}_{xy}\|_{\rm TV}
                   \le 2\sum_{i\in A} H^{J^{p'}}_{xy}(i),
       \qquad p'_i=1\ (i\in A),\quad p'=p\ (i\notin A).
                                                                    \tag{2}
$$

在有限图看每条带标记路径 $\gamma$ 的权。其真空配分比对 $J_e$ 的导数非正，由逐边 Ginibre 比较。因此导数的正部积分至多
$$
              \int n_e(\gamma)/J_e\,d\mu^J_{xy},
$$
$n_e(\gamma)$ 是路径在该边的总步数。总质量递增，故负部也至多为该值。任一用过此边的路径访问 $i$，把 $n_e(\gamma)$ 换成配置中该边的全部副本数，仍保留访问 $i$ 的条件。[单访换向](../../large-charge/twotrail.md#单点次数与访问概率)把源换成 $x+y-2i$，并保持每条边的副本数。于是所得上界等于该源未归一积分对 $J_e$ 求导再除以真空配分，即 (1) 中间项去掉因子二。余弦展开成两个字，分别用 Ginibre 增边到全格。在全强度的有限图上再用同一源律下[边副本数的一致矩](../../large-charge/twotrail.md#单点次数与访问概率)除以 $\beta$，得末项。零耦合可由连续性处理。对 (2)，恢复点参数时，凡不访问 $A$ 的步列权逐一不增，故正部至多为恢复后访问 $A$ 的质量。总质量不降，再用单访恒等式即可。

这两式可先积分再作自由穷竭。对固定端点，无论删边方式，出大盒的桥质量由盒壁的 $H$ 之和一致控制，见[隔开远边界的短腿](../drift/absorbed.md#隔开远边界的短腿)。固定盒内按步列的阶乘界和有限改动的配分比过极限即可。特别，在相隔 $cR$ 的历史集上只要 $L=\sum(1-p_i)$ 有界于所给尺度，每个端点与该集相隔 $cR$，则对全部续路有
$$
       \|\mu^{J^{p'}}_{xy}-\mu^{J^p}_{xy}\|_{\rm TV}
                 \lesssim_c R^{-\epsilon} a_R^2 L ,                 \tag{3}
$$
其中 $\epsilon>0$ 取自[远腿幂降 (1)](../drift/cone.md)。另一种情况是 $x$ 仍与该集相隔 $cR$，而 $y$ 按逐点至多 $R^{-3}$ 的权在 $Q_{AR}$ 内求和，这时可不要求 $y$ 分离，把 $\epsilon$ 换成一个较小正数。事实上按[一访求和](../drift/image.md#向外移动一面)同样得到该界。这里没有要求续路避开历史。

## 把旧图翻到另一侧

取过点坐标镜面 $S$，$u,v$ 在同侧，离面至少 $cR$。设 $J_{ij}=\beta p_i p_j$，令 $L$ 为 **$u$ 所在开侧** 上 $\sum(1-p_i)$。则
$$
 \boxed{\quad
  \mu^J_{uv}(\gamma\cap S\ne\varnothing)
   \lesssim_c a_R\big[\min\{1,(1+|u-v|)R^{-\epsilon/2}\}
                       +R^{-\epsilon}a_R L\big].
 \quad}                                                            \tag{4}
$$
镜面点的参数和另一侧所有点的参数都可以任意给定。无需在镜面附近空出一条带。

确实，改变远侧开半空间的点参数时，触面质量随参数单调不降。总质量不降，而避面桥的路径权逐一不增。故可先把远侧全部参数抬到一。将此图与近侧参数复制到远侧的对称图比较，镜面点保留原参数。对远侧的改动用 (3)，至多支付 $C_c R^{-\epsilon}a_R^2 L$。在对称图应用[实向量配对的两个触面界 (4)、(6)](../../continuity/real-wick.md#反射图和二阶球谐)，再用 Ginibre 放大到全格，得到
$$
       \min\big\{G(u-\theta v),
                  \langle z_u z_v\bar z_{\theta u}\bar z_{\theta v}\rangle^{1/2}\big\}.
$$
对第二项用余弦 Ginibre，
$$
   2G(u-v)\langle z_u z_v\bar z_{\theta u}\bar z_{\theta v}\rangle
       \le H_{\theta u,\theta v}(u)+H_{\theta u,\theta v}(v).
$$
以 $G(u-v)\gtrsim (1+|u-v|)^{-2}$ 和远腿幂降代入即得 (4)。该证明没有把不对称图的两个镜像端点逐一比较；这种比较有[有限图反例](../../lee/mirror.md)。

## 跨过一次宏观游程再回来

固定 $A,c>0$，端点在 $Q_{AR}$，如两端都是点则要求 $|x-y|\ge cR$；也可把任一端或两端按逐点至多 $R^{-3}$ 的非负窗求和。存在与 $A,c$ 无关的 $\kappa>0$，使 $D_R\le R^\kappa$ 时
$$
 \boxed{\quad
  \mu_{xy}\!\left\{\exists i<j<k:\,
        |\gamma_j-\gamma_i|\ge cR,\quad
        |\gamma_k-\gamma_i|\le R^\kappa\right\}
                 \lesssim_{A,c} a_R R^{-\kappa}.
 \quad}                                                            \tag{5}
$$
在窗的情形左端理解为求和后。这里用全格临界自由态，路径允许按任意次序过面。本式控制回到增长的格点邻域，不直接控制回到 $\delta R$ 邻域。

取 $B\ge 4(A+c+1)$，$1\le h\le cR/8$。离开 $Q_{BR}$ 的路径质量至多 $C a_R/B$，因为全格有对称镜面触面上界，六面求和，再用[滑动红外](../../infrared/scale.md)。对盒内路径，按 (3) 后所引的一访求和，在 $Q_{BR}$ 得
$$
       \int |M\cap Q_{BR}|\,d\mu_{xy}
              \lesssim_{A,c} B^2 R^{-\sigma} D_R
$$
于某个 $0<\sigma\le\epsilon$。内盒 $Q_{(4A+4)R}$ 由所引估计直接给出；之外按壳 $|z|\asymp l$ 用两条腿的 $G\lesssim (R/l)a_R$ 和 $l^{-\epsilon}$，壳和至多 $C (l/R) R^{-\epsilon}D_R$。故再舍去 $|M|>X_R$ 的剩余路径，代价至多 $C B^2 R^{-\sigma}a_R$。

在 $i$ 前一条边及 $k$ 后一条边切开，令 $u=\gamma_i$，$v=\gamma_k=u+q$，$|q|\le h$。按[逐步删除 (7)](../../sector/fold.md#带参数的-simon-判据)，中段是在前段点参数 $p$ 削弱的图中从 $u$ 到 $v$ 的普通桥，附加端点因子至多一。前段跨入 $u$ 的最后一步计一条连接边，后段离开 $v$ 同理。若 $i=0$ 或 $k$ 为末点，则相应连接边也省去。此时 $L\le |M|\le X_R$。中段必访问以 $u$ 为心、半径 $\lfloor cR/2\rfloor$ 的一面，用 (4) 及六面求和，费用至多
$$
                C_c a_R[(1+h)R^{-\epsilon/2}+R^{-\epsilon}D_R].
$$
后段在再削弱的图上，放大至全格。前后段各自的质量连同连接边，求和后分别至多 $C G(x-u)$ 和 $C G(v-y)$。这是因为 $u$ 的每个邻点 $w$ 有 $G(x-w)\le C G(x-u)$，可由[一条边的副本矩](../../large-charge/twotrail.md#单点次数与访问概率)对源 $x-u$ 插入该边的余弦得到；后段相同。切口允许重访，按所有分解求和只会增大上界。

对每个固定 $q$ 有
$$
     \sum_{u\in Q_{BR}} G(x-u)G(u+q-y)\lesssim_{A,c} B^2 D_R .
$$
点端情形由至少一条腿不短于 $cR/4$ 及 $X_{(2B+2)R}\lesssim B^2 X_R$ 得到。窗端情形先把一条窗腿求和付 $C_A a_R$。因此以上全部误差除以 $a_R$ 后至多
$$
      C_{A,c}\{ B^{-1}+B^2R^{-\sigma}
            + B^2(1+h)^3 D_R[(1+h)R^{-\epsilon/2}+R^{-\epsilon}D_R]\}.
$$
取 $\kappa=\sigma/20$、$B=h=R^\kappa$ 即得 (5)，有界小半径只须调整常数。
