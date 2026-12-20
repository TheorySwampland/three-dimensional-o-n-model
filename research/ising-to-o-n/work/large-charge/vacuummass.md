# 逐对真空均值控制削弱桥的平方和

**研究稿，待复核。** 三维最近邻铁磁 XY 固定自由态磁化率阈值 $\beta_\chi$。$G_{uv},K_{uv}$ 为全格自由极限的单位荷、荷二二点，$G^J_{uv},H^J_{tw}(y)$ 为有限自由图上 $z_u\bar z_v,z_y^2\bar z_t\bar z_w$ 的期望，$z_x=e^{\mathrm i\theta_x}$。允许边强 $0\le J_e\le\beta_\chi$，缺边按零计。写 $Q_R=\{|x|_\infty\le R\}$，$Y_R=\sum_{x\in Q_R}K_{0x}$，沿用[局部质量估计](localmass.md)的 $b(s)$，其中固定 $0<\eta<1/2$、$\alpha=3/2+\eta$。常数只依赖模型、$\eta$。

## 不要求全部标记同时良好

设给定首端 $o$、远端 $w$ 和有限标记集 $E$，$w\notin E$。$J$ 随机，给定某个参数 $\Gamma$ 后其条件律正关联，即两个有界逐边不减函数的协方差非负。用 $\mathbb E_\Gamma$ 表示这种条件期望。假定对几乎所有 $\Gamma$，
$$
       \mathbb E_\Gamma G^J_{yz}\ge\rho G_{yz}
                \qquad (y,z\in E,\quad y\ne z),\qquad 0<\rho\le1.   \tag{1}
$$
记 $M=\max_{u\in E\cup\{o\}}\mathbb E G^J_{uw}$，此处平均包括 $\Gamma$，整体测度也允许为有限正测度。对 $o\notin E$ 时 $o$ 到标记的局部二点没有下界要求。任意边长 $s\ge1$ 的格盒 $F$，有
$$
      \sum_{y\in E\cap F}\mathbb E H^J_{ow}(y)
                    \lesssim\rho^{-5/2} M s^3 b(s) .                 \tag{2}
$$

