# 弱端有序二访的两枚位置有一次绝对误差

**研究推导，待复核。** 取[按弱桥一枚位置选择经验测量](empirical.md#结论)的三维零场最近邻、$N=3,4$、偶周期磁化率端点同温周期极限、W、$3/2<\rho<2$ 宽二荷纪录、严格向外幂和有效图列 $q$。沿用其 $W,f,D$。写 $d\ell=s^{-3}\#$，$S_x=z_x/\sqrt{g_s}$，$S_l=z_l$ 为定标体积磁窗，$h_s(x)=\langle z_W\bar S_x\rangle_q$，$h_s\to h$ 在内紧区一次强收敛。

## 结论

取 $I,J\Subset D$ 两座有正法向间隙的紧盒。$0\le l\le C f$ 为固定非零光滑窗。定义
$$
 B_s(x,y;l)=\frac1{b_s^2}\int T_{x\to y}\, d\mu^q_{W,l},
      \qquad p_l=G*l,\qquad
 \lambda_s(x)=\frac{1}{2 b_s p_f(x)}
                      \langle z_W z_f\bar z_x^2\rangle_q .
$$
$T_{x\to y}$ 是从弱端出发先在 $x$ 再在 $y$ 的两次实际时间。$G$ 是磁核极限，$\alpha=1/\sqrt2$。连续位置和相应格胞用同一个字母。则
$$
 \boxed{\quad
  \iint_{I\times J}
     |B_s(x,y;l)-\alpha^2 h(x)G(x-y)p_l(y)|\,d\ell(x)d\ell(y)\to0 .
       \quad}                                                       \tag{1}
$$
极限函数按格胞平均读取。两盒可以互换。这里把[两极点给出的弱收敛](../frame/restart.md#真实的有序二访)加强到位置的联合总变差，终窗仍先固定。

## 在每行选一批相同方向的偏差

已知 $\lambda_s\to\alpha h$ 在两盒一次强收敛。可以先将 (1) 的参考值写作 $\alpha\lambda_s(x)G(x-y)p_l(y)$。由[末图的平面荷第一步](../frame/restart.md#末图的平面荷)和交替切口，
$$
  0\le B_s(x,y;l)\le C\left(1+h_s(x)+h_s(y)
                                   +\lambda_s(x)+\lambda_s(y)\right)
                         \qquad(x\in I,\ y\in J).                   \tag{2}
$$
事实上两标记和外腿的平面词取异号二荷，保留经过两标记的项即可。故若 (1) 失败，在一份子列可先要求两处的 $h_s,\lambda_s$ 都在固定 $M$ 以下，再找到同一符号 $\delta\in\{-1,1\}$ 及 $\epsilon>0$，使
$$
       \delta[B_s(x,y;l)-\alpha\lambda_s(x)G(x-y)p_l(y)]
                                  \ \ge\epsilon                    \tag{3}
$$
的格点对有体积正底。丢掉合格 $y$ 的体积太小的 $x$，留下 $E_s\subset I$，其体积仍有正底。对每个 $x\in E_s$ 给合格 $y$ 均匀概率密度 $a_s(x,y)$，密度一致有界。

对任意固定正整数 $n$，取概率
$$
   d\sigma_s=\frac{\mathbf1_{E_s}(x)d\ell(x)}{\ell(E_s)}
                     \prod_{j=1}^n a_s(x,y_j)d\ell(y_j).
$$
沿子列取 $\sigma_s,\lambda_s(x)\sigma_s,B_s(x,y_j;l)\sigma_s$ 的弱极限。记后两种极限对第一种 $\sigma$ 的密度为 $\lambda,B_j$，均有界，界与 $n$ 无关。(3) 在极限中仍对每个 $j$ 成立，只要把其中的 $\lambda_s,B_s,y$ 换成 $\lambda,B_j,y_j$。$\sigma$ 对体积有界，所以下面只需计算所有 $y_j$ 高度两两不同的部分。

## 加入这份位置权后的两极点

在 $x$ 放正二荷，$y_j$ 各放负二荷，皆在 $b_s$ 单位。加源 $u z_l+t\bar z_f$，$\Re u,\Re t>0$。沿用[一正多负的源比 (3)](../saturation/weak/pair.md#一正多负的源比)，置
$$
   P=t p_f(x),\qquad Q_j=p_l(y_j),\qquad q_j=u Q_j,\qquad
       c_j=G(x-y_j),\qquad K_j=2\alpha^2 c_j^2 .
$$
去掉磁高斯指数和 $\prod_j\alpha q_j^2$ 后，不插弱腿的极限为
$$
   \mathcal P=\alpha P^2+
         \sum_j\left(\frac{4\alpha c_j P}{q_j}
                                  +\frac{K_j}{\alpha q_j^2}\right)
                +8\alpha\sum_{j<k}\frac{c_jc_k}{q_jq_k}.
$$
插入 $\bar z_W$ 的式子乘 $\sigma_s$ 后，其极限对 $\sigma$ 的密度为
$$
   \mathcal Q=u h(l)\mathcal P+2P\lambda
                   +\sum_j\frac{4u B_j}{\alpha q_j^2},
                   \qquad h(l)=\lim_s V_q(W,l).                    \tag{4}
$$
$h(l)$ 可先沿子列取定。说明这里变动的位置密度可以保留。

* 先固定各高度间隙下界，在这部分用连续测试。无弱腿的表按[分离角词](../frame/chamber.md#结论)一致收敛。有弱腿但未通过标记的项按[末图恢复 (6)](../frame/restart.md#末图的平面荷)在各标记的一次绝对误差下成立，故可乘 $\sigma_s$ 的有界密度。
* 通过正标记而不再通过其它标记的项有一次真实时间 $x$，余下每条带标记的桥都从 $l$ 到 $l$，各过一个 $y_j$。用[经验测量 (1)](empirical.md#结论)，在每条这种桥上用 $\psi_j(x,y)=a_s(x,y)$ 再乘固定的连续测试。一枚被弱桥继续读到的 $y_j$ 则连同它的 $a_s(x,y_j)$ 一起留在零号桥的读数 $H$，按 $x$ 以后的时间积分，模至多常数乘该桥总时间。其余额外编号仍可逐个提出。无标记对从最后读。固定连续联合测试先由张量积逼近，误差用时间高矩支付。高度间隙可用连续截断。
* 提出的普通标记密度为 $\alpha Q_j^2$。只过 $x$ 时，弱桥的终窗为 $f$，一次密度是 $\lambda_s p_f$。还过 $y_j$ 时终窗为 $l$，保留原密度 $B_s(x,y_j;l)$。因此以 $\sigma_s$ 取限正给 (4) 的后两项，标号数分别为二、四。任意固定磁阶先作此计算。整函数的紧集控制同[末图恢复第二步](../frame/restart.md#末图的平面荷)，在所用分离区被截住的各行一致有界，故可对固定 $u,t$ 取极限。

有限图插入前后两式相乘并将未插入式共轭，实部非负。由未插入式的一致收敛，得 $\Re(\mathcal Q\overline{\mathcal P})\ge0$，在 $\sigma$ 几乎处处成立。可先对可数稠密参数使用，再放开高度间隙和参数。令 $u\to\mathrm i$，首项的贡献实部为零。按[两极点](../saturation/weak/pair.md#先排除二访的奇异部分)，
$$
   \left|\sum_{j=1}^n
        \left(\frac{B_j}{\alpha Q_j^2}-\lambda\frac{c_j}{Q_j}\right)\right|
                  \le\lambda\sqrt{\sum_{j=1}^n c_j^2/Q_j^2}.
$$
实际上此处分母除以 $\alpha$ 后恰为
$(P-2\mathrm i\sum_j c_j/Q_j)^2+2\sum_j c_j^2/Q_j^2$，取两个边界极点的留数即得更小的右端。由 (3)，左端至少是 $c n$，右端至多 $C_M\sqrt n$。两常数均与 $n$ 无关，矛盾，证得 (1)。

由此可在两处标记选择偏差符号，或用依位置变化的有界系数。没有对第三个格点终端再逐点绝对化。