事实上，对任意首端 $t\in E\cup\{o\}$ 和三个互距至少 $l$ 的不同标记 $x,y,z\in E$，设 $t$ 距标记均至少为三点直径的四倍。记 $\kappa=K_{0,\lfloor l/8\rfloor e_1}$，采用[局部质量 (3)](localmass.md#保留唯一一根远腿)的 $A_J,B_J,C^J$。给定 $\Gamma$ 后，每一标记对 $a,b$ 的事件 $G^J_{ab}\ge(\rho/2) G_{ab}$ 的概率至少为 $\rho/2$，由 Ginibre 上界 $G^J_{ab}\le G_{ab}$ 和 (1) 得到。三对事件均递增，故交集 $U$ 的条件概率至少为 $(\rho/2)^3$。$C^J(2x+2y-2z-t-w)$ 也逐边不减，故其期望至多为限制在 $U$ 上的积分乘 $(2/\rho)^3$。在 $U$ 上用所引 (3)，其证明中至多两个局部分母 $G^J_{xz},G^J_{yz}$，没有到 $t$ 的分母，故仅多付 $(2/\rho)^2$。对其余非负量去掉限制即得
$$
 \mathbb E C^J(2x+2y-2z-t-w)
       \lesssim \rho^{-5}\kappa\,\mathbb E(A_J+\sqrt\kappa B_J).
$$
令 $Z$ 为一与 (2) 左边除以 $M s^3 b(s)$ 在所有 $t\in E\cup\{o\}$ 替换 $o$ 和所有格盒上的最大值。若 $M=0$，用 $H^J_{tw}(y)\le G^J_{ty}G^J_{yw}$ 即可。否则 $Z$ 有限，[局部质量的单链展开与分格](localmass.md#一访的自洽估计)给 $Z\lesssim (\rho^{-5} Z)^{1/3}$，因为分离三元组的估计整体多了 $\rho^{-5}$，底层和总质量不变。于是得到 (2)。

## 直接控制平方和

以下取 $E\subset Q_R$、$o\in Q_R$，记 $P$ 为[全格普通单端链](ordinarybubble.md)的访问概率。记 $D=E\cup\{o\}$，$G(x)=G_{0x}$，$K(x)=K_{0x}$。引入全格局部读数
$$
 L=1+\frac{1}{\sqrt{Y_R}}\max_{t\in D}
 \left(\sum_{z\in E}
    \sup_{y\in E\setminus\{z\},\,|y-z|>|z-t|/3}
       \left[\frac{H_{yt}(z)}{G_{yz}}\right]^2\right)^{1/2} .       \tag{3}
$$
空上确界按零计。此处 $H$ 是全格的一访，首端 $t$ 与标记相同也允许。则
$$
 \boxed{\quad
   \left(\sum_{y\in E}(\mathbb E H^J_{ow}(y))^2\right)^{1/2}
                       \lesssim \rho^{-1} L M\sqrt{Y_R}.\quad}      \tag{4}
$$
特别是若对所有不同的标记 $y,z$，$G(y-z)\ge c g(\lfloor |y-z|/4\rfloor)$，则 $L\lesssim_c1$。这项充分条件只涉及全格普通二点，未要求首端到标记可比。

先验证后一论断。按[单端三角 (2)](ordinarybubble.md)，
$$
          H_{yt}(z)/G_{yz}\le P(z-t)+G(z-t)P(y-z)/G(y-z).
$$
若 $l=|y-z|>d/3$，$d=|z-t|\ge1$，所给充分条件和[方向荷比 (1)](directionalratio.md)使 $P(y-z)/G(y-z)\lesssim_c Q_{\lfloor\log_2 l\rfloor}^*$。按[平滑荷比 (1)](chargeratio.md)及相邻比有界，后者至多 $C Q_{\lfloor\log_2 d\rfloor}^*$。因此上式第二项至多 $C_c b(d)$，第一项也同样，由[欧拉权 (3)](eulermoment.md)。用 $\sum_{d\le2R} d^2 b(d)^2\lesssim Y_R$ 即得所称结论。$d=0$ 直接付一。

令 $F_t(y)=\mathbb E H^J_{tw}(y)$，$N=\max_{t\in D}\|F_t\|_{\ell^2(E)}$。取普通桥从 $t$ 到 $w$，除以有限图的真空配分再混合，所得测度质量至多 $M$。其不同点访问指示记 $I_y$。若 $y,z$ 不同，令 $U=y-z$，$V=t-w$。由[普通二访 (1)](../switch/visit/ordinary.md)，混合二访质量至多 $\mathbb E C^J(2U+V)$ 及互换 $y,z$ 的项之和。这里直接用条件正关联，不必对两个分母作截断。即
$$
 \rho G_{yz}\,\mathbb E C^J(2U+V)\le
                 \mathbb E\big[G^J_{yz} C^J(2U+V)\big].
$$
由[六点交换 (7)](pointmirror.md)、普通四点上界及 Ginibre 放大不含 $w$ 的因子，
$$
 \rho\,\mathbb E C^J(2U+V)
 \le M K(y-z)+ M W(y-z)G(z-t)+F_z(y)H_{yt}(z)/G_{yz},
 \qquad W=(K+P^2)/G .                                               \tag{5}
$$

在 (5) 两边乘 $f_y f_z$ 并求和，$f\ge0$、$\|f\|_2=1$。第一项至多 $C M Y_R$。第二项当 $|y-z|\le |z-t|/3$ 时 $G(z-t)\le G(y-z)$，故由卷积与[单端平方和](kernelvisit.md)同样得到 $C M Y_R$。其余部分的核 $W(y-z)G(z-t)$ 的 Hilbert–Schmidt 范数至多 $C Y_R$。确实，置 $j=\lfloor\log_2 |y-z|\rfloor$，由[方向荷比 (2)](directionalratio.md)及[两个平滑量](bubblecomparison.md)，范数平方至多
$$
 C\sum_{j\le\log_2(2R)} L_j^2(Q_j^*)^4\mathcal B_{2^j}
       \lesssim\sum_{j\le\log_2(2R)} V_j^2 Y_{2^j}\lesssim Y_R^2,
 \qquad \mathcal B_r=\sum_{Q_r}G^2 .
$$
这里只用了 $2^{3j/2}g(\lfloor 2^j/4\rfloor)\lesssim L_j$、$(Q_j^*)^2\mathcal B_{2^j}\lesssim Y_{2^j}$ 和固定倍增。

第三项当 $|y-z|>|z-t|/3$ 时先对 $y$ 用 $\|F_z\|_2\le N$，再对 $z$ 用 (3)，得到 $N L\sqrt{Y_R}$。其余部分按单端三角有 $H_{yt}(z)/G_{yz}\le P(z-t)+P(y-z)$。第一项同样处理，第二项用
$$
  \sum_z f_z\sum_y f_y F_z(y) P(y-z)
     \le N\sum_z f_z\Big(\sum_y f_y^2P(y-z)^2\Big)^{1/2}
     \lesssim N\sqrt{Y_R} .
$$
对角 $y=z$ 的二访质量至多 $M$。因而由混合普通桥的一访恒等式和 Cauchy–Schwarz，
$$
     \Big(\sum_y f_y F_t(y)\Big)^2
       \lesssim M\rho^{-1}\big(MY_R+ N L\sqrt{Y_R}\big).
$$
取上确界解二次式即证 (4)。

## 首次入边之后的真空分布

举例说明可用 (1) 的条件分布。在有限自由盒取普通桥从零至 $w$，只除以真空配分。在首次进入 $o\ne0$ 的边 $u\to o$ 处切开。给定前缀步列 $\Gamma$ 从零至 $u$、未访问 $o$，记 $h_a$ 为前缀在 $a$ 的出现次数。令 $s_a$ 原先独立，$\Pr(s_a>v)=(1-v)^{h_a}$，$0\le v<1$，$J(s)_{ab}=J_{ab}\sqrt{s_a s_b}$。给前缀及参数联合赋测度
$$
 d\lambda(\Gamma,s)=\frac{J_{uo}}2 \prod_{e\in\Gamma}\frac{J_e}2
       \prod_a\frac1{h_a!}\cdot \sqrt{s_o s_w}\,
           \frac{Z(J(s))}{Z(J)}\,d\Pr_h(s).
$$
按[指定步列 (3)](twotrail.md)，给定前缀后余下正是 $J(s)$ 中从 $o$ 到 $w$ 的普通桥，仍只除真空配分。具体地，逐点剩余接合数 $m$ 贡献 $m!/(m+h_a)!=\mathbb E_h s_a^m/h_a!$，内部半边赋 $\sqrt{s_a}$，两根余下外腿的因子已写入 $d\lambda$。前缀测度有限，由舍去首次限制并去掉 $\sqrt{s_o s_w}$ 后对 $u$ 求和可见。给定 $\Gamma$ 时，$Z(J(s))$ 由[真空乘性 (4)](twotrail.md)满足格条件，乘单坐标幂仍保持。故按 FKG 条件参数律正关联，$J(s)$ 逐坐标不减，满足本页所需的正关联。连续参数可先按每个坐标离散化，应用有限 FKG 再对这里的连续函数取极限。

以 $d\lambda/G^{\rm box}_{0w}$ 作混合测度，$F_o(y)$ 恰是先到 $o$、从此访问 $y$ 的概率。$\mathbb E G^J_{ow}$ 恰为到达 $o$ 的概率 $p_o$。若 (1) 在这一分解下有一致常数，且 (3) 一致有界、$M\lesssim p_o$，则 (4) 将[交点估计 (4)](intersection.md)的行对数去掉。允许将前缀按类分解，各类用自己的 $\rho,M$，只需 $\sum_{\rm 类} M/\rho\lesssim p_o$，由三角不等式即得。若这些条件在固定 $R$、充分大自由盒和远端上统一成立，先固定步数取自由极限，再送远端至无穷，最后去掉步数截断，得到同一行界。对 $o\in Q_R$ 求和并合并两种次序，即给 $\mathbb E N_R^2\lesssim Y_R^2$，其中 $N_R$ 是两条独立普通单端链在 $Q_R$ 的不同交点数。$o=0$ 直接用普通单端一访。

**未闭合处。** 真空正关联允许在每个给定前缀内以逐对均值代替同时下界。前缀之间的混合未证正关联。特别是 $M$ 涉及改变余桥首端后的均值，单知道 $\mathbb E G^J_{ow}=p_o$ 还不能控制它。本页未证上述一致条件在临界普通桥上成立。临界性用于方向荷比、平滑荷比和单端比较，真空格条件本身不需要临界性。
